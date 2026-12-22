import importlib.util
import tempfile
import unittest
from pathlib import Path

SPEC = importlib.util.spec_from_file_location('collector', Path(__file__).resolve().parents[1] / 'tools/collect_sefaz.py')
collector = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(collector)


def dashboard(label='ATIVO', day='22/12/2026', reference='18:00', clock='17:59:30', model='55'):
    active = 'NFCe' if model == '65' else 'NFe'
    cards = ''.join(f'<a class="uf-card" href="/uf/{uf}"><strong>{uf}</strong>'
                    f'<span class="authorizer-pill">SVRS</span><span class="badge">{label}</span>'
                    f'<div class="uf-card-foot">{name} <span>{clock}</span></div></a>'
                    for uf, name in collector.UFS.items())
    return f'<a class="seg-btn is-active">{active}</a><p>Verificado em {day} às {reference}</p>{cards}'


class CollectorTests(unittest.TestCase):
    def test_all_states_and_both_models(self):
        for model in ['55', '65']:
            records = collector.parse_dashboard(dashboard(model=model), model)
            self.assertEqual(len(records), 27)
            self.assertEqual({r['uf'] for r in records}, set(collector.UFS))
            self.assertEqual({r['model'] for r in records}, {model})

    def test_statuses_not_confused(self):
        for label, status in [('ATIVO', 'operacional'), ('LENTO', 'lentidao'),
                              ('SEM RESPOSTA', 'sem-resposta'), ('VERIFICANDO', 'sem-resposta'), ('FORA DO AR', 'indisponivel'),
                              ('NOVO ESTADO', 'desconhecido')]:
            with self.subTest(label=label):
                self.assertEqual(collector.parse_dashboard(dashboard(label), '55')[0]['status'], status)

    def test_missing_state_fails_closed(self):
        with self.assertRaises(ValueError):
            collector.parse_dashboard(dashboard().replace('href="/uf/RJ"', 'href="/uf/ZZ"'), '55')

    def test_duplicate_state_rejected(self):
        with self.assertRaises(ValueError):
            collector.parse_dashboard(dashboard().replace('href="/uf/SP"', 'href="/uf/RJ"'), '55')

    def test_error_page_is_not_operational(self):
        with self.assertRaises(ValueError):
            collector.parse_dashboard('<html>Serviço indisponível</html>', '55')

    def test_wrong_model_rejected(self):
        with self.assertRaises(ValueError):
            collector.parse_dashboard(dashboard(model='55'), '65')

    def test_contingency_badge_does_not_replace_status(self):
        html = dashboard('VERIFICANDO', clock='há 2 min').replace('</span><div class="uf-card-foot">',
            '</span><span class="badge">Contingência SVC-RS</span><div class="uf-card-foot">')
        record = collector.parse_dashboard(html, '55')[0]
        self.assertEqual(record['status'], 'sem-resposta')
        self.assertEqual(record['timeBasis'], 'painel')
        self.assertEqual(record['checkedAt'], '2026-12-22T18:00:00-03:00')

    def test_operational_without_query_time_is_not_fresh(self):
        record = collector.parse_dashboard(dashboard(clock='há 2 min'), '55')[0]
        self.assertIsNone(record['checkedAt'])

    def test_midnight_keeps_previous_day(self):
        record = collector.parse_dashboard(dashboard(reference='00:02', clock='23:59:30'), '55')[0]
        self.assertEqual(record['checkedAt'], '2026-12-21T23:59:30-03:00')

    def test_observation_time_is_not_collection_time(self):
        record = collector.parse_dashboard(dashboard(day='15/10/2026'), '55')[0]
        self.assertTrue(record['checkedAt'].startswith('2026-10-15'))

    def test_source_failure_is_unknown_not_outage(self):
        def fetch(model):
            if model == '65':
                raise TimeoutError()
            return collector.parse_dashboard(dashboard(), model)
        snapshot = collector.collect(fetch)
        self.assertEqual(snapshot['errors'], ['65'])
        self.assertEqual(len(snapshot['records']), 54)
        self.assertTrue(all(r['status'] == 'desconhecido' and r['checkedAt'] is None
                            for r in snapshot['records'] if r['model'] == '65'))

    def test_generated_files_are_equivalent(self):
        import json
        snapshot = collector.collect(lambda model: collector.parse_dashboard(dashboard(model=model), model))
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory)
            collector.write_snapshot(output, snapshot)
            self.assertEqual(json.loads((output / 'status.json').read_text(encoding='utf-8')), snapshot)
            script = (output / 'status.js').read_text(encoding='utf-8')
            self.assertEqual(json.loads(script.removeprefix('window.LP_SEFAZ_SNAPSHOT = ').strip().removesuffix(';')), snapshot)


if __name__ == '__main__':
    unittest.main()

import copy
import importlib.util
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

SPEC = importlib.util.spec_from_file_location('alerts', Path(__file__).resolve().parents[1] / 'tools/notify_sefaz.py')
alerts = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(alerts)
NOW = datetime(2026, 12, 22, 21, 30, tzinfo=timezone.utc)


def snapshot(status='lentidao', model='55', uf='RJ', age=1):
    return {'schemaVersion': 1, 'generatedAt': NOW.isoformat(), 'errors': [], 'records': [
        {'uf': uf, 'model': model, 'status': status,
         'checkedAt': (NOW - timedelta(minutes=age)).isoformat(), 'timeBasis': 'consulta'}]}


class Store:
    def __init__(self):
        self.state = {'schemaVersion': 1, 'models': {}}
        self.writes = 0

    def read(self):
        return copy.deepcopy(self.state)

    def save(self, state):
        self.state = copy.deepcopy(state)
        self.writes += 1


class AlertTests(unittest.TestCase):
    def setUp(self):
        self.store, self.messages = Store(), []

    def sender(self, message, address, password):
        self.messages.append(message)

    def run_snapshot(self, data):
        return alerts.process(data, self.store, 'tecnico@example.invalid', 'test-only', sender=self.sender, now=NOW)

    def test_first_incident_and_no_duplicate(self):
        self.assertEqual(self.run_snapshot(snapshot()), 1)
        self.assertEqual(self.run_snapshot(snapshot(age=0)), 0)
        self.assertEqual(len(self.messages), 1)

    def test_change_of_severity_sends_new_alert(self):
        self.run_snapshot(snapshot())
        self.assertEqual(self.run_snapshot(snapshot('indisponivel', age=0)), 1)
        self.assertEqual(len(self.messages), 2)

    def test_recovery_rearms_without_recovery_email(self):
        self.run_snapshot(snapshot())
        self.assertEqual(self.run_snapshot(snapshot('operacional', age=0)), 0)
        self.assertEqual(self.run_snapshot(snapshot('lentidao', age=0)), 1)
        self.assertEqual(len(self.messages), 2)

    def test_no_response_and_missing_information_do_not_alert(self):
        for status in ['sem-resposta', 'desconhecido', 'operacional']:
            self.assertEqual(self.run_snapshot(snapshot(status)), 0)

    def test_other_states_never_alert(self):
        self.assertEqual(self.run_snapshot(snapshot('indisponivel', uf='SP')), 0)

    def test_stale_future_or_failed_collection_never_alert(self):
        self.assertEqual(self.run_snapshot(snapshot(age=21)), 0)
        self.assertEqual(self.run_snapshot(snapshot(age=-6)), 0)
        data = snapshot(); data['errors'] = ['55']
        self.assertEqual(self.run_snapshot(data), 0)
        data = snapshot(); data['generatedAt'] = (NOW - timedelta(hours=2)).isoformat()
        self.assertEqual(self.run_snapshot(data), 0)

    def test_duplicate_records_fail_closed(self):
        data = snapshot(); data['records'] *= 2
        self.assertEqual(self.run_snapshot(data), 0)

    def test_unknown_gap_does_not_repeat_old_alert(self):
        self.run_snapshot(snapshot())
        self.run_snapshot(snapshot('desconhecido', age=0))
        self.assertEqual(self.run_snapshot(snapshot(age=0)), 0)

    def test_smtp_failure_does_not_mark_sent_and_will_retry(self):
        def fail(*args):
            raise TimeoutError()
        with self.assertRaises(TimeoutError):
            alerts.process(snapshot(), self.store, 'tecnico@example.invalid', 'test-only', sender=fail, now=NOW)
        self.assertEqual(self.store.writes, 0)
        self.assertEqual(self.run_snapshot(snapshot()), 1)

    def test_both_models_use_one_message(self):
        data = snapshot(); data['records'] += snapshot('indisponivel', model='65')['records']
        self.assertEqual(self.run_snapshot(data), 2)
        self.assertEqual(len(self.messages), 1)
        body = self.messages[0].get_content()
        self.assertIn('NF-e', body); self.assertIn('NFC-e', body)
        self.assertIn('Sonik', body); self.assertIn('Brasília', body)

    def test_old_observation_cannot_rearm_an_incident(self):
        self.run_snapshot(snapshot(age=0))
        self.run_snapshot(snapshot('operacional', age=5))
        self.assertEqual(self.run_snapshot(snapshot(age=0)), 0)

    def test_public_state_contains_no_address_or_password(self):
        import json
        self.run_snapshot(snapshot())
        data = json.dumps(self.store.state)
        self.assertNotIn('example.invalid', data)
        self.assertNotIn('test-only', data)

    def test_disabled_without_secrets(self):
        with patch.dict(alerts.os.environ, {'GITHUB_ACTIONS': 'true', 'SEFAZ_GMAIL_ADDRESS': '',
                                          'SEFAZ_GMAIL_APP_PASSWORD': ''}):
            alerts.main(Path('not-read.json'))
        self.assertEqual(self.messages, [])

    def test_real_sender_uses_tls_without_real_connection(self):
        with patch.object(alerts.smtplib, 'SMTP_SSL') as factory:
            client = factory.return_value.__enter__.return_value
            message = alerts.message_for(snapshot()['records'], 'tecnico@example.invalid')
            alerts.send_gmail(message, 'tecnico@example.invalid', 'abcd efgh')
            self.assertEqual(factory.call_args.args, ('smtp.gmail.com', 465))
            self.assertTrue(factory.call_args.kwargs['context'].check_hostname)
            client.login.assert_called_once_with('tecnico@example.invalid', 'abcdefgh')
            client.send_message.assert_called_once()


if __name__ == '__main__':
    unittest.main()

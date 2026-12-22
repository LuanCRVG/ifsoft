"""Coleta somente fatos do painel público Sonik; não consulta nem emite DF-e."""
import argparse
import json
import re
import sys
import unicodedata
from datetime import datetime, timedelta, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.request import Request, urlopen

BRASILIA = timezone(timedelta(hours=-3))
UFS = dict(zip(
    'AC AL AM AP BA CE DF ES GO MA MG MS MT PA PB PE PI PR RJ RN RO RR RS SC SE SP TO'.split(),
    ['Acre', 'Alagoas', 'Amazonas', 'Amapá', 'Bahia', 'Ceará', 'Distrito Federal',
     'Espírito Santo', 'Goiás', 'Maranhão', 'Minas Gerais', 'Mato Grosso do Sul',
     'Mato Grosso', 'Pará', 'Paraíba', 'Pernambuco', 'Piauí', 'Paraná', 'Rio de Janeiro',
     'Rio Grande do Norte', 'Rondônia', 'Roraima', 'Rio Grande do Sul', 'Santa Catarina',
     'Sergipe', 'São Paulo', 'Tocantins']))
SOURCE = 'https://sefaz.sonik.com.br/'


class Node:
    def __init__(self, tag='', attrs=()):
        self.tag, self.attrs, self.children = tag, dict(attrs), []

    def text(self):
        return ' '.join(c.text() if isinstance(c, Node) else c for c in self.children).strip()

    def find_class(self, name):
        found = []
        for child in self.children:
            if isinstance(child, Node):
                if name in child.attrs.get('class', '').split():
                    found.append(child)
                found.extend(child.find_class(name))
        return found


class PageParser(HTMLParser):
    VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'param', 'source', 'track', 'wbr'}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node()
        self.stack = [self.root]

    def handle_starttag(self, tag, attrs):
        node = Node(tag, attrs)
        self.stack[-1].children.append(node)
        if tag not in self.VOID:
            self.stack.append(node)

    def handle_endtag(self, tag):
        for index in range(len(self.stack) - 1, 0, -1):
            if self.stack[index].tag == tag:
                del self.stack[index:]
                break

    def handle_data(self, data):
        if self.stack[-1].tag not in {'script', 'style'}:
            self.stack[-1].children.append(data)


def normalize(value):
    return ''.join(c for c in unicodedata.normalize('NFD', value.upper())
                   if unicodedata.category(c) != 'Mn').strip()


def parse_dashboard(html, model):
    page = PageParser()
    page.feed(html)
    expected = 'NFCE' if model == '65' else 'NFE'
    if not any(normalize(link.text()) == expected and
               'is-active' in link.attrs.get('class', '').split()
               for link in page.root.find_class('seg-btn')):
        raise ValueError('A fonte não confirmou o modelo solicitado')
    # Não confundir uma página de login/erro com ausência de falhas na SEFAZ.
    stamp = re.search(r'Verificado em\s+(\d{2}/\d{2}/\d{4})\s+às\s+(\d{2}:\d{2})', page.root.text())
    if not stamp:
        raise ValueError('Horário da fonte ausente')
    reference = datetime.strptime(' '.join(stamp.groups()), '%d/%m/%Y %H:%M').replace(tzinfo=BRASILIA)
    status_map = {'ATIVO': 'operacional', 'LENTO': 'lentidao', 'VERIFICANDO': 'sem-resposta',
                  'SEM RESPOSTA': 'sem-resposta', 'FORA DO AR': 'indisponivel'}
    records = {}
    for card in page.root.find_class('uf-card'):
        match = re.fullmatch(r'/uf/([A-Z]{2})(?:\?[^#]*)?', card.attrs.get('href', ''))
        if not match or match[1] not in UFS or match[1] in records:
            raise ValueError('UF inválida ou duplicada')
        uf = match[1]
        badges = card.find_class('badge')
        foot = card.find_class('uf-card-foot')
        authorizers = card.find_class('authorizer-pill')
        if not badges or len(foot) != 1 or len(authorizers) != 1:
            raise ValueError('Formato dos cartões mudou')
        # O segundo badge pode descrever contingência, não o status principal.
        status = status_map.get(normalize(badges[0].text()), 'desconhecido')
        clock = re.search(r'\b(\d{2}:\d{2}:\d{2})\b', foot[0].text())
        checked = None
        time_basis = 'consulta'
        if clock:
            checked = datetime.combine(reference.date(), datetime.strptime(clock[1], '%H:%M:%S').time(), BRASILIA)
            if checked > reference + timedelta(minutes=5):
                checked -= timedelta(days=1)  # Consulta anterior à meia-noite.
        elif status in {'lentidao', 'sem-resposta', 'indisponivel'}:
            # A fonte pode mostrar somente a duração da ocorrência. Não confundir
            # "Desde" com última consulta nem atribuir a hora de execução local.
            checked, time_basis = reference, 'painel'
        records[uf] = {
            'uf': uf, 'name': UFS[uf], 'model': model,
            'status': status,
            'authorizer': authorizers[0].text(),
            'checkedAt': checked.isoformat() if checked else None,
            'timeBasis': time_basis,
        }
    if set(records) != set(UFS):
        raise ValueError('A fonte não retornou as 27 UFs')
    return list(records.values())


def fetch_dashboard(model):
    url = SOURCE + ('?modelo=NFCE' if model == '65' else '')
    request = Request(url, headers={'User-Agent': 'LP-Central-Tecnica-Monitor/1.0', 'Accept': 'text/html'})
    with urlopen(request, timeout=20) as response:
        data = response.read(1_000_001)
        if len(data) > 1_000_000:
            raise ValueError('Resposta excedeu o limite')
        html = data.decode(response.headers.get_content_charset() or 'utf-8')
    return parse_dashboard(html, model)


def collect(fetcher=fetch_dashboard):
    records, errors = [], []
    for model in ['55', '65']:
        try:
            records.extend(fetcher(model))
        except Exception as error:
            errors.append(model)
            print(f'::warning::Fonte indisponível para modelo {model}: {type(error).__name__}', file=sys.stderr)
            records.extend({'uf': uf, 'name': name, 'model': model, 'status': 'desconhecido',
                            'authorizer': '', 'checkedAt': None} for uf, name in UFS.items())
    return {'schemaVersion': 1, 'generatedAt': datetime.now(timezone.utc).isoformat(),
            'sourceName': 'Monitor SEFAZ · Sonik Tecnologia', 'sourceUrl': SOURCE,
            'errors': errors, 'records': records}


def write_snapshot(output, snapshot):
    output.mkdir(parents=True, exist_ok=True)
    payload = json.dumps(snapshot, ensure_ascii=False, indent=2)
    (output / 'status.json').write_text(payload + '\n', encoding='utf-8')
    (output / 'status.js').write_text('window.LP_SEFAZ_SNAPSHOT = ' + payload + ';\n', encoding='utf-8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    result = collect()
    write_snapshot(args.output, result)
    print(f'Coleta concluída: {len(result["records"])} registros; {len(result["errors"])} fonte(s) indisponível(is).')

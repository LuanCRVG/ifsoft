"""Alertas de mudanças de situação no RJ. Credenciais somente no GitHub Actions."""
import base64
import copy
import json
import os
import re
import smtplib
import ssl
import sys
from datetime import datetime, timedelta, timezone
from email.message import EmailMessage
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen

BRANCH = 'monitor-sefaz-data'
ALERT_STATUSES = {'lentidao': 'Lentidão', 'indisponivel': 'Indisponibilidade'}
MODELS = {'55': 'NF-e', '65': 'NFC-e'}
BRASILIA = timezone(timedelta(hours=-3))


def parse_time(value):
    if not isinstance(value, str):
        return None
    try:
        stamp = datetime.fromisoformat(value.replace('Z', '+00:00'))
        return stamp if stamp.tzinfo else None
    except ValueError:
        return None


def plan_alerts(snapshot, previous, now):
    if previous.get('schemaVersion') != 1 or not isinstance(previous.get('models'), dict):
        raise ValueError('Estado de alertas inválido; não reiniciar para evitar repetições')
    if snapshot.get('schemaVersion') != 1 or not isinstance(snapshot.get('records'), list):
        raise ValueError('Coleta inválida')
    state = copy.deepcopy(previous)
    events = []
    generated = parse_time(snapshot.get('generatedAt'))
    if not generated or not now - timedelta(minutes=20) <= generated <= now + timedelta(minutes=5):
        return events, state
    for model in MODELS:
        if model in snapshot.get('errors', []):
            continue
        records = [r for r in snapshot['records'] if r.get('uf') == 'RJ' and r.get('model') == model]
        if len(records) != 1:
            continue
        record = records[0]
        checked = parse_time(record.get('checkedAt'))
        if not checked or not now - timedelta(minutes=20) <= checked <= now + timedelta(minutes=5):
            continue
        old = state['models'].get(model, {})
        if not isinstance(old, dict) or old.get('notifiedStatus') not in {None, *ALERT_STATUSES}:
            raise ValueError('Estado anterior inválido')
        last_checked = parse_time(old.get('checkedAt'))
        if last_checked and checked < last_checked:
            continue  # Não reabrir ocorrências com observações recebidas fora de ordem.
        status = record.get('status')
        if status not in {'operacional', *ALERT_STATUSES}:
            continue  # Sem resposta/dados ausentes não são confirmação de queda.
        entry = dict(old, checkedAt=record['checkedAt'], lastStatus=status)
        if status == 'operacional':
            entry['notifiedStatus'] = None  # Rearmar para a próxima ocorrência.
        elif old.get('notifiedStatus') != status:
            events.append(dict(record))
        state['models'][model] = entry
    return events, state


def mark_sent(state, events, now):
    result = copy.deepcopy(state)
    for event in events:
        entry = result['models'][event['model']]
        entry['notifiedStatus'] = event['status']
        entry['notifiedAt'] = now.isoformat()
    return result


def message_for(events, address):
    message = EmailMessage()
    summary = '; '.join(MODELS[e['model']] + ': ' + ALERT_STATUSES[e['status']] for e in events)
    message['Subject'] = '[Monitor SEFAZ RJ] ' + summary
    message['From'] = address
    message['To'] = address
    body = ['Monitor SEFAZ · Rio de Janeiro', '', 'Nova situação identificada na fonte de monitoramento:', '']
    for event in events:
        stamp = parse_time(event['checkedAt']).astimezone(BRASILIA).strftime('%d/%m/%Y %H:%M:%S')
        label = 'Verificação do painel-fonte' if event.get('timeBasis') == 'painel' else 'Consulta da fonte'
        body.extend([MODELS[event['model']] + ' (modelo ' + event['model'] + '): ' + ALERT_STATUSES[event['status']],
                     label + ': ' + stamp + ' (Brasília)',
                     'Fonte: https://sefaz.sonik.com.br/uf/RJ' + ('?modelo=NFCE' if event['model'] == '65' else ''), ''])
    body.extend(['Abrir o painel: https://luancrvg.github.io/ifsoft/monitor-sefaz/?uf=RJ', '',
                 'Dados do Monitor SEFAZ da Sonik Tecnologia, uma fonte independente.',
                 'Coleta programada a cada 10 minutos, sujeita a atrasos. Lentidão não confirma queda.',
                 'O mesmo estado não gera outro e-mail enquanto persistir. Mudanças de gravidade geram novo aviso.'])
    message.set_content('\n'.join(body))
    return message


def send_gmail(message, address, password):
    # TLS com validação padrão de certificado; não registrar login, senha ou destinatário nos logs.
    with smtplib.SMTP_SSL('smtp.gmail.com', 465, timeout=30, context=ssl.create_default_context()) as client:
        client.login(address, password.replace(' ', ''))
        client.send_message(message, from_addr=address, to_addrs=[address])


class AlertStateStore:
    def __init__(self, repository, token):
        self.url = 'https://api.github.com/repos/' + repository + '/contents/alert-state.json'
        self.token, self.sha = token, None

    def request(self, method, url, body=None):
        request = Request(url, data=json.dumps(body).encode() if body is not None else None,
                          headers={'Authorization': 'Bearer ' + self.token, 'User-Agent': 'LP-Monitor-SEFAZ',
                                   'Accept': 'application/vnd.github+json', 'X-GitHub-Api-Version': '2022-11-28'}, method=method)
        with urlopen(request, timeout=30) as response:
            return json.load(response)

    def read(self):
        try:
            result = self.request('GET', self.url + '?ref=' + BRANCH)
        except HTTPError as error:
            if error.code != 404:
                raise
            return {'schemaVersion': 1, 'models': {}}
        self.sha = result['sha']
        return json.loads(base64.b64decode(result['content']))

    def save(self, state):
        body = {'message': 'Atualizar controle de alertas SEFAZ RJ', 'branch': BRANCH,
                'content': base64.b64encode(json.dumps(state, ensure_ascii=False).encode()).decode('ascii')}
        if self.sha:
            body['sha'] = self.sha
        self.request('PUT', self.url, body)


def process(snapshot, store, address, password, sender=send_gmail, now=None):
    now = now or datetime.now(timezone.utc)
    previous = store.read()
    events, state = plan_alerts(snapshot, previous, now)
    if events:
        sender(message_for(events, address), address, password)
        state = mark_sent(state, events, now)  # Só registrar envio após aceitação do SMTP.
    if state != previous:
        store.save(state)
    return len(events)


def main(path):
    if os.environ.get('GITHUB_ACTIONS') != 'true':
        raise RuntimeError('Envio permitido somente dentro do GitHub Actions')
    address = os.environ.get('SEFAZ_GMAIL_ADDRESS', '').strip()
    password = os.environ.get('SEFAZ_GMAIL_APP_PASSWORD', '')
    if not address and not password:
        print('Alertas por e-mail desativados: configure os dois Secrets do Gmail.')
        return
    if not re.fullmatch(r'[A-Za-z0-9._%+-]+@gmail\.com', address, re.IGNORECASE) or not password.strip():
        raise ValueError('Configuração incompleta dos Secrets do Gmail')
    snapshot = json.loads(path.read_text(encoding='utf-8'))
    store = AlertStateStore(os.environ['GITHUB_REPOSITORY'], os.environ['GH_TOKEN'])
    count = process(snapshot, store, address, password)
    print(f'Alertas avaliados para o RJ: {count} mudança(s) enviada(s) ao SMTP.')


if __name__ == '__main__':
    try:
        main(Path(sys.argv[1]))
    except Exception as error:
        # Não imprimir respostas SMTP ou conteúdos que possam conter dados da conta.
        print(f'::error::Falha no alerta por e-mail ({type(error).__name__}). Verifique os Secrets e a execução.', file=sys.stderr)
        sys.exit(1)

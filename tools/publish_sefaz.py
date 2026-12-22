"""Publica apenas o feed na branch monitor-sefaz-data, dentro do GitHub Actions."""
import base64
import json
import os
import sys
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen

BRANCH = 'monitor-sefaz-data'


def publish(path):
    if os.environ.get('GITHUB_ACTIONS') != 'true':
        raise RuntimeError('Publicação permitida somente no workflow; coleta local não publica dados.')
    repository = os.environ['GITHUB_REPOSITORY']
    token = os.environ['GH_TOKEN']
    payload = path.read_bytes()
    data = json.loads(payload)
    if data.get('schemaVersion') != 1 or len(data.get('records', [])) != 54 or len(payload) > 200_000:
        raise ValueError('Feed inválido')

    def api(method, route, body=None):
        request = Request('https://api.github.com/repos/' + repository + route,
                          data=json.dumps(body).encode() if body is not None else None,
                          headers={'Authorization': 'Bearer ' + token,
                                   'Accept': 'application/vnd.github+json',
                                   'X-GitHub-Api-Version': '2022-11-28',
                                   'User-Agent': 'LP-Monitor-SEFAZ'}, method=method)
        with urlopen(request, timeout=30) as response:
            return json.load(response)

    try:
        api('GET', '/git/ref/heads/' + BRANCH)
    except HTTPError as error:
        if error.code != 404:
            raise
        default = api('GET', '')['default_branch']
        sha = api('GET', '/git/ref/heads/' + default)['object']['sha']
        api('POST', '/git/refs', {'ref': 'refs/heads/' + BRANCH, 'sha': sha})
    body = {'message': 'Atualizar monitor SEFAZ', 'branch': BRANCH,
            'content': base64.b64encode(payload).decode('ascii')}
    try:
        body['sha'] = api('GET', '/contents/status.json?ref=' + BRANCH)['sha']
    except HTTPError as error:
        if error.code != 404:
            raise
    api('PUT', '/contents/status.json', body)
    print('Feed atualizado na branch de dados. A branch principal não foi alterada.')


if __name__ == '__main__':
    publish(Path(sys.argv[1]))

# Monitor SEFAZ

O acesso **Monitor SEFAZ** na navegação principal abre `monitor-sefaz/index.html`. O estado inicial é RJ; o seletor oferece as 27 UFs e **Todos os estados**. A última UF fica guardada apenas no navegador. Os links aceitam `?uf=SP&modelo=65` (NF-e: 55, NFC-e: 65; sem modelo: ambos).

Os dados são do painel público **Sonik Tecnologia**, não de uma consulta própria aos serviços fiscais. A coleta lê somente as duas páginas públicas de resumo (NF-e e NFC-e), sem certificado, credencial, API privada ou incorporação do site em iframe. Fonte: https://sefaz.sonik.com.br/ . Se o formato da fonte mudar, o coletor precisa ser revisto.

## Ativar no GitHub

1. Faça o commit e o push dos arquivos normalmente. A publicação atual do GitHub Pages continua na branch principal; não mude a configuração de Pages.
2. Em **Actions**, abra **Atualizar monitor SEFAZ**. O primeiro push deste workflow inicia uma coleta; também existe **Run workflow** para executar manualmente.
3. Se o GitHub pedir permissão para habilitar Actions, habilite no seu repositório. O workflow solicita `contents: write` para manter uma branch exclusiva chamada **monitor-sefaz-data**. Ele cria essa branch automaticamente e atualiza somente `status.json` nela; não modifica nem faz commits na `main`.
4. Quando a primeira execução terminar, o painel passa a ler `https://raw.githubusercontent.com/LuanCRVG/ifsoft/monitor-sefaz-data/status.json`. Confira também o horário de cada serviço. Não é necessário cadastrar token: o workflow usa o token temporário fornecido pelo próprio GitHub.

A rotina é programada para os minutos 7, 17, 27, 37, 47 e 57 de cada hora. O GitHub pode atrasar execuções e desabilitar agendamentos em repositórios públicos sem atividade por 60 dias. O navegador busca o feed a cada minuto enquanto a página está visível; **Atualizar painel** busca o feed publicado, sem iniciar uma consulta nova à SEFAZ nem disparar o workflow.

Isso evita reconstruir e transferir todos os downloads do site a cada consulta. O feed faz commits automáticos somente na branch de dados. A página continua pública e somente leitura.

## Coleta local e validação

Com Python 3.13+ (somente biblioteca padrão):

```text
python -B tools/collect_sefaz.py --output monitor-sefaz/data
python -B -m unittest discover -s tests -p test_sefaz_collector.py
node --test tests/sefaz-model.test.cjs tests/sefaz-interface.test.cjs
```

O primeiro comando gera `status.json` e `status.js` com consultas reais. Ele não publica nem faz commit. `tools/publish_sefaz.py` é usado exclusivamente dentro do GitHub Actions e se recusa a publicar fora desse ambiente.

Ao abrir o HTML diretamente do computador, o painel usa a coleta incluída em `data/status.js`; atualização remota fica restrita à versão HTTP/HTTPS. Não são inventados estados verdes para a prévia. Após 20 minutos, as consultas antigas são marcadas como **Desatualizado**. O horário de coleta do painel não substitui o horário da consulta da fonte.

Quando a fonte mostra apenas a duração de uma ocorrência, o horário é identificado como **Verificação do painel-fonte**, usando o marco de verificação informado pela própria página. O início da ocorrência não é apresentado como horário da última consulta. Um serviço operacional sem horário de consulta fica sem informação atual confirmada.

**Sem resposta** e **Lentidão** não são interpretados como queda confirmada. Falha de rede, mudança no HTML, modelo incorreto, UFs ausentes e feed inválido nunca são transformados em indisponibilidade fiscal. Um erro na fonte de NFC-e não altera os registros válidos de NF-e. A indicação **Operacional** também não garante autorização de todas as notas.

Para um fork, ajuste a URL `feed` em `monitor.js`. Se o serviço de terceiros mudar, substitua o coletor mantendo o contrato `schemaVersion: 1` e as 54 combinações UF/modelo. Não informe `generatedAt` como `checkedAt`: isso faria uma consulta antiga parecer nova.

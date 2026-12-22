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
python -B -m unittest discover -s tests -p 'test_sefaz_*.py'
node --test tests/sefaz-model.test.cjs tests/sefaz-interface.test.cjs
```

O primeiro comando gera `status.json` e `status.js` com consultas reais. Ele não publica nem faz commit. `tools/publish_sefaz.py` é usado exclusivamente dentro do GitHub Actions e se recusa a publicar fora desse ambiente.

Ao abrir o HTML diretamente do computador, o painel usa a coleta incluída em `data/status.js`; atualização remota fica restrita à versão HTTP/HTTPS. Não são inventados estados verdes para a prévia. Após 20 minutos, as consultas antigas são marcadas como **Desatualizado**. O horário de coleta do painel não substitui o horário da consulta da fonte.

Quando a fonte mostra apenas a duração de uma ocorrência, o horário é identificado como **Verificação do painel-fonte**, usando o marco de verificação informado pela própria página. O início da ocorrência não é apresentado como horário da última consulta. Um serviço operacional sem horário de consulta fica sem informação atual confirmada.

**Sem resposta** e **Lentidão** não são interpretados como queda confirmada. Falha de rede, mudança no HTML, modelo incorreto, UFs ausentes e feed inválido nunca são transformados em indisponibilidade fiscal. Um erro na fonte de NFC-e não altera os registros válidos de NF-e. A indicação **Operacional** também não garante autorização de todas as notas.

Para um fork, ajuste a URL `feed` em `monitor.js`. Se o serviço de terceiros mudar, substitua o coletor mantendo o contrato `schemaVersion: 1` e as 54 combinações UF/modelo. Não informe `generatedAt` como `checkedAt`: isso faria uma consulta antiga parecer nova.

## Alertas por e-mail para o RJ

O mesmo workflow pode enviar um e-mail pelo Gmail para a própria conta, quando detectar **Lentidão** ou **Indisponibilidade** em NF-e ou NFC-e do RJ. Não envia alertas para outras UFs, para dados antigos, falha de coleta ou situação **Sem resposta**. Se as duas notas mudarem na mesma execução, o e-mail reúne os dois avisos.

O aviso ocorre na entrada de uma ocorrência ou mudança de gravidade, sem repetir o mesmo estado a cada 10 minutos. Uma consulta recente **Operacional** rearma o alerta para a próxima ocorrência; não é enviado e-mail de recuperação. Um intervalo sem dados não é tratado como recuperação. Na primeira execução com envio habilitado, uma ocorrência já em andamento também pode gerar aviso.

### Configurar uma vez

1. Na conta Gmail que fará o envio, ative a **Verificação em duas etapas** e crie uma **senha de app** chamada `Monitor SEFAZ`. A opção depende das políticas da conta: https://support.google.com/accounts/answer/185833?hl=pt-BR .
2. No repositório GitHub, abra **Settings → Secrets and variables → Actions → New repository secret** e cadastre:

   | Nome | Valor |
   | --- | --- |
   | `SEFAZ_GMAIL_ADDRESS` | Endereço Gmail que enviará e receberá os avisos. |
   | `SEFAZ_GMAIL_APP_PASSWORD` | Senha de app gerada pelo Google, não a senha normal da conta. |

3. Envie as alterações pelo seu commit/push e confira **Actions → Atualizar monitor SEFAZ**. Se já enviou os arquivos, execute **Run workflow** depois de cadastrar os Secrets. Esse comando consulta os dados reais: se houver uma ocorrência elegível, poderá enviar o aviso.

Não escreva o e-mail nem a senha nos arquivos do site ou nos comentários de commits. Os dois valores chegam ao processo por variáveis de ambiente privadas do workflow; o script não imprime os valores. O envio usa SMTP do Gmail com TLS e validação de certificado. Sem os dois Secrets, a etapa de alertas fica desativada e o monitor segue funcionando. Configuração parcial ou falha de envio deixa a etapa vermelha em Actions, sem interromper o feed já publicado.

O controle fica em `alert-state.json`, na mesma branch `monitor-sefaz-data`; contém apenas situação e horários por modelo, sem destinatário ou credenciais. Não exige commits manuais. Se o SMTP recusar o envio, a ocorrência não é marcada como avisada e será tentada na próxima coleta. Se o e-mail for aceito e a gravação do controle falhar depois, pode haver repetição na próxima tentativa; verifique a execução com erro no Actions. A aceitação pelo SMTP não garante entrega na caixa de entrada: confira também o spam.

O envio não foi ativado pela alteração local: depende dos Secrets e da publicação do workflow. Os testes de envio usam um servidor simulado, sem mandar mensagens reais.

# LP - Central Técnica

## Monitor SEFAZ

O acesso **Monitor SEFAZ** oferece filtro por UF, NF-e/NFC-e, horários das consultas e avisos de lentidão ou dados antigos, nos temas claro e escuro. A coleta automática é preparada em `.github/workflows/monitor-sefaz.yml`, com dados em uma branch separada, sem alterar a publicação atual do Pages. Veja [ativação e manutenção](monitor-sefaz/README.md). É necessário enviar também os arquivos ocultos da pasta `.github` no commit.

Alertas opcionais por Gmail avisam sobre lentidão ou indisponibilidade de NF-e/NFC-e no RJ, sem repetir a mesma situação. A ativação usa somente os Secrets `SEFAZ_GMAIL_ADDRESS` e `SEFAZ_GMAIL_APP_PASSWORD`; veja o passo a passo na documentação do monitor. Sem configuração, os e-mails permanecem desativados.

Site estático em HTML, CSS e JavaScript, com as abas **Notas técnicas**, **Briefing tecnológico**, **Download de Utilitários** e **CNAB Validator**, além de **Problemas no sistema** por acesso direto. Compatível com abertura local e GitHub Pages, sem servidor ou etapa de build.

A identidade pública é **LP**, iniciais de Luan Paranhos. O endereço do repositório e do GitHub Pages permanece o mesmo. Os identificadores internos `IFSOFT_PROBLEMAS`, `IFSOFT_BRIEFING` e a chave de tema foram preservados por compatibilidade; não são nomes exibidos no site.

O acabamento visual mantém filtros em faixas abertas, tamanhos consistentes nos controles, tabela com linhas alternadas e a primeira coluna fixa durante a rolagem horizontal. Os prazos de produção recebem destaque azul ou vermelho, conforme a urgência. As ocorrências mostram o responsável quando informado, preservando os carimbos de pendência e resolução. O briefing mantém a proporção das capas, evidencia a edição selecionada e organiza as fontes para leitura. Os dois temas usam essas mesmas regras; nenhum registro ou conteúdo editorial foi alterado.

O visual compartilhado usa cabeçalho azul-marinho, superfícies brancas e destaque azul, mantendo os filtros e cadastros fiscais existentes. O briefing é independente: não utiliza os registros ou prazos das outras abas. A primeira edição, de **07/10/2026**, contém somente a notícia real sobre KAI 1.1.1, as duas imagens ilustrativas fornecidas e **Publicado por: Luan Paranhos**. A publicação apresenta a notícia e suas fontes, sem sugestões de adoção ou pareceres da equipe.

Na entrada, um convite fechável destaca o briefing, e a indicação **Confira** pulsa suavemente acima da aba enquanto ela não está selecionada. A preferência de movimento reduzido mantém a indicação estática; não há GIF, coleta de dados nem alteração da aba inicial.

Para publicar o briefing, envie também `briefing.html`, `briefing.js`, `briefing.css`, `briefing-data.js`, `BRIEFING.md` e a pasta `imagens/briefing/`, além dos arquivos existentes. A notícia usa `briefing.html?edicao=...&noticia=...`; o retorno preserva a edição selecionada. Leia [BRIEFING.md](BRIEFING.md) para acrescentar edições, múltiplas notícias e imagens sem editar o layout.

Na listagem de notas, cada registro mostra apenas uma **observação resumida**. Clicar em qualquer área da linha da tabela ou do card no celular abre `nota.html?id=...`, com todas as observações organizadas por assunto, sumário, prazos e links do PDF e do ACBr. O título continua sendo um link com a indicação **Leia aqui**, acessível pelo teclado. Os links **Abrir NT** e **ACBr** mantêm seus destinos próprios; selecionar texto não abre a nota. Não há mais botão de expandir/recolher observações na tabela ou nos cards de celular. O link **Voltar às notas técnicas** retorna à lista.

A lista contém quatro notas reais. Em **26/10/2026**, os prazos da NT 2026.008 e da NFS-e NT 009 foram atualizados conforme os comunicados oficiais.

| Nota técnica | Documentos | Homologação | Produção | Prioridade |
| --- | --- | --- | --- | --- |
| NT 2026.010 v1.00 - DANFE Reforma Tributária | NF-e, modelo 55 | Não informada | 01/12/2026 | Urgente por marcação da equipe |
| NT 2026.008 v1.00 - Valor Líquido do Produto | NF-e/NFC-e, modelos 55/65 | 26/10/2026 | 16/11/2026 | Automática, pelos próximos 30 dias de produção |
| NT Conjunta 2025.001 v1.00 - CNPJ Alfanumérico | NF-e, NFC-e e MDF-e | 06/04/2026 | 06/07/2026 | Urgente manual, prazo já vencido |
| NT SE/CGNFS-e 009 v1.01 - NFS-e Padrão Nacional / RTC | NFS-e | 20/10/2026, primeira etapa | 01/12/2026, primeira etapa | Automática, sem urgência manual |

A primeira etapa da NFS-e NT 009 está em testes desde **20/10/2026**, com produção em **01/12/2026**. Até 30/11, a produção usa o leiaute anterior. Notas de ajuste e eventos RTC terão calendário próprio. A nota mantém `urgente: false`, com urgência automática nos 30 dias anteriores à produção; o conteúdo completo da NT não deve ser confundido com tudo já disponível nesta etapa.

Na NT 2026.008, **NB01-30** tem prazo específico: homologação em **01/02/2027** e produção em **01/03/2027**. O prazo principal do registro é **16/11/2026**, conforme o adiamento oficial; a urgência automática começa em **17/10/2026**. Datas específicas e regras futuras permanecem nas observações.

O cadastro do CNPJ alfanumérico preserva as datas do cronograma do PDF enviado. O complemento específico de schemas da NF-e/NFC-e, **NT 2026.004 v1.01**, informa homologação em **15/06/2026**; conferir os pacotes e comunicados aplicáveis antes de testar. A implantação dos sistemas da Receita Federal em **27/07/2026** e o primeiro CNPJ alfanumérico em **31/07/2026** são marcos distintos. A NFS-e não está no escopo da NT conjunta e exige conferência do padrão/provedor utilizado.

Os PDFs enviados estão em `documentos/`. Todas as quatro notas oferecem também o tópico do ACBr, incluindo a nota de CNPJ alfanumérico; os links aparecem na listagem e na página de detalhes. Os pontos de implementação, mapeamentos e dependências estão em [ANALISE-NT-2026-010.md](ANALISE-NT-2026-010.md), [ANALISE-NT-2026-008.md](ANALISE-NT-2026-008.md), [ANALISE-NT-2025-001.md](ANALISE-NT-2025-001.md) e [ANALISE-NT-009-NFSE.md](ANALISE-NT-009-NFSE.md).

## Prioridades do emissor

O início da aba Notas técnicas mostra somente três assuntos: **IBS/CBS nas NFS-e do Rio**, **Novo leiaute da NFS-e** e **Mudanças da NF-e**. Eles não aumentam o total de notas. O botão **Ver orientação** (ou clique no cartão) abre a mesma página `nota.html`, com o parâmetro `?prioridade=...`; os links anteriores `?id=...` continuam funcionando.

Para atualizar um texto ou andamento, abra **`prioridades-data.js`**, encontre o `id` do assunto (`rio-ibscbs`, `nfse-leiaute` ou `nfe-leiaute`) e edite o campo necessário. Exemplo:

```js
status: "verificar", // A verificar
// Troque por "adequacao" para Em adequação, ou "concluido" para Concluído.
```

Os três começam em **A verificar**. Esse andamento é manual: datas não concluem tarefas e o visitante não pode editar nada no site. `prazos` contém os marcos oficiais da orientação; `datasCard` contém os prazos resumidos no cartão. `revisadoEm` registra a revisão do conteúdo, não a conclusão do trabalho. As datas das notas continuam em `script.js` e devem ser mantidas coerentes quando houver novo comunicado oficial.

A apresentação fica em `prioridades.css` e `prioridades.js`. Publique esses arquivos e `prioridades-data.js`, junto dos HTML atualizados, `nota.js` e `script.js`. Não é necessário servidor, build, API ou login; os caminhos funcionam localmente e no GitHub Pages. As imagens da prévia não são usadas como fundo ou substitutas dos componentes reais.

## Tema claro ou escuro

O botão com ícone de lua/sol no canto superior direito alterna o tema em todas as abas, na leitura das notas, nas notícias e nas galerias. O tema claro continua sendo o padrão. A escolha fica somente no navegador, na chave `ifsoft.tema.v1` do `localStorage`, sem login, API ou alteração dos registros publicados. Ela é reaplicada antes dos estilos para evitar um clarão ao abrir outra página, e sincronizada entre abas abertas do mesmo site. Se o navegador bloquear esse armazenamento, o controle continua funcionando na página atual; na abertura local de HTML, a persistência entre arquivos depende do navegador.

Publique também `theme.js` e `theme.css`, além das três páginas HTML atualizadas. O tema não inverte nem recolore as imagens enviadas e mantém a impressão com fundo claro. Para voltar ao tema claro, use o ícone de sol. Os ícones têm descrição ao passar o mouse e o botão pode ser acionado pelo teclado.

## Como editar os registros

Abra o arquivo `script.js` e altere a lista `notasTecnicas`.

Cada registro segue este formato:

```js
{
  id: "nt-2026-011-v1-00",
  descricao: "Descrição da NT",
  resumo: "Uma observação curta para a listagem principal.",
  tipo: "Nota técnica",
  documento: ["NF-e", "NFC-e"],
  uf: "Todos",
  observacoes: [
    "Primeira observação",
    "Segunda observação"
  ],
  link: "https://link-da-nota-ou-informe",
  linkAcbr: "https://link-do-topico-acbr",
  vigente: true,
  urgente: false,
  entregue: false,
  dataAnalise: "2026-05-21",
  prazoHomologacao: "2026-07-01",
  prazoProducao: "2026-09-01"
}
```

Use datas no formato `AAAA-MM-DD`. O site exibe automaticamente no formato brasileiro.

`id` é um identificador único e estável para o link da nota; não mude o ID ao corrigir apenas o título ou o texto. `resumo` é a única observação exibida na listagem. A lista `observacoes` contém os textos completos, exibidos somente na página da nota. Tanto a lista quanto a página de detalhes usam o mesmo cadastro em `script.js`: não duplique os dados em `nota.js` ou no HTML. Para cadastros antigos sem `id` ou `resumo`, o site usa a descrição como identificador e a primeira observação como resumo.

A busca principal continua consultando todas as observações, mesmo as que estão somente na página de detalhes. O sumário dessa página usa o assunto que precede `:` no começo de uma observação, quando houver; observações sem esse prefixo recebem um título genérico. O texto original permanece completo.

Se os prazos não tiverem sido publicados, use `prazoHomologacao: ""` e/ou `prazoProducao: ""` para deixar os campos sem data. Não use datas de publicação ou regras específicas como substitutas do cronograma geral. `linkAcbr` é opcional. O campo `vigente` identifica a versão de referência da NT; o prazo de produção é informado separadamente.

Quando a publicação trouxer somente mês ou um prazo textual, deixe `prazoProducao: ""` e acrescente, por exemplo, `prazoProducaoTexto: "Até 01/2027"`. O texto aparece na tabela, no cartão e nos detalhes com a indicação **Sem dia definido**, sem inventar uma data para ordenação, urgência automática ou próximos prazos. Explique nas observações eventuais diferenças entre o cronograma da NT e a aplicação no componente. `linkComparativo` é opcional e exibe um link separado para o material explicativo da equipe; mantenha `link` apontando para a NT.

Os documentos fiscais são **NF-e**, **NFC-e**, **NFS-e** e **MDF-e**. Para uma nota de um único documento, use, por exemplo, `documento: "NFS-e"`. Para uma nota que se aplica a mais de um, use `documento: ["NF-e", "NFC-e"]`. A nota será encontrada nos filtros de ambos os documentos, sem duplicar o total de registros.

## Notas urgentes

O campo `urgente: true` marca a nota como urgente manualmente. Use `urgente: false` para deixar a prioridade sob a regra automática.

Quando a adequação estiver concluída, use `entregue: true` no registro da nota e deixe `urgente: false`. O site mostra **Entregue** em verde na listagem e nos detalhes, mantendo a data oficial de produção. Uma nota entregue deixa de contar como urgente e de aparecer nos próximos prazos, mas continua na lista e pode permanecer vigente. Para reabrir a entrega, use `entregue: false`. Não informar esse campo equivale a `false`.

Uma nota vigente é considerada urgente automaticamente quando o prazo de **produção** é hoje ou está nos próximos 30 dias. Prazos vencidos não geram urgência automática; uma marcação manual permanece ativa até você alterar o campo. O período pode ser alterado em `PRAZO_URGENTE_DIAS`, no início do `script.js`.

Ao clicar em **Urgentes**, o site limpa os filtros anteriores, mostra todas as notas urgentes e ordena pelo prazo de produção, da data mais próxima para a mais distante. Registros sem prazo ficam no final. A busca e o filtro de documento podem refinar essa lista. **Total** mostra tudo novamente e **Vigentes** mostra apenas as normas vigentes.

Os indicadores contam todos os registros cadastrados; o número de resultados informa quantos estão sendo exibidos. Os registros de demonstração foram removidos.

## Problemas no sistema

A aba **Problemas no sistema** fica oculta na navegação normal, sem sino ou contador visível para quem abre as outras áreas. Para consultar os registros, abra `https://luancrvg.github.io/ifsoft/index.html#problemas-no-sistema` ou, localmente, `index.html#problemas-no-sistema`. Guarde esse endereço nos favoritos. A aba aparece somente enquanto essa seção está aberta; ao mudar para outra aba, ela volta a ficar oculta. A navegação por teclado também ignora a aba quando oculta.

O rodapé da página principal também oferece um link pequeno **Problemas no sistema**, sem animação ou destaque de alerta. Ao clicar, a seção é aberta e o foco vai para sua aba. O link respeita a abertura em nova aba pelo navegador e funciona com caminhos locais e do GitHub Pages.

Isso é apenas uma organização visual, não uma proteção de acesso: quem usar o link do rodapé ou conhecer o endereço poderá consultar a seção, e os arquivos continuam públicos. Não há autenticação, senha ou garantia de acesso exclusivo. Todos os registros, filtros, imagens e estados visuais dos problemas foram preservados.

A aba pública é **somente para consulta**. Visitantes podem visualizar os detalhes, buscar, filtrar e ordenar as ocorrências. Não há formulário de cadastro, edição, exclusão, importação, resolução ou reabertura no site. A área continua sem ocorrências fictícias.

Os textos de **Problema relatado**, **Parecer técnico**, **Possível solução** e **Passos para reproduzir** aparecem completos. Os indicadores de urgência contam somente os problemas ainda não resolvidos. Os filtros desta aba são independentes dos filtros das notas técnicas.

### Como você cadastra e atualiza os problemas

A manutenção é feita no arquivo `problemas-data.js`, com acesso de edição ao repositório do GitHub. Não existe uma senha administrativa ou um modo de edição escondido na página pública.

1. Abra `problemas-data.js` no editor ou no seu repositório do GitHub.
2. Adicione ou altere os objetos dentro da lista `window.IFSOFT_PROBLEMAS`.
3. Salve e publique a alteração na branch configurada no GitHub Pages.
4. Aguarde a atualização e recarregue o site. Todos os visitantes verão a nova versão publicada.

Exemplo de estrutura (não incluído na lista pública):

```js
window.IFSOFT_PROBLEMAS = [
  {
    id: "PRB-20261002-001",
    titulo: "Título do problema",
    modulo: "NF-e",
    versao: "",
    status: "analise",
    prioridade: "urgente",
    ambiente: "producao",
    responsavel: "",
    dataRelato: "2026-10-02",
    prazo: "",
    problemaRelatado: "Descreva o problema relatado.",
    parecerTecnico: "Registre a análise técnica.",
    solucao: "Registre uma possível solução.",
    passosReproducao: "",
    imagensProblema: [],
    imagensParecer: [],
    imagensSolucao: [],
    criadoEm: "2026-10-02T12:00:00.000Z",
    atualizadoEm: "2026-10-02T12:00:00.000Z"
  }
];
```

Use um `id` único por ocorrência, somente com letras, números, hífen ou sublinhado. Para adicionar mais registros, separe os objetos por vírgulas. Datas usam `AAAA-MM-DD`; `prazo` pode ficar vazio. Atualize `atualizadoEm` ao revisar um registro e preserve `criadoEm`. O título, a data do relato e o problema relatado são obrigatórios. O limite é de 500 ocorrências.

- `status`: `relatado`, `analise`, `correcao` ou `resolvido`. A resolução ou reabertura é feita alterando este campo no arquivo.
- `prioridade`: `normal`, `alta` ou `urgente`.
- `ambiente`: `producao`, `homologacao`, `ambos` ou `nao-aplica`.
- `modulo`: `NF-e`, `NFC-e`, `NFS-e`, `MDF-e`, `Cadastros`, `Financeiro`, `Relatórios`, `Integrações` ou `Outros`.

Problemas com `status: "resolvido"` aparecem em verde, com um símbolo de confirmação e o carimbo **RESOLVIDO** no card e no cabeçalho dos detalhes. Problemas com `status: "correcao"` recebem destaque laranja de obra, capacete, martelo animado e carimbo **EM CORREÇÃO**, mantendo a contagem como ocorrência em aberto. O carimbo pulsa suavemente a cada 2,8 segundos, sem piscar o texto. A animação usa CSS e os ícones locais do Lucide, sem GIF externo; a preferência de movimento reduzido e a impressão mantêm tudo estático. Relatados e em análise mostram um relógio e **Aguardando solução**, sem mudar sua prioridade. Os três estados visuais são adaptados aos temas claro e escuro.

A lista mantém sempre a sequência **Em correção**, **Relatado**, **Em análise** e **Resolvido**, inclusive depois de buscar ou filtrar. O seletor de ordenação organiza os registros somente dentro de cada status, por prioridade, atualização, data do relato ou título. Na opção padrão por prioridade, urgentes vêm antes de alta e normal; empates usam a atualização mais recente. Os registros publicados não são reordenados nem alterados no arquivo de dados.

O site lê **somente a lista publicada**. Alterações locais salvas pela versão anterior não são carregadas nem apagadas por esta versão. Preserve eventuais backups antigos antes de limpar os dados do navegador.

Para que somente você altere a publicação, mantenha sua conta do GitHub e o acesso de escrita ao repositório sob seu controle. O site, o arquivo de dados e os PDFs continuam públicos. Não publique senhas, tokens, dados pessoais de clientes ou informações comerciais confidenciais.

### Imagens dos problemas

Cada registro aceita três campos opcionais: `imagensProblema` (relato), `imagensParecer` (parecer técnico) e `imagensSolucao` (possível solução). Os dois registros atuais têm esses campos vazios, sem imagens de demonstração. As áreas **Imagens do relato**, **Imagens do parecer** e **Imagens da solução** ficam visíveis mesmo com `[]`, mostrando a contagem zero e **Nenhuma imagem cadastrada.** Não há botão público de envio; o cadastro continua sendo feito no arquivo.

Quando tiver uma captura de tela, coloque o arquivo na pasta `imagens/problemas/` e preencha a lista correspondente em `problemas-data.js`. Exemplo para o relato:

```js
imagensProblema: [
  {
    arquivo: "imagens/problemas/erro-devolucao.png",
    legenda: "Mensagem exibida ao emitir a devolução"
  }
],
imagensParecer: [],
imagensSolucao: [],
```

`arquivo` é o caminho da imagem e `legenda` é opcional. Use caminhos relativos com `/`, sem a barra inicial, sem caminhos do Windows e sem sair da pasta do site. Arquivos locais podem ser PNG, JPG/JPEG, WebP, GIF ou AVIF. Também são aceitos endereços completos HTTPS, sem usuário ou senha no endereço. Prefira arquivos locais para não depender de serviços externos.

Cada campo aceita até dez imagens. Para adicionar mais, separe os objetos por vírgulas. Não mude os nomes `arquivo` e `legenda`. Ao publicar, envie ao GitHub tanto o `problemas-data.js` atualizado quanto os arquivos de imagem; informar apenas o nome do arquivo não envia a imagem.

As miniaturas aparecem abaixo do texto correspondente, na área de imagens de cada campo. Ao clicar, a imagem abre ampliada, sem recorte, em uma janela com legenda. Há navegação pelas imagens do mesmo campo, fechamento pelo botão, por Escape ou pelo fundo da janela, e um link para abrir o arquivo original. As setas esquerda/direita também navegam entre as imagens. Falhas de carregamento são sinalizadas; o aviso de campo vazio é substituído pela galeria quando houver imagens cadastradas.

Ao atualizar esta versão no GitHub, publique também `index.html`, `styles.css` e `problemas.js`; alterar apenas `problemas-data.js` não atualiza a interface. O HTML usa uma versão na URL dos estilos e do script de problemas para evitar que o navegador reutilize os arquivos antigos após a publicação.

Esta funcionalidade não permite upload ou edição por visitantes. Antes de publicar capturas de tela, oculte dados pessoais, senhas, tokens e informações confidenciais; as imagens publicadas no GitHub Pages são públicas.

### Arquivos e navegação

`problemas-data.js` contém os registros publicados; `problemas.js` controla exclusivamente a consulta, a lista e os filtros; `navigation.js` controla as abas. Os cadastros de notas continuam em `script.js`, sem alteração.

É possível abrir diretamente `index.html#notas-tecnicas` ou `index.html#problemas-no-sistema`. As abas também respondem às setas do teclado, Home e End, e à navegação voltar/avançar do navegador. Nenhum problema foi criado a partir das notas técnicas: são cadastros diferentes.

## Ícone do navegador

O favicon usa um monograma **LP** branco sobre azul, também usado no cabeçalho. Ele aparece na aba do navegador na página principal, nos detalhes das notas e na leitura do briefing.

`favicon.svg` é a versão vetorial; `favicon-32.png` e `favicon.ico` são alternativas para outros navegadores. O ICO inclui tamanhos de 16, 32 e 48 pixels. `apple-touch-icon.png` tem 180 pixels e identifica o site quando adicionado à tela inicial de dispositivos Apple.

Publique os quatro arquivos de ícone junto com `index.html`, `nota.html` e `briefing.html`. Os caminhos são relativos para funcionar também no endereço de projeto do GitHub Pages. Ao trocar o desenho no futuro, atualize os arquivos derivados e a versão `?v=...` dos links nas três páginas, pois navegadores podem manter favicons antigos em cache.

## Download de Utilitários

A quarta aba é acessível em `index.html#download-de-utilitarios`. O primeiro programa é **Firebird Care 1.0.4**, para Windows 10/11 x64, desenvolvido por Luan Paranhos. O botão baixa o ZIP completo, sem executar o programa no navegador. O cadastro informa tamanho e SHA-256, traz as orientações do pacote e um aviso para preservar o banco original e trabalhar em uma cópia. Não há upload, cadastro ou edição por visitantes.

Logo abaixo fica **IF Fix 0.9**, também desenvolvido por Luan Paranhos, com ferramentas de correção de instalação, DLLs/MSXML e rede no Windows. O download é um RAR de 91,7 MiB, pois o executável e o ZIP originais excedem o limite de arquivos do repositório. O RAR preserva o EXE e os documentos originais; é necessário extrair com WinRAR ou 7-Zip. O cartão informa .NET Framework 4.8, Windows 10 versão 1607 ou posterior ou Windows 11, permissões administrativas, compatibilidade da fbclient e a necessidade de homologação em um computador de teste. A versão 0.9 aceita várias pastas na correção de instalação, com o mesmo perfil servidor/estação, backup e resultado separados para cada destino. A escolha de criar ou não um ponto de restauração na correção de rede foi preservada, com backup das configurações nos dois casos; também foi mantido o ajuste de economia de energia dos adaptadores quando o driver permitir. Os pacotes 0.6 e 0.8 continuam nos endereços anteriores. O aplicativo não foi executado para atualizar o download no site.

A apresentação usa duas pastas principais empilhadas, **Utilitários** e **Schemas**, ambas recolhidas ao carregar a página. Utilitários contém Firebird Care e IF Fix, nessa ordem, com as orientações de cada pacote. Schemas contém **Schemas NFS-e**, **Schemas MDF-e** e **Schemas NF-e**, também recolhidas. Os conjuntos municipais e o Padrão Nacional ficam juntos dentro de Schemas NFS-e. Os cabeçalhos recebem ícones de pasta, contadores, cores distintas e setas de expansão, com adaptação ao celular e aos dois temas. Cada pasta abre e fecha de forma independente pelos controles nativos `details/summary`, sem salvar o estado entre carregamentos. O endereço do Firebird Care não mudou; os schemas agora ficam em `downloads/Schemas/`.

Os dados ficam em `utilitarios-data.js`; `utilitarios.js` cria os cartões e `utilitarios.css` define sua apresentação nos temas claro e escuro. Para publicar, inclua esses três arquivos, a pasta `downloads/`, os ícones em `imagens/utilitarios/` e as páginas e estilos alterados. Não basta publicar somente o HTML: os pacotes de download precisam estar no repositório. Leia [downloads/README.md](downloads/README.md) para atualizar versões e evitar limites de tamanho do GitHub.

As quatro abas usam a mesma navegação por clique, setas, Home e End. No celular, ficam em duas colunas com espaço para o aviso do briefing. A aba inicial e os endereços existentes permanecem iguais.

### SchemasNFSe

A pasta **Schemas NFS-e**, dentro de **Schemas**, contém dois conjuntos na mesma lista: **Duque de Caxias (Regime Normal) → Emissor ISSNet** e **SchemasNFSe (Padrão Nacional)**. A busca inclui nome, padrão, regime e emissor, sem distinguir acentos. O conjunto nacional não recebe UF e continua disponível ao filtrar uma UF, pois não pertence a um único município. Em 03/11/2026, os conjuntos municipais de Araruama, Niterói, Rio de Janeiro, Santo André, São Caetano do Sul, São Paulo e Saquarema foram removidos do cadastro e das pastas de download, conforme solicitado. Os pacotes de Duque de Caxias e do Padrão Nacional foram preservados.

As pastas municipais ficam em `downloads/Schemas/SchemasNFSe/`; os metadados e os nomes exibidos ficam em `schemas-nfse-data.js`. `padrao`, `regime` e `emissor` são campos opcionais para identificar cada conjunto. Consulte [downloads/Schemas/SchemasNFSe/README.md](downloads/Schemas/SchemasNFSe/README.md) para atualizar os pacotes.

O conjunto **SchemasNFSe (Padrão Nacional)** aparece como um item da lista de Schemas NFS-e, sem outra pasta expansível. Seus 11 XSDs recebidos em `SchemasNFSe.rar` estão em `downloads/Schemas/SchemasNFSe/PadraoNacional/`, junto do ZIP de download. A única pasta externa do RAR foi retirada; os nomes e bytes dos XSDs e suas referências locais foram preservados. O registro `id: "nfse-nacional"` em `LP_SCHEMAS_NFSE`, no arquivo `schemas-nfse-data.js`, guarda os metadados e a atualização de **03/11/2026**; `nacional: true` identifica esse tipo de conjunto, que usa `nome` sem inventar município ou UF. `schemas-nfse.js` monta a lista única. Para publicar, inclua os dois scripts, `index.html`, a pasta reorganizada e as exclusões municipais. Os utilitários, MDF-e, NF-e e as demais abas foram preservados.

### SchemasMDFe

A pasta **Schemas MDF-e**, também dentro de **Schemas**, oferece o ZIP completo dos 88 XSDs fornecidos em 15/10/2026. Os arquivos soltos e o ZIP ficam em `downloads/Schemas/SchemasMDFe/`, com nomes e bytes preservados. O pacote reúne diferentes versões; confirme o leiaute aplicável antes de substituir schemas no sistema.

Os metadados ficam em `schemas-mdfe-data.js` e a lista é montada por `schemas-mdfe.js`. Ao atualizar o pacote, atualize também a quantidade, o tamanho, o SHA-256 e a versão de cache do cadastro em `index.html`. Consulte [downloads/Schemas/SchemasMDFe/README.md](downloads/Schemas/SchemasMDFe/README.md). Para publicar esta reorganização, inclua a pasta `downloads/Schemas/`, os novos scripts e os arquivos alterados; a pasta antiga `downloads/SchemasNFSe/` foi movida, não duplicada.

### SchemasNFe

A pasta **Schemas NF-e** oferece dois ZIPs independentes: **Normal (sem Reforma Tributária)**, com 158 XSDs, e **Padrão Nacional (Com Reforma Tributária)**, com 200 XSDs. Os nomes seguem a identificação fornecida pela equipe, sem certificar vigência ou compatibilidade. Os arquivos ficam em `downloads/Schemas/SchemasNFe/Normal/` e `downloads/Schemas/SchemasNFe/PadraoNacional/`, sem misturar conjuntos. As cópias idênticas do segundo envio não foram duplicadas; o RAR original foi preservado em `Originais/`, separado dos downloads ZIP.

O cadastro fica em `schemas-nfe-data.js`; `schemas-nfe.js` monta a lista com os estilos já existentes. Para atualizar, altere o conjunto correto, recrie seu ZIP e revise os metadados e a versão de cache em `index.html`. Consulte [downloads/Schemas/SchemasNFe/README.md](downloads/Schemas/SchemasNFe/README.md). Publique os novos scripts, o HTML e a pasta completa de NF-e. Os downloads de NFS-e, MDF-e e Firebird Care permanecem independentes.

## Como publicar no GitHub Pages

1. Crie um repositório no GitHub.
2. Envie os arquivos `index.html`, `nota.html`, `nota.js`, `styles.css`, `script.js`, `navigation.js`, `problemas.js`, `problemas-data.js`, `README.md`, `favicon.svg`, `favicon-32.png`, `favicon.ico`, `apple-touch-icon.png`, os arquivos `ANALISE-NT-*.md` e as pastas `vendor/`, `documentos/` e `imagens/` para a raiz do repositório. `nota.html` e `nota.js` são necessários para os links de observações completas; os arquivos de favicon identificam o site na aba do navegador; `vendor/` contém os ícones locais do Lucide e sua licença; `documentos/` contém as NTs em PDF; `imagens/problemas/` recebe as capturas de tela das ocorrências. Envie os arquivos extraídos do ZIP, não somente o ZIP.
3. No GitHub, acesse `Settings` > `Pages`.
4. Em `Build and deployment`, escolha `Deploy from a branch`.
5. Selecione a branch `main` e a pasta `/root`.
6. Salve e aguarde o GitHub gerar o link do site.

Se preferir publicar dentro de uma pasta `docs`, coloque estes arquivos em `docs/` e selecione essa pasta nas configurações do GitHub Pages.

Não é necessário instalar pacotes ou executar um build. Todos os recursos usam caminhos relativos e funcionam tanto abrindo `index.html` diretamente quanto no GitHub Pages.

## CNAB Validator

O acesso **CNAB Validator** abre diretamente `cnab-validator/index.html` na mesma aba do navegador, usando a página completa. A ferramenta oferece o link **Central Técnica** para voltar ao site. O endereço anterior `index.html#cnab-validator` redireciona para essa página, preservando os favoritos antigos.

No módulo Safra CNAB400, o técnico informa a agência completa de5 posições e a conta completa de9 posições recebidas por e-mail. A conta é separada automaticamente em8+DV, preservando zeros, e o cedente é calculado em tempo real como agência5+contaComDV9. O DV da agência0 é padrão editável do nosso Sistema, sem confirmação de DV oficial pelo banco, e não é concatenado. A carteira1 recebida é mostrada como01 somente no cadastro do Sistema. O exemplo é exclusivamente fictício: NOME DA EMPRESA, agência12345 - Barra, conta001234567 e cedente12345001234567. As regras do validador da remessa não são modificadas por essa configuração.

Arquivos bancários permanecem na memória do navegador; não são enviados, gravados no repositório ou persistidos automaticamente. Estão disponíveis visualizador de posições, relatórios PDF/JSON, limpeza da sessão e exemplos explicitamente sintéticos. A configuração e a conferência de CNAB400 estão disponíveis para Safra, Itaú e Santander, com módulos e referências próprios. Os demais bancos e CNAB240 permanecem indisponíveis. As referências e os limites da conferência estão em `cnab-validator/docs/regras-safra.md` e `cnab-validator/docs/regras-itau.md` e `cnab-validator/docs/regras-santander.md`.

Para publicar, envie `index.html`, `navigation.js`, `cnab-portal.css` e toda a pasta `cnab-validator/`. Os pacotes JavaScript prontos estão incluídos; o site continua abrindo diretamente pelo arquivo e no GitHub Pages, sem instalação. Para desenvolver o módulo, execute `npm run build` e `npm test` dentro de `cnab-validator/` antes de publicar mudanças. O empacotador usa apenas Node e preserva os fontes ES Modules.


Santander CNAB400: análise em 11/11/2026 com manual H7800 V2.38, Outubro/2026, recebido do banco. Cadastro no Sistema com carteira/modalidade 101, agência de 4 dígitos e DV 0 em campo separado, convênio vazio e transmissão C400 de 20 posições. O complemento técnico é calculado da conta e não é um campo do Sistema. Exemplos públicos fictícios. Confira `cnab-validator/docs/configuracao-santander.md` e `cnab-validator/docs/regras-santander.md` para formatos, vigências e limites.

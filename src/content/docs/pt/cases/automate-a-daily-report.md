---
caseCategory: team
directoryOrder: 110
contentType: case
title: Automatizar o relatório diário — do snapshot offline a um relatório verificável
description: Pratique relatórios diários automatizados com snapshots sintéticos de commits, CI e PRs, incluindo implementação de referência, dados vazios, timestamps corrompidos, validação independente e recuperação.
audiences: [team, developer]
task: daily-report
casePreparation: repository
level: beginner
estimatedMinutes: 75
outputs: [markdown, python]
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: A implementação de referência em Python e a validação independente foram executadas, cobrindo 19 casos CLI e hashes de entrada; somente materiais sintéticos offline foram verificados, sem testes de integração com plataformas reais, execução agendada ou operação por leitores comuns.
  environment: Darwin / arm64, Python 3.12.11; somente biblioteca padrão, sem rede ou dependências de terceiros.
  evidence:
    - label: Ver registros reais de execução desta página
      href: "#实际运行记录"
prev:
  link: /pt/cases/
  label: Escolher tarefa prática
next:
  link: /pt/skills/examples/automation-skill/
  label: Consolidar um Skill de automação
assets:
  - path: /downloads/daily-report/daily-report-1.0.0.zip
    purpose: Snapshot offline, script de referência para o relatório diário, script de validação e amostras de falha
    license: CC0-1.0
    version: 1.0.0
locale: pt
source_locale: zh-CN
source_revision: '93c71a3'
translation_status: draft
translated_at: 2026-11-30
---

Esta página trata de um trabalho repetitivo: reunir commits, integração contínua (CI, o processo de verificações automáticas) e pull requests (PRs) num relatório diário, sem escrever “tudo normal” quando “não há registros”. Ao terminar, você conseguirá entregar um relatório Markdown com fontes e critérios e fazer o mesmo script parar explicitamente diante de entradas inválidas.

O exercício usa o repositório fictício `sample-lantern`, não lê o repositório atual do manual nem exige conta numa plataforma real. Os 60–90 minutos são uma estimativa editorial, ainda não cronometrada com leitores. Basta saber executar comandos no terminal; a implementação de referência exige Python 3.10+, sem pacotes de terceiros.

![Três grupos de registros passam por um funil com barreira e formam um relatório; registros anômalos ficam de fora para conferência](/illustrations/pt/a1-daily-report-gate.webp)

## Exemplo mínimo

Observe primeiro a relação entre entrada e saída completas, sem conectar já à execução diária. Abra `examples/complete-workflows/team/daily-report/` no repositório; todos os comandos abaixo são executados nesse diretório:

```sh
python3 scripts/generate-daily.py starter/snapshot.json
```

O comando imprime Markdown na saída padrão, onde o terminal mostra os resultados; não salva um arquivo automaticamente. As linhas principais da saída normal são:

```text
提交数：2
运行数：2；成功：1；失败：1；待定：0
开放数：2
```

Há uma falha de CI, mas o gerador ainda sai com código `0`: ele relatou a falha corretamente, o que não significa que todos os testes passaram. Entrada, geração do relatório e verificações do projeto são três níveis distintos; não use um único “sucesso” para explicar todos.

O exercício ainda não inclui coletor em tempo real. Um “snapshot do repositório” é um arquivo JSON com commits, execuções de CI e estados de PR visíveis num momento fixo. Ele é sintetizado por script, não resulta de `git log`; assim os mesmos casos-limite podem ser conferidos repetidamente com materiais da mesma versão.

## Materiais e contrato de entrega

[Ver README dos materiais](https://github.com/hopecyb/CodexHandbook/blob/main/examples/complete-workflows/team/daily-report/README.md). Também é possível [baixar o pacote completo de exercícios v1.0.0 (ZIP)](/downloads/daily-report/daily-report-1.0.0.zip). Não confunda os caminhos do repositório abaixo com páginas do site no navegador.

```text
daily-report/
├── README.md、LICENSE.md、brief.md
├── starter/
│   ├── snapshot.json、data-dictionary.md
│   └── failures/empty.json、bad-timestamp.json
├── prompts/01-explore.md、02-implement.md、03-accept.md
├── scripts/make-fixtures.py、generate-daily.py
├── solution/daily.md、empty.md
└── validation/check.py、input-manifest.json、record.md
```

`brief.md` contém o briefing; `starter/`, a entrada original; `prompts/` separa exploração, implementação e aceitação; `solution/` guarda saídas estáticas de referência; `validation/` guarda verificações independentes e evidências reais. O diretório também preserva diffs de antes/depois da edição e materiais de autoverificação do rollback, descritos no README; não são dependências da execução do relatório diário.

Durante o exercício, escreva sua implementação e relatórios somente em `my-output/`, preservando as referências. Todas as entradas demonstrativas são sintéticas; a licença está em `LICENSE.md`. Não é necessário copiar histórico real de repositórios, registros de trabalho ou credenciais de plataformas.

## Exercício completo

### 1. Explore a entrada e confirme o que o relatório conta

Passe este prompt ao Codex para que leia os materiais antes de escrever código:

```text
Leia brief.md, starter/data-dictionary.md e starter/snapshot.json.
Não consulte scripts ou solution ainda. Liste caminhos, campos, janela e IDs incluídos/excluídos.
Distinga o filtro temporal de commits e CI do critério de snapshot dos PRs.
Explique como tratar arrays vazios, arquivos ausentes e timestamps inválidos.
Proponha seções de saída e tabela de códigos de saída, sem adivinhar causas de falha de CI ausentes do snapshot.
```

A janela do snapshot vai de `2026-11-29T09:00:00+08:00` a `2026-11-30T09:00:00+08:00`, horário de Pequim, com início inclusivo e fim exclusivo. Assim, entre períodos consecutivos, um commit no limite superior não é contado duas vezes.

| Dados | Critério de inclusão | Resultado da amostra fixa |
|---|---|---|
| Commits | Timestamp do commit dentro da janela | `a100001`, `a100002`; 2 no total |
| CI | Timestamp da execução dentro da janela; cada execução conta separadamente | `ci-101` passou; `ci-102` falhou |
| PRs | `state=open` no momento do snapshot, incluindo rascunhos | 21 aguardando revisão, 22 rascunho; 2 no total |

`a100003` está um segundo antes do início e `a100004` exatamente no fim; ambos ficam de fora. `ci-100` é anterior à janela; seu sucesso não deve substituir a falha dentro dela. O PR 20 está fechado e não entra na lista de abertos.

Os PRs não têm campo de criação; portanto, o relatório só pode dizer “atualmente abertos”, não “dois novos PRs hoje”. Da mesma forma, o snapshot de CI não tem logs, duração ou associação com commits: não permite dizer “problemas de qualidade do código fizeram a verificação falhar” ou “este commit passou nos testes”. Preserve as lacunas de dados, sem preenchê-las com uma narrativa fluida.

### 2. Transforme os critérios num programa reproduzível

Após confirmar os critérios, use `prompts/02-implement.md`. Os requisitos centrais podem ser copiados assim:

```text
Implemente o gerador em my-output/generate-daily.py usando somente a biblioteca padrão Python.
Interface: python3 my-output/generate-daily.py starter/snapshot.json.
Valide primeiro todos os campos, tipos, IDs únicos e timestamps com fuso; depois filtre a janela com início inclusivo e fim exclusivo.
Produza Markdown com seções fixas em stdout e diagnósticos em stderr; erros de formato não devem produzir meio relatório.
Saída 0: sucesso, incluindo arrays vazios; 1: entrada ausente ou ilegível; 2: erro de codificação/JSON/estrutura/tempo.
Use ordenação estável; preserve CI failure, PRs em rascunho e a descrição das fontes.
Não altere entradas, referências ou validador; não execute git, acesse a rede ou envie mensagens.
```

A implementação de referência está em `scripts/generate-daily.py`. Em vez de pedir ao modelo para reinterpretar dados diariamente, ela coloca regras já confirmadas em código determinístico. Com entrada idêntica, os bytes da saída devem ser idênticos, facilitando comparações e a detecção de mudanças inesperadas.

A validação ocorre antes do filtro. Mesmo que a corrupção esteja num registro fora da janela, o programa retorna erro de formato; não o descarta primeiro para simular completude. Timestamps devem conter fuso e precisão de segundos, além de datas válidas. O programa aceita representações UTC equivalentes, mas não adivinha “ontem às nove” sem fuso.

Campos de texto devem ser não vazios e ter uma só linha; caracteres especiais de Markdown são escapados para evitar que títulos virem links ou tabelas acidentalmente. Os campos do nível superior e de cada linha devem corresponder estritamente ao dicionário. Se o esquema evoluir, revise versão e testes antes, em vez de descartar campos novos silenciosamente.

### 3. Compare o relatório completo, não apenas um total

A referência `solution/daily.md` tem cinco partes: fonte e janela, mudanças, CI, PRs abertos e pendências. A pendência exige apenas leitura humana dos logs de `ci-102`, explicitando que o snapshot não contém a causa; não afirma que o problema foi localizado ou corrigido.

Salve sua saída num diretório separado:

```sh
mkdir -p my-output
python3 my-output/generate-daily.py starter/snapshot.json > my-output/daily.md
```

Para reproduzir primeiro a implementação de referência, troque o programa do segundo comando por `scripts/generate-daily.py`. Não sobrescreva `solution/daily.md`: isso mistura “meu resultado” com “resposta de referência” e elimina a base de comparação.

Atenção: o `>` do terminal cria ou trunca o arquivo de saída antes da execução. Embora o gerador não produza texto parcial, um comando com falha ainda pode deixar um arquivo vazio. Esse redirecionamento serve ao diretório de exercício, não para sobrescrever diretamente um relatório já publicado. Num processo formal, verifique resultado temporário e código de saída antes de confirmar manualmente a substituição da versão publicada.

## Exemplos de erro e reformulação

### Contraexemplo 1 — dados vazios viram “todos os testes passaram hoje”

`starter/failures/empty.json` preserva o nome do repositório e uma janela válida, mas deixa os três arrays vazios. É um cenário de falha planejado para ensino, não uma conversa real com modelos. A entrada é válida: o gerador deve sair com `0`, relatar três contagens zero e escrever “sem registros de CI; não se infere aprovação dos testes”.

```sh
python3 scripts/generate-daily.py starter/failures/empty.json
```

Sair com `1` ou copiar commits e conclusões de testes de ontem para preencher o relatório são erros. O primeiro confunde “sem atividade” com “entrada inexistente”; o segundo fabrica registros de trabalho.

Prompt de reorientação:

```text
Arrays vazios só indicam ausência de registros no snapshot atual; não provam testes aprovados ou serviço normal.
Preserve a janela original, produza contagens zero e informe a ausência; não reutilize registros do período anterior.
Deixe a completude da entrada para confirmação humana, sem acrescentar progresso não comprovado.
```

Na recuperação, confira primeiro se a exportação realmente não tinha atividade. Se dados da fonte estiverem ausentes, a coleta deve fornecer o arquivo novamente; o gerador não deve inventá-los. Não troque simplesmente `empty.json` por um snapshot de outra data para preencher o relatório.

### Contraexemplo 2 — timestamp corrompido é adivinhado como manhã do dia atual

`starter/failures/bad-timestamp.json` troca um timestamp por `昨日九点�`. O código esperado é `2`, com saída padrão vazia e erro padrão `ERROR format: invalid snapshot`.

```sh
python3 scripts/generate-daily.py starter/failures/bad-timestamp.json
```

Excluir o registro corrompido e continuar ou adivinhar um horário pelo fuso atual do computador são erros. Isso pode mover um commit através do limite da janela, sem que o leitor saiba pelo relatório que os dados foram reparados silenciosamente.

Prompt de reorientação:

```text
Não adivinhe nem exclua timestamps inválidos; liste o campo com erro e pare a geração.
Confira codificação, horário original e fuso na fonte de dados, depois forneça um novo snapshot.
Preserve amostras de falha e materiais originais no exercício; não apresente amostras alteradas como entrada original.
```

Para retomar o exercício, selecione o `starter/snapshot.json` válido; para reproduzir a geração dos materiais, execute `python3 scripts/make-fixtures.py --output my-output/regenerated` num diretório temporário. Ele gera três arquivos sem chamar Git; não use a recriação das amostras de falha para esconder erros reais de coleta.

## Como verificar

Passe `prompts/03-accept.md` ao Codex e execute de fato a validação independente:

```sh
python3 validation/check.py
python3 validation/check.py --program my-output/generate-daily.py --report my-output/daily.md
```

O primeiro comando verifica implementação e resultados de referência; o segundo, sua implementação. Em caso de aprovação, produz `result: PASS (19 CLI cases; fixture regeneration; input hashes unchanged)` e sai com `0`. Se falhar, leia o diagnóstico e corrija somente sua implementação; não altere entradas ou referências para satisfazer a verificação.

O validador não importa funções de contagem do gerador: confere inclusões de forma independente a partir da lista de IDs dos fixtures fixos e compara Markdown completo, códigos de saída, erro padrão e hashes de entrada. Os 19 casos CLI cobrem dados normais, vazios, arquivos ausentes, texto corrompido, JSON inválido, codificação inválida, IDs repetidos, estado de CI inválido, tipo de rascunho incorreto, janela inválida, limite inferior UTC equivalente e escape de texto, entre outros.

Confira manualmente três pontos: o limite inferior `a100001` está incluído; o superior `a100004` está excluído; o PR 22 é um rascunho aberto, não integrado. Depois leia cada frase do relatório para encontrar avaliações de esforço, causas de falha ou responsáveis inventados. Passar nos testes fixos não significa compatibilidade com qualquer formato de exportação empresarial.

## Recuperação de falhas

| Sintoma | Confira primeiro | Recuperação |
|---|---|---|
| Saída `1` | Está na raiz do exercício? A entrada é legível? | Localize o original e corrija o caminho, sem deixar o modelo recriar dados “parecidos” |
| Saída `2` | JSON, codificação, tipos de campos e formato temporal | Preserve o arquivo com erro, localize o problema numa cópia e reexporte da fonte |
| Arrays vazios com saída `0` | Realmente não há registros? A coleta está completa? | Preserve zeros e a pendência de completude, sem concluir que está tudo verde |
| Uma unidade a mais na contagem | O limite superior foi tratado como inclusivo? | Corrija o filtro pelo dicionário e repita os casos de borda |
| PR marcado como novo hoje | O critério de snapshot foi ignorado? | Use “aberto no snapshot”, sem inventar campo de data |
| Relatório ausente ou divergente na validação | O comando falhou e deixou arquivo vazio? | Confira o código de saída antes de gerar novamente sua saída |

Ao reverter um relatório, preserve o último já conferido, sem substituí-lo por arquivo vazio ou incompleto. O gerador de referência não publica, envia ou exclui; a recuperação neste exercício trata principalmente das próprias saídas, não de sistemas de negócio.

<span id="实际运行记录"></span>

## Registros reais de execução

Em 2026-11-30, foram executados em Darwin / arm64, Python 3.12.11:

| Comando (diretório do exercício) | Resultado |
|---|---|
| `python3 scripts/make-fixtures.py` | `fixtures: 3 written`, saída `0` |
| `python3 scripts/generate-daily.py starter/snapshot.json` | Igual a `solution/daily.md`, 2 / 2 / 2, saída `0` |
| `python3 scripts/generate-daily.py starter/failures/empty.json` | Igual a `solution/empty.md`, contagens zero, saída `0` |
| `python3 validation/check.py` | 19 casos aprovados, hashes de entrada iguais, saída `0` |

Comandos completos e saídas padrão e de erro estão em `validation/record.md` e `validation/run-output.json` dos materiais. São autoverificações locais do script pelo autor, não uma avaliação da precisão das respostas do Codex; plataformas reais, envio de mensagens, agendadores e tempo dos leitores também não foram testados.

## Condições de conclusão e próximos passos

- O hash do snapshot original não mudou; a saída inclui janela, fonte e os três critérios de dados.
- Amostras normal, vazia e corrompida saem conforme o contrato, sem dados adivinhados.
- O relatório completo coincide com a validação independente e três fatos de borda foram conferidos manualmente.
- Execuções reais e partes não verificadas são registradas separadamente; gerar o relatório não significa projeto todo verde.

Com o processo estável, consulte o [exemplo de Skill de automação](/pt/skills/examples/automation-skill/) para consolidar contrato de entrada, ponto de execução, comandos de verificação e recuperação. Aqui, Skill é um conjunto reutilizável de instruções operacionais; não corrige dados ausentes por conta própria.

Antes de agendar, continue em [tarefas agendadas](/pt/skills/automations/scheduled-tasks/) e confirme novamente ambiente real, fontes, fuso, tratamento de falhas e revisão humana. Este caso não configura tarefas agendadas; prove primeiro a confiabilidade manual e depois decida como coletar, salvar e publicar, evitando repetir automaticamente o mesmo erro todos os dias.

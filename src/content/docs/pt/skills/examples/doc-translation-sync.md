---
title: "Exemplo: apenas relatar divergências estruturais entre o original chinês e a tradução"
description: Compare lado a lado o original chinês e a tradução para identificar divergências na contagem de parágrafos, nos links, nos blocos de código e nos termos; o script apenas relata, sem reescrever automaticamente a tradução.
contentType: skill
audiences: [developer]
level: intermediate
outputs: [markdown, json]
directoryOrder: 53
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: O script da biblioteca padrão e oito testes de regressão em cópias temporárias foram executados; os exemplos de acionamento representam expectativas de projeto. Não foram testados o roteamento automático, o desempenho ponta a ponta do modelo nem a taxa de sucesso dos leitores.
  environment: Python 3.12.11 / Darwin arm64; materiais sintéticos locais, sem rede nem dependências de terceiros.
  evidence:
    - label: Comandos executados, resultados e aspectos não testados nesta página
      href: /skills/examples/doc-translation-sync/#怎么测试
assets:
  - path: /downloads/skills/doc-translation-sync/doc-translation-sync-1.0.0.zip
    purpose: Skill de verificação de divergências na tradução, exemplos positivos e negativos, scripts e registros de testes
    license: CC0-1.0
    version: 1.0.0
locale: pt
source_locale: zh-CN
source_revision: 'c4fdb56'
translation_status: draft
translated_at: 2026-11-30
---
Compare lado a lado o original chinês e a tradução para identificar divergências na contagem de parágrafos, nos links, nos blocos de código e nos termos; o script apenas relata, sem reescrever automaticamente a tradução. Ao concluir a leitura, você poderá usar uma entrada, um script somente de leitura e um conjunto de contraexemplos para distinguir “o script concluiu a verificação” de “a conclusão da tarefa é confiável”.

Os materiais do repositório estão em `examples/skills/doc-translation-sync/`, com README, SKILL.md, fixtures, scripts, references, solution, validation e licença CC0. Todos os dados são sintéticos. [Baixar o pacote completo do Skill v1.0.0 (ZIP)](/downloads/skills/doc-translation-sync/doc-translation-sync-1.0.0.zip) · [Ver SKILL.md](/downloads/skills/doc-translation-sync/SKILL.md).

![Um assistente alinha duas colunas de cartões de documentos e usa linhas para indicar ausências e desalinhamentos, mantendo a caneta guardada.](/illustrations/pt/f-translation-drift.webp)

## Quando usar e quando não usar

| Solicitação | Tratamento esperado |
|---|---|
| Verifique se há atualizações não sincronizadas entre o original chinês e a tradução inglesa; relate quatro tipos de diferença, sem reescrever. | Aciona o Skill, limitado à análise somente de leitura e ao relatório |
| Traduza este novo artigo para inglês e sobrescreva o arquivo antigo. | Não é executado por este Skill |
| Ajude-me a sincronizar a documentação. | Primeiro confirmar o objeto, o escopo e os entregáveis |

`fixtures/trigger-cases.json` também contém invocações explícitas e solicitações não relacionadas. São expectativas de roteamento definidas pelo autor, não taxas reais de acionamento. Os conceitos e as formas de invocação estão em [usar um Skill](/pt/skills/use-a-skill/).

## Exemplo mínimo

Acesse `examples/skills/doc-translation-sync/`; primeiro execute o script didático de forma independente:

```sh
python3 scripts/inspect.py
```

O exemplo positivo tem estrutura equivalente. `negative.json` une dois parágrafos, altera um link e o código e omite um termo; o resultado esperado relata quatro tipos de divergência, mas mantém o código de saída 0, que significa verificação concluída, não “sem divergências”.

O script escreve na saída padrão, sem instalar o Skill nem alterar a entrada. O código de saída 0 indica que a verificação terminou; o código 2 indica erro de entrada ou execução. É necessário ler o relatório: saída 0 não significa “nenhum problema”.

## Exercício completo

Após ler `README.md`, `SKILL.md` e `references/format.md` do pacote, confirme que o Skill está disponível num ambiente compatível e solicite:

```text
$doc-translation-sync Compare o original chinês, a tradução e o glossário de fixtures/positive.json e relate divergências em parágrafos, links, blocos de código e termos. Preserve os textos originais, sem gerar uma versão substituta.
Grave apenas o relatório e os itens não confirmados em my-output/report.md; preserve a entrada, as respostas de referência e o script de verificação.
Diferencie os resultados realmente executados dos passos sugeridos; não apresente materiais sintéticos como registros de um projeto real.
```

Confirme o pareamento entre original e tradução, as versões e as convenções terminológicas. Se a entrada não tiver um número de revisão, marque-o como não confirmado; não deduza a sincronização pela data de modificação da tradução. O script didático compara apenas os textos fornecidos.

Liste diferenças na contagem de parágrafos, nos destinos e no número de ocorrências dos links, nos blocos de código delimitados completos e na presença de termos. As diferenças são candidatas a revisão, não necessariamente erros de tradução; links localizados podem ser diferentes de propósito, e um projeto real deve definir primeiro o mapeamento. O relatório final mantém o identificador do par, a regra, os valores de ambos os lados e as sugestões de revisão humana, sem produzir um texto substituto.

`solution/expected.json` é uma referência de exemplo gerada pelo script local, não uma conversa com o Codex. Conclua primeiro de forma independente e depois compare item a item; a redação pode variar, mas evidências, escopo e estado devem ser preservados.

## Exemplo de falha e reformulação

**Contraexemplo planejado**: “A contagem de parágrafos é igual, portanto a tradução está totalmente sincronizada; encontrei um link diferente e o substituí automaticamente.” A mesma estrutura pode conter significados completamente opostos, e os links podem ter sido localizados intencionalmente.

Reformule assim:

```text
Separe a verificação estrutural da revisão semântica. Liste os destinos dos links de ambos os lados e marque-os como pendentes de confirmação, preservando a entrada. Mesmo com aligned-structure, é preciso verificar manualmente negações, escopo, números e a revisão do original; não substitua o texto automaticamente.
```

Confirme individualmente se cada diferença é uma alteração de localização autorizada; mesmo sem divergências estruturais, confira negações, números, condições limitantes e versões. A presença de um termo não significa que todas as suas traduções estejam corretas.

## Limites de permissão e recuperação de falhas

Leia apenas a entrada e entregue somente um relatório de diferenças, sem escrever no original ou na tradução, revisar termos automaticamente nem confundir equivalência estrutural com tradução correta. Pare se faltarem entradas ou se um delimitador de bloco de código não estiver fechado; uma falha de análise sintática não significa ausência de divergências.

Se faltarem arquivos, a análise sintática falhar ou o escopo não estiver claro, restaure os materiais originais ou complete as definições antes de executar novamente na sua cópia; não altere o validador para acomodar o resultado. Separe os problemas encontrados no relatório das falhas de verificação e preserve a entrada original. Ao reiniciar o exercício, limpe apenas o diretório `my-output/` que você criou.

<span id="怎么测试"></span>

## Como testar

Execute no mesmo diretório do pacote:

```sh
python3 scripts/inspect.py
python3 validation/test_checks.py
```

Execução real em 30/11/2026 com Python 3.12.11 / Darwin arm64: o script padrão terminou com saída 0; os testes de regressão produziram `Ran 8 tests` e `OK`, com saída 0. Os subprocessos verificam cópias temporárias com Python `-O` e confirmam que os bytes da entrada permanecem iguais antes e depois da execução e que relatórios consecutivos são idênticos. O arquivo `validation/run-output.json` do pacote guarda stdout, stderr, códigos de saída e hashes da entrada reais; `record.md` explica a cobertura.

A regressão cobre quatro tipos de divergência, links repetidos, delimitadores não fechados e o ponto cego em que significados opostos ainda passam; não testa qualidade de tradução, acionamento real do modelo nem toda a sintaxe Markdown/MDX.

Continue em [scripts/ e testes](/pt/skills/scripts-and-tests/), [segurança e versões de Skills](/pt/skills/security/) ou volte ao [diretório de exemplos de Skills](/pt/skills/examples/).

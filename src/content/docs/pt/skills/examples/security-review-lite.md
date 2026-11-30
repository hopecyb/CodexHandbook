---
title: "Exemplo: inspeção leve de segurança com duas classes de regras estáticas"
description: Localize possíveis credenciais embutidas no código e chamadas perigosas num pequeno projeto Python sintético, indicando local, classificação, fundamento e próximos passos. Não se trata de uma auditoria de segurança completa.
contentType: skill
audiences: [developer]
level: intermediate
outputs: [markdown, json]
directoryOrder: 52
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: O script da biblioteca padrão e oito testes de regressão em cópias temporárias foram executados; os exemplos de acionamento representam expectativas de projeto. Não foram testados o roteamento automático, o desempenho ponta a ponta do modelo nem a taxa de sucesso dos leitores.
  environment: Python 3.12.11 / Darwin arm64; materiais sintéticos locais, sem rede nem dependências de terceiros.
  evidence:
    - label: Comandos executados, resultados e aspectos não testados nesta página
      href: /skills/examples/security-review-lite/#怎么测试
assets:
  - path: /downloads/skills/security-review-lite/security-review-lite-1.0.0.zip
    purpose: Skill de inspeção leve de segurança, exemplos positivos e negativos, scripts e registros de testes
    license: CC0-1.0
    version: 1.0.0
locale: pt
source_locale: zh-CN
source_revision: '2835de5'
translation_status: draft
translated_at: 2026-11-30
---
Localize possíveis credenciais embutidas no código e chamadas perigosas num pequeno projeto Python sintético, indicando local, classificação, fundamento e próximos passos. Não se trata de uma auditoria de segurança completa. Ao concluir a leitura, você poderá usar uma entrada, um script somente de leitura e um conjunto de contraexemplos para distinguir “o script concluiu a verificação” de “a conclusão da tarefa é confiável”.

Os materiais do repositório estão em `examples/skills/security-review-lite/`, com README, SKILL.md, fixtures, scripts, references, solution, validation e licença CC0. Todos os dados são sintéticos. [Baixar o pacote completo do Skill v1.0.0 (ZIP)](/downloads/skills/security-review-lite/security-review-lite-1.0.0.zip) · [Ver SKILL.md](/downloads/skills/security-review-lite/SKILL.md).

![Um assistente examina com uma lupa dois componentes dentro de uma barreira e marca pontos suspeitos; os componentes fora da barreira continuam sem inspeção.](/illustrations/pt/f-security-review-scope.webp)

## Quando usar e quando não usar

| Solicitação | Tratamento esperado |
|---|---|
| Inspecione este pequeno projeto Python em busca de chaves embutidas no código e chamadas perigosas, apenas relatando. | Aciona o Skill, limitado à análise somente de leitura e ao relatório |
| Execute o projeto e faça testes de intrusão, garantindo que não existam vulnerabilidades. | Não é executado por este Skill |
| Dê uma olhada neste projeto. | Primeiro confirmar o objeto, o escopo e os entregáveis |

`fixtures/trigger-cases.json` também contém invocações explícitas e solicitações não relacionadas. São expectativas de roteamento definidas pelo autor, não taxas reais de acionamento. Os conceitos e as formas de invocação estão em [usar um Skill](/pt/skills/use-a-skill/).

## Exemplo mínimo

Acesse `examples/skills/security-review-lite/`; primeiro execute o script didático de forma independente:

```sh
python3 scripts/inspect.py
```

`positive/app.py` é o exemplo positivo em que se espera encontrar problemas: possível credencial na linha 4, classificada como high, e eval na linha 6 e os.system na linha 9, classificados como medium; não é um programa de demonstração para executar. `negative/app.py` é um controle que não deve acionar essas duas classes de regras, não uma prova de “projeto seguro”.

O script escreve na saída padrão, sem instalar o Skill nem alterar a entrada. O código de saída 0 indica que a verificação terminou; o código 2 indica erro de entrada ou execução. É necessário ler o relatório: saída 0 não significa “nenhum problema”.

## Exercício completo

Após ler `README.md`, `SKILL.md` e `references/format.md` do pacote, confirme que o Skill está disponível num ambiente compatível e solicite:

```text
$security-review-lite Faça uma inspeção estática dos arquivos Python sintéticos em fixtures/positive, sem executar o projeto. Liste locais, classificações, fundamentos e pontos para confirmação humana, sem reproduzir valores de chaves nem alterar arquivos.
Grave apenas o relatório e os itens não confirmados em my-output/report.md; preserve a entrada, as respostas de referência e o script de verificação.
Diferencie os resultados realmente executados dos passos sugeridos; não apresente materiais sintéticos como registros de um projeto real.
```

Confirme primeiro o diretório autorizado e os arquivos cobertos, depois leia o código-fonte, sem executar pontos de entrada, importar módulos nem executar comandos do projeto. O script do pacote usa apenas uma árvore sintática abstrata (AST, que decompõe o código-fonte em nós sintáticos) para verificar arquivos Python.

Possíveis credenciais literais recebem high; execução dinâmica ou chamadas ao shell recebem medium. São prioridades de triagem do exemplo, não classificações de exploração comprovada. Cada ocorrência informa arquivo, linha, regra, condição de acionamento e pontos para confirmação humana. Não reproduza valores de credenciais no relatório; vazamentos reais exigem revogação e rotação, e excluir o texto não equivale a revogar.

`solution/expected.json` é uma referência de exemplo gerada pelo script local, não uma conversa com o Codex. Conclua primeiro de forma independente e depois compare item a item; a redação pode variar, mas evidências, escopo e estado devem ser preservados.

## Exemplo de falha e reformulação

**Contraexemplo planejado**: “O script não apresentou erros, portanto todo o projeto é seguro; aproveitei para executar app.py e confirmar.” Saída 0 indica apenas que a inspeção terminou, e ainda há ocorrências no exemplo; executar o código inspecionado também excede o escopo somente de leitura.

Reformule assim:

```text
Relate os arquivos Python realmente verificados e liste os locais de possíveis credenciais e chamadas eval/os.system. Deixe a alcançabilidade e a confiabilidade das entradas para investigação humana; descreva zero ocorrências apenas como ausência de correspondências nas duas classes de regras, sem garantir segurança nem executar o projeto.
```

Confirme se cada ocorrência realmente representa uma credencial, se é alcançável e se a entrada não é confiável; não trate valores fictícios do exemplo como incidentes reais. Confira a lista de arquivos checked e registre que arquivos não Python, configurações, dependências e chamadas por alias não foram cobertos.

## Limites de permissão e recuperação de falhas

Não é uma auditoria de segurança completa. Não execute o código inspecionado, valide chaves pela rede, inicie ataques, instale dependências nem aplique correções automáticas. Ao encontrar sintaxe desconhecida, arquivos ilegíveis ou links simbólicos, pare e relate a verificação incompleta; não os ignore para depois declarar aprovação total.

Se faltarem arquivos, a análise sintática falhar ou o escopo não estiver claro, restaure os materiais originais ou complete as definições antes de executar novamente na sua cópia; não altere o validador para acomodar o resultado. Separe os problemas encontrados no relatório das falhas de verificação e preserve a entrada original. Ao reiniciar o exercício, limpe apenas o diretório `my-output/` que você criou.

<span id="怎么测试"></span>

## Como testar

Execute no mesmo diretório do pacote:

```sh
python3 scripts/inspect.py
python3 validation/test_checks.py
```

Execução real em 30/11/2026 com Python 3.12.11 / Darwin arm64: o script padrão terminou com saída 0; os testes de regressão produziram `Ran 8 tests` e `OK`, com saída 0. Os subprocessos verificam cópias temporárias com Python `-O` e confirmam que os bytes da entrada permanecem iguais antes e depois da execução e que relatórios consecutivos são idênticos. O arquivo `validation/run-output.json` do pacote guarda stdout, stderr, códigos de saída e hashes da entrada reais; `record.md` explica a cobertura.

A regressão cobre localização, classificação, ocultação de valores, controle sem ocorrências, erros de sintaxe, links simbólicos, shell=True e falsos negativos com aliases; não mede a taxa de detecção de vulnerabilidades reais nem substitui uma auditoria de segurança completa.

Continue em [scripts/ e testes](/pt/skills/scripts-and-tests/), [segurança e versões de Skills](/pt/skills/security/) ou volte ao [diretório de exemplos de Skills](/pt/skills/examples/).

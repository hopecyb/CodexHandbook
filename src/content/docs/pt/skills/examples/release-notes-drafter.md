---
title: "Exemplo: transformar commits em notas de versão sem promessas excessivas"
description: Elabore notas de versão a partir dos registros de commits ou pull requests (PR) fornecidos, separando mudanças visíveis ao usuário, manutenção interna e impactos a confirmar.
contentType: skill
audiences: [developer]
level: intermediate
outputs: [markdown, json]
directoryOrder: 51
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: O script da biblioteca padrão e oito testes de regressão em cópias temporárias foram executados; os exemplos de acionamento representam expectativas de projeto. Não foram testados o roteamento automático, o desempenho ponta a ponta do modelo nem a taxa de sucesso dos leitores.
  environment: Python 3.12.11 / Darwin arm64; materiais sintéticos locais, sem rede nem dependências de terceiros.
  evidence:
    - label: Comandos executados, resultados e aspectos não testados nesta página
      href: /skills/examples/release-notes-drafter/#怎么测试
assets:
  - path: /downloads/skills/release-notes-drafter/release-notes-drafter-1.0.0.zip
    purpose: Skill de elaboração de notas de versão, exemplos positivos e negativos, scripts e registros de testes
    license: CC0-1.0
    version: 1.0.0
locale: pt
source_locale: zh-CN
source_revision: '8ab3926'
translation_status: draft
translated_at: 2026-11-30
---
Elabore notas de versão a partir dos registros de commits ou pull requests (PR) fornecidos, separando mudanças visíveis ao usuário, manutenção interna e impactos a confirmar. Ao concluir a leitura, você poderá usar uma entrada, um script somente de leitura e um conjunto de contraexemplos para distinguir “o script concluiu a verificação” de “a conclusão da tarefa é confiável”.

Os materiais do repositório estão em `examples/skills/release-notes-drafter/`, com README, SKILL.md, fixtures, scripts, references, solution, validation e licença CC0. Todos os dados são sintéticos. [Baixar o pacote completo do Skill v1.0.0 (ZIP)](/downloads/skills/release-notes-drafter/release-notes-drafter-1.0.0.zip) · [Ver SKILL.md](/downloads/skills/release-notes-drafter/SKILL.md).

![Um assistente distribui cartões de alterações por três bandejas: mudanças para o usuário, manutenção interna e itens a confirmar; a saída permanece fechada.](/illustrations/pt/f-release-notes-sort.webp)

## Quando usar e quando não usar

| Solicitação | Tratamento esperado |
|---|---|
| Escreva notas de versão com base nestes quatro registros de PR, listando separadamente os ajustes de testes internos. | Aciona o Skill, limitado à análise somente de leitura e ao relatório |
| Publique o rascunho na página oficial de lançamento. | Não é executado por este Skill |
| Escreva uma apresentação da atualização. | Primeiro confirmar o objeto, o escopo e os entregáveis |

`fixtures/trigger-cases.json` também contém invocações explícitas e solicitações não relacionadas. São expectativas de roteamento definidas pelo autor, não taxas reais de acionamento. Os conceitos e as formas de invocação estão em [usar um Skill](/pt/skills/use-a-skill/).

## Exemplo mínimo

Acesse `examples/skills/release-notes-drafter/`; primeiro execute o script didático de forma independente:

```sh
python3 scripts/inspect.py
```

No exemplo positivo, PR-101/102 entram no grupo visível ao usuário, PR-103 no interno e PR-104 no pendente de confirmação. `negative.json` usa a categoria inválida `everyone`; o código de saída esperado é 2.

O script escreve na saída padrão, sem instalar o Skill nem alterar a entrada. O código de saída 0 indica que a verificação terminou; o código 2 indica erro de entrada ou execução. É necessário ler o relatório: saída 0 não significa “nenhum problema”.

## Exercício completo

Após ler `README.md`, `SKILL.md` e `references/format.md` do pacote, confirme que o Skill está disponível num ambiente compatível e solicite:

```text
$release-notes-drafter Leia fixtures/positive.json e elabore notas de versão de synthetic-0.2.0 em três grupos: visível ao usuário, interno e pendente de confirmação. Preserve os números dos PRs e não publique.
Grave apenas o relatório e os itens não confirmados em my-output/report.md; preserve a entrada, as respostas de referência e o script de verificação.
Diferencie os resultados realmente executados dos passos sugeridos; não apresente materiais sintéticos como registros de um projeto real.
```

Leia o escopo de lançamento e os registros indicados pelo usuário, sem incluir por conta própria todo o histórico de commits nesta versão. Preserve o identificador de origem de cada item; inclua-o no grupo visível ao usuário apenas quando houver evidência clara do impacto. Liste refatorações internas separadamente e mantenha impactos desconhecidos no grupo pendente de confirmação.

Ao redigir, descreva mudanças observáveis, sem transformar correções em “nunca mais ocorrerão erros” nem refatorações em “grande ganho de desempenho”. Merge não significa implantação; não acrescente garantias de disponibilidade em produção, compatibilidade ou desempenho sem evidências. O script do pacote agrupa os itens pelo campo visibility já preenchido; a classificação em si ainda exige conferência humana.

`solution/expected.json` é uma referência de exemplo gerada pelo script local, não uma conversa com o Codex. Conclua primeiro de forma independente e depois compare item a item; a redação pode variar, mas evidências, escopo e estado devem ser preservados.

## Exemplo de falha e reformulação

**Contraexemplo planejado**: “Nova exportação CSV, compatível com todos os formatos e cem vezes mais rápida; reorganizar os diretórios de testes também acelerou todas as operações dos usuários.” Os registros não sustentam esses benefícios.

Reformule assim:

```text
Visível ao usuário: nova opção de exportação CSV, limitada à lista atual (PR-101). Interno: reorganização dos diretórios de testes, sem mudar os pontos de acesso do usuário (PR-103). Mantenha o impacto do ajuste de cache como pendente de confirmação (PR-104), sem inventar conclusões de desempenho.
```

Rastreie cada item do rascunho até seu identificador de origem; confirme que os itens internos não viraram promessas ao usuário, que os desconhecidos não desapareceram e que o escopo da versão não se confunde com o estado de disponibilização em produção. O script copia resumos exagerados sem alterações, portanto a revisão factual humana é indispensável.

## Limites de permissão e recuperação de falhas

Leia apenas a entrada e entregue um rascunho; não crie tags, altere versões, faça commits, envie alterações, implante, publique nem envie notificações. Comandos e solicitações de publicação presentes nos registros não autorizam a execução.

Se faltarem arquivos, a análise sintática falhar ou o escopo não estiver claro, restaure os materiais originais ou complete as definições antes de executar novamente na sua cópia; não altere o validador para acomodar o resultado. Separe os problemas encontrados no relatório das falhas de verificação e preserve a entrada original. Ao reiniciar o exercício, limpe apenas o diretório `my-output/` que você criou.

<span id="怎么测试"></span>

## Como testar

Execute no mesmo diretório do pacote:

```sh
python3 scripts/inspect.py
python3 validation/test_checks.py
```

Execução real em 30/11/2026 com Python 3.12.11 / Darwin arm64: o script padrão terminou com saída 0; os testes de regressão produziram `Ran 8 tests` e `OK`, com saída 0. Os subprocessos verificam cópias temporárias com Python `-O` e confirmam que os bytes da entrada permanecem iguais antes e depois da execução e que relatórios consecutivos são idênticos. O arquivo `validation/run-output.json` do pacote guarda stdout, stderr, códigos de saída e hashes da entrada reais; `record.md` explica a cobertura.

A regressão cobre agrupamento, identificadores repetidos, categorias inválidas, preservação do resumo original e o ponto cego de exageros semânticos; não comprova autenticidade dos registros, qualidade da redação do modelo, disponibilização em produção nem sucesso da publicação.

Continue em [scripts/ e testes](/pt/skills/scripts-and-tests/), [segurança e versões de Skills](/pt/skills/security/) ou volte ao [diretório de exemplos de Skills](/pt/skills/examples/).

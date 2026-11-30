---
title: "Exemplo: mapear impactos e pontos de reversão antes de atualizar dependências"
description: Transforme “atualizar para esta versão” numa lista revisável de impactos, etapas de verificação e pontos de reversão, sem confundir um plano com uma atualização concluída.
contentType: skill
audiences: [developer]
level: intermediate
outputs: [markdown, json]
directoryOrder: 50
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: O script da biblioteca padrão e oito testes de regressão em cópias temporárias foram executados; os exemplos de acionamento representam expectativas de projeto. Não foram testados o roteamento automático, o desempenho ponta a ponta do modelo nem a taxa de sucesso dos leitores.
  environment: Python 3.12.11 / Darwin arm64; materiais sintéticos locais, sem rede nem dependências de terceiros.
  evidence:
    - label: Comandos executados, resultados e aspectos não testados nesta página
      href: /skills/examples/dependency-upgrade-planner/#怎么测试
assets:
  - path: /downloads/skills/dependency-upgrade-planner/dependency-upgrade-planner-1.0.0.zip
    purpose: Skill de planejamento de atualização somente de leitura, exemplos positivos e negativos, scripts e registros de testes
    license: CC0-1.0
    version: 1.0.0
locale: pt
source_locale: zh-CN
source_revision: '44c359e'
translation_status: draft
translated_at: 2026-11-30
---
Transforme “atualizar para esta versão” numa lista revisável de impactos, etapas de verificação e pontos de reversão, sem confundir um plano com uma atualização concluída. Ao concluir a leitura, você poderá usar uma entrada, um script somente de leitura e um conjunto de contraexemplos para distinguir “o script concluiu a verificação” de “a conclusão da tarefa é confiável”.

Os materiais do repositório estão em `examples/skills/dependency-upgrade-planner/`, com README, SKILL.md, fixtures, scripts, references, solution, validation e licença CC0. Todos os dados são sintéticos. [Baixar o pacote completo do Skill v1.0.0 (ZIP)](/downloads/skills/dependency-upgrade-planner/dependency-upgrade-planner-1.0.0.zip) · [Ver SKILL.md](/downloads/skills/dependency-upgrade-planner/SKILL.md).

![Um assistente segue as conexões entre blocos de dependências para verificar os pontos afetados e preserva uma cópia na posição original antes de movê-los.](/illustrations/pt/f-dependency-upgrade-plan.webp)

## Quando usar e quando não usar

| Solicitação | Tratamento esperado |
|---|---|
| Antes de atualizar sample-kit, liste os locais de referência, os passos de verificação e os pontos de reversão, sem instalar. | Aciona o Skill, limitado à análise somente de leitura e ao relatório |
| Adicione um botão de filtro à página de listagem. | Não é executado por este Skill |
| Ajude-me a tratar as dependências. | Primeiro confirmar o objeto, o escopo e os entregáveis |

`fixtures/trigger-cases.json` também contém invocações explícitas e solicitações não relacionadas. São expectativas de roteamento definidas pelo autor, não taxas reais de acionamento. Os conceitos e as formas de invocação estão em [usar um Skill](/pt/skills/use-a-skill/).

## Exemplo mínimo

Acesse `examples/skills/dependency-upgrade-planner/`; primeiro execute o script didático de forma independente:

```sh
python3 scripts/inspect.py
```

O exemplo positivo encontra referências em `src/app.js` e `tests/app.test.js` e recebe a classificação `major-change`. `negative.json` solicita uma dependência ausente do manifesto; a saída esperada é 2, em vez de inventar silenciosamente a dependência.

O script escreve na saída padrão, sem instalar o Skill nem alterar a entrada. O código de saída 0 indica que a verificação terminou; o código 2 indica erro de entrada ou execução. É necessário ler o relatório: saída 0 não significa “nenhum problema”.

## Exercício completo

Após ler `README.md`, `SKILL.md` e `references/format.md` do pacote, confirme que o Skill está disponível num ambiente compatível e solicite:

```text
$dependency-upgrade-planner Leia fixtures/positive.json e escreva um plano de atualização de sample-kit de ^1.2.0 para 2.0.0. Analise apenas o snapshot fornecido, sem acessar a rede nem instalar.
Grave apenas o relatório e os itens não confirmados em my-output/report.md; preserve a entrada, as respostas de referência e o script de verificação.
Diferencie os resultados realmente executados dos passos sugeridos; não apresente materiais sintéticos como registros de um projeto real.
```

Leia o manifesto de dependências, a versão de destino, o arquivo de lock e as referências relacionadas; quando o usuário fornecer apenas um snapshot, explicite o escopo, sem tratá-lo como um repositório completo. Liste referências diretas, testes, configurações e materiais ausentes. Uma mudança de versão principal é apenas um sinal para verificação, não uma base suficiente para afirmar compatibilidade.

Para cada dependência, entregue as versões atual e de destino, os locais afetados, os itens de migração a conferir, os comandos de verificação sugeridos, os critérios de aprovação e os pontos de reversão. Se a documentação de migração não for fornecida, marque-a como pendente de conferência; não invente o comportamento da nova versão. As ocorrências textuais encontradas pelo script não constituem um grafo de importações: mantenha explícita a possibilidade de omitir importações dinâmicas e dependências transitivas.

`solution/expected.json` é uma referência de exemplo gerada pelo script local, não uma conversa com o Codex. Conclua primeiro de forma independente e depois compare item a item; a redação pode variar, mas evidências, escopo e estado devem ser preservados.

## Exemplo de falha e reformulação

**Contraexemplo planejado**: “A versão principal é a mesma, então basta atualizar; se falhar, revertemos o manifesto.” Isso transforma um sinal de versão em garantia de compatibilidade e ainda ignora o arquivo de lock.

Reformule assim:

```text
Mantenha o sinal da versão principal, mas registre a compatibilidade como não confirmada; liste os materiais de migração a consultar e os testes existentes. Preserve primeiro o manifesto e o arquivo de lock da mesma linha de base e explique no plano que ambos devem ser restaurados juntos em caso de falha, sem executar agora.
```

Confira item a item os locais de referência, se os materiais de migração foram realmente lidos, se os critérios de aprovação dos testes são observáveis e se a reversão cobre o manifesto e o arquivo de lock. Registre a origem dos rótulos de versão; não apresente comandos ainda não executados como “aprovados”.

## Limites de permissão e recuperação de falhas

Não execute instalações, scripts de ciclo de vida do gerenciador de pacotes, builds, commits nem restaurações de arquivos. Os comandos do plano são sugestões; executá-los exige outra tarefa explícita. A reversão deve preservar o manifesto e o arquivo de lock da mesma linha de base, e não apenas reverter package.json.

Se faltarem arquivos, a análise sintática falhar ou o escopo não estiver claro, restaure os materiais originais ou complete as definições antes de executar novamente na sua cópia; não altere o validador para acomodar o resultado. Separe os problemas encontrados no relatório das falhas de verificação e preserve a entrada original. Ao reiniciar o exercício, limpe apenas o diretório `my-output/` que você criou.

<span id="怎么测试"></span>

## Como testar

Execute no mesmo diretório do pacote:

```sh
python3 scripts/inspect.py
python3 validation/test_checks.py
```

Execução real em 30/11/2026 com Python 3.12.11 / Darwin arm64: o script padrão terminou com saída 0; os testes de regressão produziram `Ran 8 tests` e `OK`, com saída 0. Os subprocessos verificam cópias temporárias com Python `-O` e confirmam que os bytes da entrada permanecem iguais antes e depois da execução e que relatórios consecutivos são idênticos. O arquivo `validation/run-output.json` do pacote guarda stdout, stderr, códigos de saída e hashes da entrada reais; `record.md` explica a cobertura.

A regressão cobre mudanças de versão principal, versões com o mesmo número principal, formatos de versão desconhecidos, dependências desconhecidas, entradas ausentes e operação somente de leitura; não comprova que a versão de destino existe, que a atualização é compatível nem que o acionamento automático funciona.

Continue em [scripts/ e testes](/pt/skills/scripts-and-tests/), [segurança e versões de Skills](/pt/skills/security/) ou volte ao [diretório de exemplos de Skills](/pt/skills/examples/).

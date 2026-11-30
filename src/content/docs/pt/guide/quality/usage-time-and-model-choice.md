---
title: Uso, tempo e escolha de modelo
description: Registre separadamente a cota da assinatura, os custos de API, a espera e o retrabalho; escolha modelos com tarefas comparáveis, sem tratar consumo como qualidade.
contentType: guide
audiences: [beginner, creator, developer, team]
level: intermediate
outputs: [csv]
editorialStatus: review
verification:
  kind: source-checked
  checkedAt: "2026-09-18"
  summary: Foram conferidas as informações oficiais de uso, preços de API e cobrança de raciocínio; os modelos de registro e as estimativas são exemplos didáticos, sem medições reais de velocidade, custo ou percentagem de economia dos modelos.
  evidence:
    - label: Uso e preços oficiais do Codex
      href: https://learn.chatgpt.com/docs/pricing
    - label: Preços oficiais de API
      href: https://developers.openai.com/api/docs/pricing
    - label: Documentação de modelos de raciocínio
      href: https://developers.openai.com/api/docs/guides/reasoning
assets:
  - path: /downloads/usage-log/usage-log-1.0.0.zip
    purpose: Dois modelos de registro, para custos e duração das execuções e para instantâneos da cota, com explicação das fontes
    license: CC0-1.0
    version: 1.0.0
locale: pt
source_locale: zh-CN
source_revision: 'b859055'
translation_status: draft
translated_at: 2026-11-30
---

Primeiro, esclareça o que está registrando: a cota restante da conta, o custo de uma chamada de API, o tempo de espera ou o trabalho humano de correção. Essas grandezas têm unidades diferentes e não se substituem.

[Baixar modelos de registro](/downloads/usage-log/usage-log-1.0.0.zip) · [Instruções de preenchimento](/downloads/usage-log/README.md)

## Mantenha quatro registros separados

| Indicador | Base do registro | Interpretação equivocada comum |
|---|---|---|
| Cota da assinatura | Janela, percentagem restante e horário de reposição exibidos na interface atual | Converter diretamente a percentagem restante em dólares ou num número fixo de tarefas |
| Custos de API | Uso real da chamada, modelo e preço aplicável; conferir a fatura | Substituir a tarifa de API pelo preço da assinatura ou tratar uma estimativa como cobrança efetiva |
| Tempo de espera | Início, fim, fila e novas tentativas da mesma tarefa | Registrar apenas a última tentativa bem-sucedida, omitindo o tempo das falhas |
| Trabalho humano | Cronometrar revisão e retrabalho separadamente | Contar toda a espera pelo modelo como trabalho humano poupado |

A documentação oficial de preços informa que o consumo de uma tarefa depende do modelo, contexto, raciocínio, ferramentas e cache; estimativas de número de mensagens não são limites fixos. A cota atual é a exibida no painel de uso; em sessões CLI, consulte `/status`. O uso com API key é cobrado pelas tarifas de API. [Explicação oficial](https://learn.chatgpt.com/docs/pricing)

Os instantâneos da cota podem incluir outras tarefas e reposições da janela. Não conclua que uma tarefa consome sempre 5% porque a cota caiu 5% entre duas observações, nem prometa aos leitores um número de execuções restantes com base nisso.

## Antes de estimar custos de API, confirme a base de cobrança

Consulte o preço correspondente ao modelo, às categorias de entrada/cache/saída e às condições de serviço; depois calcule com o uso real. Some separadamente outros itens cobrados, quando houver. Esta página não mantém uma tabela paralela de preços fixos por modelo. [Preços de API](https://developers.openai.com/api/docs/pricing)

Tokens de raciocínio são cobrados como tokens de saída. Confira se o campo contabilizado já inclui o raciocínio, para não somá-lo duas vezes. Verifique também quais níveis opcionais de raciocínio o modelo correspondente suporta. [Documentação de modelos de raciocínio](https://developers.openai.com/api/docs/guides/reasoning)

Exercício didático: suponha 10.000 tokens de entrada e 2.000 de saída, sem cache nem outros custos, e tarifas **fictícias** de 2 dólares por milhão de tokens de entrada e 10 dólares por milhão de saída. A estimativa seria 0,04 dólares. Isso apenas demonstra a conversão de unidades; não corresponde ao preço de nenhum modelo nem a uma fatura real.

## Compare configurações com o mesmo conjunto de tarefas

Escolha primeiro tarefas com critérios de aceitação claros e estabeleça uma referência com as configurações disponíveis. Mantenha iguais as entradas, as permissões de ferramentas, as instruções do projeto e o método de avaliação. A cada comparação, altere apenas um fator principal: o modelo ou a configuração de raciocínio.

Compare correção, limites, evidências e retrabalho item a item, não apenas a rapidez da resposta. Se uma configuração mais leve não cumprir os critérios de modo consistente, identifique se a falha vem de informações ausentes, escopo pouco claro ou raciocínio insuficiente antes de decidir aumentá-la. Uma configuração mais elevada não substitui a conferência de fontes e os testes.

Esta é uma recomendação de avaliação do manual, não uma conclusão experimental de superioridade de determinado modelo. Use diretamente os [materiais de comparação de três conjuntos de prompts](/pt/prompts/comparison-lab/) e as [amostras de avaliação de workflows](/pt/guide/quality/workflow-evaluation/) para registrar as suas observações.

## Registre as condições da amostragem

A [tabela de execuções](/downloads/usage-log/runs.csv) registra hash da entrada, rótulo real do modelo, cliente, configuração de raciocínio, modalidade de cobrança, tempos, novas tentativas, resultados e evidências de custo. A [tabela de instantâneos da cota](/downloads/usage-log/allowance-snapshots.csv) registra separadamente a janela e o horário de reposição.

Mantenha falhas e interrupções no registro; separe revisão humana e retrabalho. Deixe campos desconhecidos em branco com uma explicação, em vez de preencher 0 como se não houvesse consumo. Use um alias para a conta; materiais públicos não devem incluir chaves, contas ou logs privados.

As tabelas disponíveis para download ainda não contêm nenhuma linha de medição real. Sem uma referência humana comparável, não calcule percentagens de economia; sem amostras repetidas, não alegue vantagem consistente de velocidade. Mesmo com menor espera pelo modelo, mais retrabalho pode tornar a adoção pouco vantajosa.

## Como agir ao se aproximar dos limites

Primeiro, salve os resultados atuais, as pendências e o ponto de retomada. Verifique se a tarefa entrou num ciclo de novas tentativas ou está lendo material irrelevante. Reduza o escopo não essencial conforme o objetivo, mantendo os critérios de qualidade e segurança; não elimine verificações importantes para terminar antes de esgotar a cota.

Se precisar continuar, confira a sua cota atual e a modalidade de cobrança antes de escolher. Esta página não muda automaticamente para cobrança de API, compra cota nem ajusta configurações da conta. Nas decisões de equipe, use o [roteiro de piloto de duas semanas](/pt/guide/learning-paths/team/) para registrar os motivos da adoção e as condições de reversão.

Veja os modelos atuais, as diferenças entre pontos de acesso e as recomendações por tarefa em [Escolha de modelo: encontre um ponto de partida pela tarefa](/pt/guide/reference/model-selection/).

Para execução em equipe, continue em [Limites de custo e uso](/pt/guide/team-enterprise/cost-and-usage-guardrails/) e ligue os registros aos orçamentos das tarefas, às condições de parada e às decisões do relatório semanal; encaminhe questões sobre regras para revisão em [Manutenção de instruções compartilhadas](/pt/guide/team-enterprise/shared-instructions-maintenance/).

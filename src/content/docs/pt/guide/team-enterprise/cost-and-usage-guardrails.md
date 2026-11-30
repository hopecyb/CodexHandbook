---
title: Limites de custo e uso
description: Distinga o uso da assinatura da fatura da API e use orçamentos por tarefa, condições de parada e relatórios semanais para evitar repetições sem limites.
contentType: guide
audiences: [team]
level: intermediate
outputs: [markdown, csv]
sidebar:
  order: 50
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: Foram consultadas as fontes oficiais de cobrança e executados os testes de decisão de orçamento, agregação e casos de erro dos registros sintéticos; não houve acesso a contas ou faturas reais nem execução de modelos. As condições de parada são um desenho da equipe, não limites rígidos da plataforma.
  environment: Darwin / arm64, Python 3.12.11, biblioteca padrão.
  evidence:
    - label: Execução real dos materiais sintéticos e limites da verificação
      href: /guide/team-enterprise/shared-instructions-maintenance/#验证固定材料不把静态检查当成行为保证
    - label: Explicação oficial de uso do Codex
      href: https://learn.chatgpt.com/docs/pricing
    - label: Cobrança separada de ChatGPT e API
      href: https://help.openai.com/en/articles/9039756-managing-billing-for-chatgpt-and-the-api-platform
    - label: Preços oficiais da API
      href: https://developers.openai.com/api/docs/pricing
locale: pt
source_locale: zh-CN
source_revision: '98caa29'
translation_status: draft
translated_at: 2026-11-30
---

Limitar perdas em equipe não é pedir “um pouco mais barato”, mas definir antes da tarefa: quanto tempo esperar pela aceitação antes de parar, quanto retrabalho permitir e quem pode aprovar outra execução. Ao terminar esta página, poderá definir um orçamento por tarefa e usar um relatório semanal que inclua falhas para decidir entre continuar, reduzir ou suspender.

Para registros individuais e comparação de modelos, veja [Uso, tempo e escolha do modelo](/pt/guide/quality/usage-time-and-model-choice/); reutilize o [modelo de registro de uso](/downloads/usage-log/README.md). Para o cronograma do piloto, veja o [percurso de duas semanas para equipes](/pt/guide/learning-paths/team/). Esta página acrescenta apenas a camada de decisão da equipe, sem duplicar classificações de modelos nem tabelas de preços.

![Bandejas de tarefas avançam por um trilho; ao lado de uma ampulheta, uma comporta fecha quando o orçamento atinge o limite, e os materiais incompletos ficam numa caixa de conservação](/illustrations/pt/c-task-budget-stop.webp)

## Primeiro, confirme onde se registram os custos e o uso

Os fatos sobre o produto abaixo foram verificados em **2026-11-30**; preços, limites, permissões de conta e pontos de acesso disponíveis podem mudar. Consulte sempre a página da conta.

| Modalidade | O que confirmar | O que não inferir |
|---|---|---|
| Uso do Codex incluído na assinatura | Janela de uso, saldo e horário de reinício da conta atual | Prometer um número fixo de tarefas a partir do número de mensagens ou converter a percentagem restante diretamente em valor de API |
| Créditos adicionais ou cobrança do workspace | Regras aplicáveis ao plano atual e registros já conferidos | Tratar todo o consumo do Codex como um único tipo de cota da assinatura |
| Modalidade com API key | Organização da API, modelo e recursos efetivamente usados, detalhes do uso e fatura | Substituir as tarifas da API pelo preço da assinatura ou tratar estimativas como cobranças efetivas |
| Modalidade desconhecida | Confirmação por uma pessoa autorizada a consultar a conta | Preencher lacunas com zero ou mudar de modalidade por conta própria para continuar |

A explicação oficial orienta a consultar o painel de uso para confirmar os limites e horários de reinício atuais; o uso com API key é cobrado pelas tarifas da API. Este texto não fixa cotas nem recomenda compras. [Explicação de uso do Codex](https://learn.chatgpt.com/docs/pricing)

ChatGPT e a plataforma de API usam sistemas de cobrança separados; os créditos da organização de API associada também não equivalem ao saldo de créditos no ChatGPT. As despesas de API dependem do modelo, do uso de Tokens e dos itens aplicáveis, como ferramentas ou armazenamento. Confira os preços atuais e a fatura, sem pressupor que a assinatura cobre as despesas de API. [Explicação oficial de cobrança](https://help.openai.com/en/articles/9039756-managing-billing-for-chatgpt-and-the-api-platform), [Preços da API](https://developers.openai.com/api/docs/pricing)

Não peça a quem executa que compartilhe contas ou credenciais. Use aliases de conta e referências a evidências anonimizadas no relatório semanal; uma pessoa autorizada confere os registros originais. Se a informação exibida estiver incompleta, escreva “consulte a página da conta”.

## Orçamento mínimo: verificar antes de repetir

Inclua o orçamento no resumo da tarefa. O orçamento é um acordo da equipe; colocá-lo no Prompt não o transforma num limite rígido automático da plataforma. Em execuções longas, quem executa também precisa verificar o progresso, e o responsável precisa confirmar o estado real de parada.

```text
Objetivo: entregar resultados verificáveis, sem reduzir os critérios de aceitação por falta de orçamento.
Escopo permitido: <entradas, arquivos que podem mudar, ações permitidas>.
Orçamento: espera acumulada pelo modelo <segundos>; retrabalho humano acumulado <minutos>; no máximo <número> repetições além da execução inicial.
Após cada rodada, salve resultados, motivo da falha, tempo efetivo e orçamento restante.
Ao atingir qualquer limite ou se a modalidade de cobrança for desconhecida, pare de iniciar execuções e entregue os resultados atuais e o ponto de retomada.
Encerre quando a aceitação passar; para continuar, o responsável deve confirmar motivo, novos limites e orçamento. Não compre nem mude a cobrança por conta própria.
```

Registre separadamente a espera, a revisão humana e o retrabalho. Se também houver um prazo de entrega, defina um limite de tempo decorrido entre início e entrega. A espera pode coincidir com o trabalho humano; não some os dois simplesmente como total de horas trabalhadas. Da mesma forma, não some os tempos de tarefas paralelas como se fossem tempo decorrido.

## Exemplo completo: três tarefas sem repetições infinitas porque “está quase pronto”

Os materiais são compartilhados com a [manutenção de regras compartilhadas](/pt/guide/team-enterprise/shared-instructions-maintenance/) em `examples/complete-workflows/team/shared-instructions/`. Leia `brief.md`, `starter/budgets.json` e `starter/runs.csv`; use `prompts/03-budget-review.md` para gerar seu próprio relatório semanal. Todas as linhas de execução foram criadas manualmente e são sintéticas, não medições do tempo do Codex.

O orçamento sintético é de **900 segundos** de espera acumulada, **10 minutos** de retrabalho e no máximo **1 repetição** além da execução inicial. Esses números são parâmetros do exercício, não preços, cotas nem recomendações gerais do produto. Pare ao atingir o limite de tempo ou retrabalho; esgotado o número de repetições, não inicie outra rodada.

| Tarefa | Observação | Decisão |
|---|---|---|
| T01 | Duas rodadas falharam, com 900 segundos acumulados de espera e 1 repetição | Parar novas execuções; investigar a falha antes de iniciar uma terceira rodada |
| T02 | Uma rodada aceita, com 240 segundos de espera e zero retrabalho | Encerrar após a aceitação, sem continuar a polir só porque ainda há orçamento |
| T03 | Uma rodada suspensa, com modalidade de cobrança unknown | Parar novas execuções; o responsável confirma primeiro a modalidade, sem registrar custo zero |

Os quatro registros somam 1.320 segundos de espera, 8 minutos de revisão humana e 9 minutos de retrabalho. Os materiais não contêm snapshots de conta, faturas de API nem referência de trabalho manual; portanto, não permitem conclusões sobre valores, saldo de uso, percentagem de economia nem eficiência dos modelos.

Execute no diretório dos materiais:

```sh
python3 validation/check.py
# PASS: rules=6 active=3; T01=stop T02=accepted T03=stop
python3 validation/check.py --self-test
# Também exibe SELF-TEST: PASS (15 cases)
```

O script confere a agregação dos registros fixos, as decisões de parada e os casos de valores desconhecidos ou inválidos. Não monitora tarefas em curso nem interrompe ativamente o Codex. `solution/weekly-report.md` é um texto de referência cujas explicações ainda exigem conferência humana. Ao mudar seu orçamento, ajuste também a validação e os resultados esperados; a aprovação de uma amostra fixa não demonstra que quaisquer regras empresariais estejam corretas.

## As condições de parada devem indicar quem assume

| Condição | O que quem executa salva | O que o responsável confirma antes de retomar |
|---|---|---|
| Limite de tempo ou retrabalho atingido, ou repetições esgotadas | Versão das entradas, artefatos atuais, saída de falha e totais acumulados | Se a falha decorre de falta de material, escopo ou método; se é preciso reduzir a tarefa ou fazê-la manualmente |
| Mesmo erro repetido sem novas evidências | Reprodução mínima e diferenças entre antes e depois | Resolver primeiro o bloqueio, sem reenviar o mesmo Prompt sem alterações |
| Modalidade de cobrança, cota ou evidências de custo incertas | Registros anonimizados e itens desconhecidos | Uma pessoa autorizada confirma os dados da conta e aprova novamente o orçamento |
| Anomalia de permissões, limites de dados ou ações externas | Tarefas ativas, filas e efeitos já produzidos | Seguir o [plano de recuperação de incidentes](/pt/guide/learning-paths/team/) existente, sem flexibilizar regras para poupar tempo |

Depois de parar de enviar novos pedidos, verifique se os processos, tarefas Cloud e filas existentes ainda estão em execução. Salvar os resultados não desfaz efeitos externos já produzidos; este exercício sintético não comprova a parada de processos reais nem a imposição de um teto de custos.

## Como ler os registros: falhas antes dos totais

Reutilize a estrutura de uma linha por execução de `usage-log/runs.csv`; agrupe a mesma tarefa por `task_id` e associe repetições com `retry_of`. Não transforme cada falha em uma nova tarefa independente bem-sucedida. O `starter/runs.csv` dos materiais é uma tabela reduzida para o exercício, não um substituto do modelo completo.

Na revisão semanal, filtre primeiro falhas, interrupções, repetições e modalidades desconhecidas. Depois avalie a comparabilidade por versão das entradas, dificuldade, rótulo do modelo e versão das regras. Analise valores de API separadamente por moeda e condições de cobrança; não misture valores conferidos, estimados e desconhecidos num total único. Nos snapshots de assinatura, considere também o reinício da janela e as tarefas paralelas; a diferença entre dois snapshots não pode ser atribuída diretamente a uma única tarefa.

**Exemplo incorreto:** “Esta semana tivemos três sucessos, a cota caiu um pouco e o custo foi baixo; vamos repetir as falhas até dar certo.” Isso perde o denominador das falhas, as evidências de cobrança e os limites de parada.

**Reformulação:** “Esta semana houve três tarefas e quatro rodadas: uma aceita, duas com falha e uma suspensa. T01 parou no limite, e a modalidade de T03 aguarda conferência; sem evidências de custo, não reportamos valores. Na próxima semana, vamos apenas completar as reproduções das falhas, sem ampliar permissões nem o escopo das amostras.”

## Modelo de relatório semanal e decisão de retomada

```markdown
# Relatório semanal de uso · <datas inicial e final e fuso horário>
- Responsável, escopo das tarefas e versões das entradas/regras:
- Tarefas / execuções / repetições / aceitas / falhas / interrupções:
- Critérios de aceitação e amostras não comparáveis:
- Segundos de espera / minutos de revisão humana / minutos de retrabalho:
- Janela de assinatura, reinício, tarefas paralelas e evidências de snapshots:
- Valores de API conferidos e moeda / hipóteses das estimativas / itens desconhecidos:
- Condições de parada atingidas, artefatos atuais, confirmação de parada das tarefas ativas:
- Classificação das causas, pendências e ponto de retomada:
- Continuar/reduzir/suspender na próxima semana, ajuste único, responsável e data da revisão:
- Itens não testados e lacunas da referência manual:
```

Retomar não é aumentar o orçamento: o responsável deve primeiro ler as evidências de falha e escolher entre completar os materiais, corrigir as regras, dividir a tarefa ou concluí-la manualmente. Só então deve definir novo orçamento, revisor e ponto de parada. Se o problema estiver nas instruções compartilhadas, reveja a alteração pelo [processo de manutenção de instruções compartilhadas](/pt/guide/team-enterprise/shared-instructions-maintenance/), em vez de acrescentar uma exceção temporária a cada tarefa.

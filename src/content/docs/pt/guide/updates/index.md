---
title: Atualizações e correções do manual
description: Veja mudanças no manual, exercícios afetados, limites de verificação e como relatar um problema ligado a uma página específica.
contentType: reference
editorialStatus: review
verification:
  kind: editorial
  checkedAt: "2026-11-30"
  summary: Organizado a partir do conteúdo atual do repositório e dos registros de execução. É um histórico de mudanças do manual, não um anúncio de produto da OpenAI nem prova de publicação do site.
locale: pt
source_locale: zh-CN
source_revision: 'dc211fe'
translation_status: draft
translated_at: '2026-12-22'
---

Esta página registra o que mudou no manual, quais operações foram afetadas e até onde chegou a verificação. As datas indicam a preparação do conteúdo; para saber o estado real da publicação, confira a versão do site que está acessando. Mudanças em recursos do produto devem ser verificadas nas fontes oficiais citadas nos tutoriais correspondentes.

<span id="twelve-topics"></span>

## 2026-11-30: como ler as 12 novidades

Não precisa ler tudo. Se está começando, veja as três primeiras; se já tem arquivos para tratar, escolha pela tarefa. Os seis novos pacotes de exercícios ficam nas próprias páginas, sem login nem envio do seu material.

| Tipo | Seu problema | O que você leva |
|---|---|---|
| Diagrama | [Ao fechar o chat, o que fica?](/pt/guide/foundations/threads-tasks-and-projects/#state-after-close) | Uma figura que separa histórico, diretório de trabalho, commits Git e resultados na nuvem |
| Guia de decisão | [Passar ao Codex, escrever um script ou fazer você mesmo?](/pt/guide/start-here/what-is-codex/#choose-human-script-or-codex) | Separar a etapa a delegar por consequência, verificabilidade e repetição |
| Referência de versões | [Eu fazia assim: preciso mudar?](/pt/guide/updates/#migration-quick-reference) | Formulação antiga, clientes afetados e como confirmar sem rodar tarefa real |
| Desenvolvimento | [Corrigir um bug de carrinho no Windows](/pt/cases/use-cases/software-development/fix-a-bug-with-verification/#powershell-cart) | Conferir vermelho e verde numa cópia de trabalho no PowerShell |
| Documentação | [Tradução vencida, link quebrado ou sentido mudado?](/pt/cases/use-cases/content-creation/refactor-docs-with-review/#translation-drift) | Um registro que separa checagens automáticas e julgamento humano |
| Leitura | [Dois PDFs: quais cláusulas mudaram de fato?](/pt/guide/files-and-artifacts/pdf-and-documents/#pdf-change-review) | Mudanças reais, só troca de página e falta de evidência, separadas |
| Migração | [Do Claude Code ou Cursor para o Codex](/pt/guide/choose-your-client/#agent-import) | Migrar um item e conferir se vale no novo cliente |
| Arquivos | [Arrumar arquivos: e nomes repetidos?](/pt/guide/context/file-and-folder-context/#organize-files) | Um plano com prévia, sem sobrescrever, e passos de recuperação |
| Colaboração | [Transformar falas da reunião em ações](/pt/cases/workflows/artifact-first-work/#meeting-actions) | Separar compromissos, sugestões e pendências sem assumir por outros |
| Pesquisa | [Quem disse os 20 feedbacks?](/pt/cases/use-cases/research-and-learning/#feedback-evidence) | Deduplicar por usuário; manter causas diferentes e opiniões minoritárias |
| Web | [Validar uma página de evento sem mouse](/pt/cases/build-a-website/#keyboard-event) | Um caminho de teclado repetível e o registro do foco antes e depois |
| Julgamento de entrega | [Você entregaria este resultado assim?](/pt/guide/quality/definition-of-done/#delivery-verdict) | Decidir primeiro e depois conferir os campos-chave com as palavras originais |

<span id="migration-quick-reference"></span>

## Eu fazia assim: preciso mudar?

Veja primeiro se a mudança vem de uma **versão do produto** ou de uma **correção do manual**. A tabela foi conferida em 2026-11-30; não quer dizer que tudo saiu nesse dia. Na CLI, rode `codex --version` e compare com a ajuda do seu cliente. Para consultar um uso não é preciso enviar tarefa nem mudar permissões.

<figure class="workshop-illustration">
  <img src="/illustrations/en/migration-quick-reference.webp" srcset="/illustrations/en/migration-quick-reference-560.webp 560w, /illustrations/en/migration-quick-reference.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Dois desenhos mecânicos de versões diferentes lado a lado, com um calibre para conferir o novo." loading="lazy" decoding="async">
  <figcaption>Confira versões como quem revisa desenhos: separe a frase antiga, o uso novo e o seu ambiente.</figcaption>
</figure>

| Uso ou frase antiga | O que fazer agora | Entradas afetadas | Como confirmar |
|---|---|---|---|
| Scripts antigos usam `codex exec --full-auto` | A CLI 0.147.0 removeu o parâmetro. Se precisa gravar no workspace, use `--sandbox workspace-write` conforme as notas; confira à parte a política de aprovação e não passe a pulá-las. | Scripts CLI não interativos; o app de desktop não tem linha de comando para copiar. | Veja as opções de sandbox em `codex exec --help` no ambiente real do script, sem passar tarefa. Veja as [notas da 0.147.0](https://github.com/openai/codex/releases/tag/rust-v0.147.0). |
| Trocar de ferramenta exige mover toda a configuração à mão | Versões com importação deixam escolher só o necessário; teste antes uma regra sem informação sensível. | O Import do desktop e o `/import` da CLI não são a mesma interface. | Confira origens e tipos na prévia da importação; sem a entrada, mantenha a configuração original. Veja a [atualização de 11 de agosto](https://learn.chatgpt.com/docs/changelog) e os [passos de migração](/pt/guide/choose-your-client/#agent-import). |
| “Renomear o chat com `/title`”, “ver a fila com `codex queue`” | O primeiro define o título do terminal; o chat se renomeia com `/rename`. O segundo envia mensagem a uma sessão existente; não é consulta somente leitura. | Comandos interativos da CLI e subcomandos de terminal; não são botões da web. **Correção do manual.** | Digite `/` na caixa de entrada e leia as descrições; no terminal, só leia `--thread` e `--message` em `codex queue --help`, sem envios de teste. Veja a [lista oficial](https://learn.chatgpt.com/docs/developer-commands?surface=cli). |
| Esperar uma janela de aprovação como prova de gravação | O workspace e as permissões decidem se há aprovação extra. Veja o arquivo ou o diff real, não a janela. | CLI local / app de desktop; ambientes gerenciados seguem também a política da organização. **Também é correção do manual.** | Confira modo e diretório; depois da tarefa, veja o arquivo em modo somente leitura. Veja a [documentação oficial](https://learn.chatgpt.com/docs/agent-approvals-security) e a [primeira tarefa](/pt/guide/getting-started/run-your-first-task/). |

## 2026-11-30 · Aprovações, pastas de exercícios e tabela de comparação

- Na [primeira tarefa](/pt/guide/getting-started/run-your-first-task/), confira a pasta e o arquivo antes de enviar o pedido e examine as diferenças depois. Nem toda gravação abre um pedido de aprovação. Veja os [modos de aprovação e sandbox](/pt/guide/cli/approvals-and-sandbox/).
- O [caso do carrinho](/pt/cases/use-cases/software-development/fix-a-bug-with-verification/) e a [trilha de desenvolvimento](/pt/guide/learning-paths/developer/) partem da raiz do exercício: copie `starter/` para `work/` e teste `work/cart.test.js` antes e depois da correção. Se já fez a versão anterior, preserve suas alterações e comece com uma cópia limpa, sem sobrescrever a existente.
- O [diretório de casos](/pt/cases/) informa como obter os materiais; a [trilha inicial](/pt/guide/learning-paths/beginner/) lista apenas o conteúdo do download. A [comparação de prompts](/pt/prompts/comparison-lab/) distingue as 12 execuções registradas de conclusões gerais sobre desempenho.
- A [comparação de recursos](/pt/cases/use-cases/research-and-learning/competitive-feature-matrix/) inclui fontes para consulta offline, uma tabela em branco e uma resposta de referência. Das seis células, uma tem evidências contraditórias e outra não tem informação suficiente. Explique o que falta para esclarecer cada caso.
- A [referência da CLI](/pt/guide/reference/commands/) distingue enviar uma mensagem de consultar uma fila; os [comandos de barra](/pt/guide/reference/slash-commands/) distinguem o título do terminal do nome do chat. A [revisão de PR](/pt/cases/review-a-pr/) usa o nome declarado no pacote: `$scoped-review`.

## 2026-09-18: exercícios executáveis e limites da verificação

| Mudança | Efeito para quem lê | Registro de verificação |
|---|---|---|
| O [relatório semanal de vendas](/pt/cases/analyze-a-spreadsheet/) inclui entradas e resultados completos | Baixe 46 linhas de dados sintéticos para praticar reembolsos, duplicatas e comparação entre períodos | [Conferência independente dos cálculos](/downloads/sales-weekly-report/record.md) |
| O [artigo baseado em fontes](/pt/cases/write-an-article/) inclui mapa de fatos e materiais conflitantes | Preserve o que é desconhecido sem tratar uma entrevista sintética como depoimento real | [Conferência de fontes e estrutura](/downloads/source-backed-article/validation/record.md) |
| A [apresentação](/pt/cases/create-a-slide-deck/) oferece PPTX, PDF e prévia de oito páginas | Confira texto editável e aparência dos slides; compatibilidade com todos os programas não é garantida | [Registro de software e renderização](/downloads/article-to-slides/validation/record.md) |
| O [caminho para criadores](/pt/guide/learning-paths/creator/) e o [caminho para desenvolvedores](/pt/guide/learning-paths/developer/) agora seguem entregáveis | Cada etapa traz material, critérios de aceitação e próximo passo; desenvolvedores podem registrar testes vermelhos e verdes | [Registro de nova execução](/downloads/developer-path/run-record.json) |
| [Quatro tipos de Skill](/pt/skills/examples/) têm pacotes completos para download | Revisão, escrita, pesquisa e automação incluem referências e verificações; exemplos de acionamento não são medição de roteamento | “Ambiente de verificação e evidências” nas páginas detalhadas |
| A [triagem de Issues](/pt/cases/use-cases/team-automation/issue-triage-suggestions/) corrige schema e critério de lançamento | “Três amostras e 80% de acordo” não justificam mais o lançamento; revisão humana continua recomendada | [Registro de teste a seco](/downloads/issue-triage/validation/record.md) |
| [Verificação de links](/pt/cases/use-cases/team-automation/scheduled-link-check/) e [recuperação de falhas](/pt/guide/reference/troubleshooting/failure-recovery-lab/) incluem material executado | Reproduza erros locais e recuperação; links externos, agendamento real e falhas de login não foram testados | [Registro de recuperação](/downloads/failure-recovery/validation/record.md) |

## 2026-09-18: filtro de casos e navegação dos caminhos

O [diretório de casos](/pt/cases/) permite filtrar por tipo de tarefa e palavra-chave, com URLs filtradas compartilháveis. Os cartões obtêm entregáveis e estado de verificação dos metadados de cada caso. Nas versões em chinês simplificado e tradicional, a barra lateral de aprendizagem mostra somente o caminho atual, seus passos e a ajuda relacionada; a visão geral para iniciantes fica no topo e as cinco etapas são numeradas. É possível redefinir um filtro sem resultados. Sem scripts, ainda se pode ler todos os casos.

## 2026-09-18: doze execuções de comparação de prompts

As [três comparações de prompts](/pt/prompts/comparison-lab/) agora incluem duas execuções reais de A e B para relatório de vendas, artigo com fontes e correção de bug, com resultados, duração e notas por critério. O [pacote de resultados](/downloads/prompt-comparison-results/prompt-comparison-results-1.0.0.zip) conserva erros de ferramentas, lacunas nos logs e hashes de caminhos anonimizados. O Agent principal avaliou sem ocultar a variante, os modelos reais usados são desconhecidos e os dados não provam taxa geral de sucesso nem economia de tempo.

## 2026-09-18: exercício completo de site

O caso [criar um site](/pt/cases/build-a-website/) inclui requisitos fixos, página HTML inicial, resultado de referência, modelo de aceitação e falha de âncora em botão. A página de referência foi conferida em desktop e com largura de 375 px; as correções reais e logs de links foram guardados. Não se afirma que houve implantação, inscrições ou efeito do modelo.

## 2026-09-18: entrada chinesa mais objetiva

A página inicial organiza tarefas, caminhos por função, busca de problemas e materiais reutilizáveis, removendo explicações repetidas de posicionamento e capacidades. A navegação principal em chinês simplificado e tradicional destaca tarefas, caminhos de aprendizagem e referências. O roteiro passa ao menu de recursos, e o celular usa as mesmas entradas.

## 2026-09-18: materiais fixos para iniciantes e exercício de recuperação

O [caminho de cinco passos para iniciantes](/pt/guide/learning-paths/beginner/) usa um único conjunto de materiais sintéticos de evento, comunicado de referência, quatro exemplos de erro e modelos de revisão e passagem de trabalho. O exercício vai de leitura e edição de um único arquivo à restauração real de uma cópia. O registro do script do autor demonstra apenas as operações de arquivo; não há avaliação independente de modelo nem prova de conclusão por leitores.

## 2026-09-18: datas do roteiro e entradas práticas

O [roteiro de aplicações de IA](/pt/ai-roadmap/) agora distingue artigos científicos, lançamentos de produto, artigos de engenharia e temas de projeto que não estão ordenados pela primeira data de publicação. Cada tema inclui fontes concretas e um exercício. A data de um artigo não representa mais adoção em toda a indústria, nem uma verificação estrutural de pacote Skill é apresentada como teste de acionamento no cliente. As URLs antigas permanecem; meses e anos históricos não são datas de eventos atuais. Cada tema inclui no texto links para as fontes e limites de aplicação.

## 2026-09-18: esclarecimentos contra leituras equivocadas

- A entrada de preços passou a “Referência de preços”. Capturas com fontes nas moedas originais ficam separadas de dados desconhecidos; estimativas não formam mais uma lista mundial do mais barato ao mais caro. Confira o preço real exibido pelo vendedor antes de comprar.
- As páginas correspondentes agora explicam no próprio texto as fontes, os limites de aplicação e o escopo das execuções reais. “Executado” cobre apenas os scripts e ambientes listados, não representa uma taxa de confiabilidade das saídas de modelos.
- A [prioridade das instruções](/pt/guide/context/context-priority/) diferencia papéis das mensagens, descoberta das instruções do projeto e permissões de execução, sem afirmar genericamente que instruções mais novas ou restritivas sempre prevalecem.
- [SDK](/pt/guide/developer-platform/sdk-overview/) e [Webhook](/pt/guide/developer-platform/webhooks/overview/) distinguem execução local, serviço próprio e desenho de callback; interfaces propostas não são descritas como contratos oficiais.
- Os [níveis de tarefa](/pt/prompts/ask-for-a-plan/) distinguem execução direta, planejamento prévio e aprovação de ações, evitando pausa indiscriminada em cada etapa.

As páginas correspondentes descrevem as fontes e os limites no texto. Este resumo não é uma referência completa das interfaces.

## Ao encontrar um problema em uma página

Todas as páginas do manual têm no rodapé um link localizado “Relatar um problema nesta página (rascunho no GitHub)”. Ele inclui apenas o título e o caminho no site e abre um rascunho de Issue público que ainda não foi enviado. Revise-o antes de enviar; é necessária uma conta GitHub.

Informe a seção, o conteúdo esperado e atual, o ambiente necessário e evidências públicas. Remova chaves de API, dados de contas, caminhos privados, dados de clientes e logs não anonimizados. O rascunho não coleta dados de tarefas nem inclui a query string da página.

Sem conta GitHub, copie o caminho e a descrição do problema para uma nota local e peça a um colaborador com acesso para enviar. Não há promessa de prazo de resposta e nenhuma mensagem é enviada automaticamente.

## Como a equipe do manual trata os relatos

Após reproduzir ou conferir a fonte, registre por que o relato foi aceito, corrigido ou ainda não pôde ser confirmado. Ao mudar um fato do produto, atualize o texto e as evidências sem marcar páginas não relacionadas como atualizadas. Ao mudar um exercício, sincronize o material de origem, o pacote para download e o artigo. Se uma conclusão anterior deixou de valer, explique o impacto do método antigo e os passos de migração, em vez de apenas escrever “conteúdo otimizado”.

Ao atualizar esta página, vincule as páginas afetadas e as fontes públicas e informe o que ainda não foi testado. Este é o histórico de mudanças de um manual da comunidade, não o changelog oficial da OpenAI.

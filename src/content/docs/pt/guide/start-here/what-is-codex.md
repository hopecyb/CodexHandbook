---
legacyVerification:
  status: "verified"
  products: "App / CLI / IDE / Cloud"
  basis: "Esta página só explica o posicionamento básico do Codex, tarefas adequadas e o modo de colaboração; links internos e formulações conceituais foram revisados, e o texto não mantém valores padrão de produto granulares e voláteis."
  checkedAt: "2026-07-26"
title: O que é o Codex
description: Explica em linguagem simples o que o Codex pode e não pode fazer, e as principais entradas de uso.
locale: pt
source_locale: zh-CN
source_revision: 'fd73011'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 2
---

O Codex é um **Agent de programação e trabalho com IA** da OpenAI. Você dá um objetivo; ele combina arquivos do projeto, ferramentas e sua aprovação para ler conteúdo, alterar conteúdo, rodar comandos, gerar resultados e então entregar o processo e as mudanças para você revisar.

Ele se parece mais com um colega digital que usa ferramentas. Você define o objetivo, os limites e os critérios de aceite; ele pesquisa, altera arquivos e executa passos — mas a decisão final continua sendo sua.

A documentação oficial do produto é a [OpenAI Codex](https://developers.openai.com/codex); este manual é um guia comunitário open source para aprender de forma sistemática e começar na prática. Não substitui a documentação oficial.

![Ilustração: você entrega ao Codex um cartão de tarefa e ele avança pelo notebook, documentos e terminal, marcando cada etapa](/illustrations/pt/what-is-codex.webp)

## Em que difere de um chat de IA comum

Muita gente, ao ver o Codex pela primeira vez, acha que é «só um chat de IA um pouco mais forte». A diferença principal está na capacidade de execução.

| O que você costuma usar | Como entender |
|---|---|
| Chatbot comum | Dá sugestões, explica conceitos, escreve um trecho |
| Codex | Além de responder, pode **ler arquivos, alterar arquivos, rodar comandos e gerar artefatos** |

ferramentas de chat comuns ficam sobretudo na resposta; o Codex, dentro do que você autoriza, age de verdade.

## Que tipo de tarefa vale entregar a ele

Se a tarefa, além de «conversar», precisa ler material, alterar coisas, rodar passos e produzir resultado, combina bem com o Codex.

Se você só quer um conceito, uma frase de inspiração ou uma sugestão genérica, um chat de IA comum também resolve.

<span id="choose-human-script-or-codex"></span>

## Passar ao Codex, escrever um script ou fazer você mesmo?

Digamos que um aviso de evento sai amanhã. Mudar a data de quarta para quinta, achar números repetidos na lista de inscrição e transformar dez entrevistas numa apresentação parecem todos “mexer com texto”, mas o que vale a pena delegar é diferente.

<figure class="workshop-illustration">
  <img src="/illustrations/en/choose-human-script-or-codex.webp" srcset="/illustrations/en/choose-human-script-or-codex-560.webp 560w, /illustrations/en/choose-human-script-or-codex.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Três postos de trabalho: escrever à mão numa folha, carimbar com um molde fixo e montar materiais diferentes num rascunho." loading="lazy" decoding="async">
  <figcaption>Uma mudança pequena você faz, uma regra repetida combina com script, e um rascunho que exige julgamento volta para revisão humana.</figcaption>
</figure>

| Pergunte-se em ordem | Se a resposta for “sim” | Como validar |
|---|---|---|
| ① Um erro teria efeito externo, ou não há forma confiável de saber se está certo? | **Uma pessoa decide.** O Codex pode extrair evidências ou rascunhar, mas não define data, não promete nem envia avisos por você. | O responsável confere o texto original e os destinatários; se não der para verificar, deixe a questão em aberto e não publique. |
| ② A regra é clara e será usada repetidamente? | **Transforme em script.** Por exemplo, checar duplicidade todo dia pelo número de inscrição; o Codex pode ajudar a escrever, sem adivinhar a regra de novo a cada dia. | Prepare dois números iguais, um diferente e um vazio e compare com o esperado anotado antes; gere primeiro a lista numa cópia. |
| ③ A regra é difícil de enumerar, mas dá para apontar as evidências e desfazer a mudança? | **Peça ao Codex um rascunho revisável.** Por exemplo, três pontos de dez entrevistas, cada um com o número do parágrafo. | Abra você mesmo os parágrafos, veja se o sentido foi mantido e se nenhum contraexemplo sumiu; guarde os originais. |
| ④ Nenhuma das anteriores, ou explicar e conferir demora mais que fazer? | **Faça você mesmo.** Alterar uma data já confirmada não pede automação. | Pré-visualize a linha antes de publicar e compare com o calendário ou a programação. |

**Uma mesma entrega também pode ser dividida.** Um script remove duplicatas da contagem pelo número; o Codex escreve um parágrafo com o resultado e sinaliza números vazios; o responsável decide se eles contam e depois se envia. Assim se separa “dá para verificar” de “quem tem autoridade para decidir”: mesmo com o número certo, isso não autoriza enviar um aviso por alguém.

Para a parte do Codex, você pode escrever:

```text
Usando só o resumo das inscrições e os trechos de entrevistas, redija uma apresentação do evento. Indique a linha da tabela em cada número e o número do parágrafo em cada afirmação.
Números vazios ou materiais conflitantes vão para “A confirmar”; não decida por mim. Salve o rascunho à parte, sem sobrescrever os originais e sem enviar nada.
```

## Em que situações dá para usar

Mesmo sem ser programador, você pode entender por estes cenários:

- **Ler e organizar material**: resumir documentos, atas, capturas de tela, planilhas
- **Escrever e editar conteúdo**: polir artigos, completar sumários, ajustar documentação
- **Fazer projetos pequenos**: montar uma página, alterar uma configuração, completar um template
- **Investigar e corrigir problemas**: ajudar a localizar o erro e o que olhar em seguida
- **Automatizar trabalho repetitivo**: deixar que ele rode primeiro um fluxo fixo

Quem programa pode encaixá-lo no fluxo de desenvolvimento; quem não programa pode tratá-lo como um assistente que executa passos.

## O que ele pode fazer

- **Compreender**: resumir informação de repositórios, documentos, tabelas e capturas
- **Criar e modificar**: escrever textos, alterar código, gerar páginas e configurações
- **Executar**: sob sua autorização, rodar comandos de terminal, buscar e navegar
- **Colaborar**: continuar a tarefa entre App, CLI, IDE, Cloud e outras entradas
- **Estender**: conectar fluxos repetíveis e sistemas externos via Skills, Plugins, MCP, Hooks etc. (capítulos avançados virão depois)

## O que ele não pode fazer (importante)

- Não substitui sua responsabilidade final sobre fatos, segurança e decisões de negócio
- Não garante que a primeira geração esteja totalmente correta; o resultado precisa ser verificável
- Não pode ultrapassar Sandbox, rede ou políticas da organização sem autorização
- Não deve ser tratado como «pipeline de publicação automática sem aceite»

## Julgamento básico ao usar

Trate o Codex como assistente; não entregue a responsabilidade junto.

Deixe-o fazer, investigar e alterar primeiro — e no fim confirme você mesmo:

- Ele alterou o lugar certo?
- Entendeu mal o seu objetivo?
- Os fatos que apresentou são confiáveis?
- As mudanças podem trazer efeitos colaterais?

## Fluxo comum

O fluxo costuma ser assim:

1. Você enuncia um objetivo
2. Ele responde ou apresenta um plano
3. Se for alterar arquivos ou rodar comandos, pode pedir sua aprovação
4. Ao terminar, informa o que mudou
5. Você verifica se o resultado corresponde ao esperado

O exemplo completo deste fluxo está em [Rodar a primeira tarefa](/pt/guide/getting-started/run-your-first-task/).

## Principais entradas de uso

| Entrada | Ideal para |
|---|---|
| App desktop | Padrão para iniciantes; projetos, tarefas e revisão de Diff visual |
| CLI | Usuários de terminal, scripts e automação |
| Extensão IDE | Trabalhar no editor com arquivos abertos e seleção |
| Web / Cloud | Conectar repositórios, ambientes na nuvem e tarefas longas |
| Mobile e remoto | Monitorar, aprovar e acompanhar de forma leve |

Tabela comparativa em [Comparação de recursos](/pt/guide/reference/feature-comparison/). Relações de conceitos em [Mapa de capacidades](/pt/guide/start-here/codex-capability-map/).

## Próximos passos

Se quiser fixar só três pontos, lembre:

1. O Codex não é só chat — ele também executa ações após autorização
2. A tarefa precisa deixar claro o objetivo, os limites e o que conta como «pronto»
3. Todo resultado precisa ser verificado; não confie às cegas

Páginas relacionadas:

1. [Escolher o cliente Codex](/pt/guide/choose-your-client/)
2. [Terminologia para iniciantes](/pt/guide/start-here/terminology-for-beginners/)
3. [Rodar a primeira tarefa](/pt/guide/getting-started/run-your-first-task/)

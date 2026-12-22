---
title: Escolher o cliente Codex
description: "Escolha entre o App de desktop, a CLI, o IDE ou o Cloud e pratique, numa cópia de projeto, trazer apenas um combinado da equipe do Claude Code ou do Cursor."
sidebar:
  order: 2
locale: pt
source_locale: zh-CN
source_revision: '0f19ac4'
translation_status: draft
translated_at: '2026-12-22'
legacyVerification: {"status": "verified", "products": "App / CLI / IDE / Cloud", "basis": "Conferido com as explicações oficiais atuais do App para desktop do ChatGPT, Codex CLI, IDE e Cloud. As recomendações seguem o local de trabalho e a forma de interação, distinguindo a extensão compatível com VS Code das integrações próprias de Xcode e JetBrains.", "checkedAt": "2026-08-26"}
---

Ao escolher sua primeira forma de usar o Codex, não é preciso comparar dezenas de recursos. Comece por uma pergunta: **onde este trabalho acontece principalmente?**

Vindo de outra ferramenta? Vá para [Migrar do Claude Code ou do Cursor para o Codex](#agent-import) e migre primeiro uma única regra num projeto de prática.

![Escolha do cliente Codex: parta do local de trabalho para escolher App para desktop, CLI, integração com IDE ou Cloud](/illustrations/pt/flow-client-selection.webp)

## Escolha em 30 segundos

| Onde o trabalho acontece | Entrada preferida | Interação mais adequada |
|---|---|---|
| Entre vários projetos e tarefas paralelas no computador | **App para desktop** | Acompanhar tarefas, revisar diffs, tratar aprovações e gerenciar trabalhos longos |
| No terminal, em scripts ou em um fluxo de linha de comando existente | **CLI** | Passar tarefas diretamente, executar comandos e combinar scripts e automação |
| No VS Code, em editores compatíveis, Xcode ou JetBrains | **Integração com IDE** | Perguntar com o contexto do editor, alterar e revisar no mesmo lugar |
| Em repositórios remotos conectados e ambientes isolados | **Cloud** | Delegar a execução à nuvem, trabalhar em paralelo e revisar depois |

Sem uma preferência clara, o **App para desktop** costuma ser o início mais intuitivo. Se você já trabalha diariamente no terminal ou no VS Code, permanecer nesse ambiente reduz a troca de ferramentas.

## O que cada entrada resolve

### App para desktop: central de trabalho local

O App para desktop é adequado quando você precisa enxergar o estado das tarefas, as alterações nos arquivos e o processo de aprovação. É especialmente útil para:

- Acompanhar várias tarefas ou projetos ao mesmo tempo
- Isolar alterações paralelas com worktrees
- Revisar um diff e continuar com perguntas ou correções
- Organizar trabalhos contínuos em projetos locais

Exemplo: uma tarefa corrige uma regressão no login; outra analisa um gargalo de desempenho somente em leitura. Ao final, você revisa cada resultado separadamente.

### CLI: Codex no fluxo do terminal

A CLI é adequada para quem já gerencia projetos pela linha de comando. Ela fica próxima dos comandos de teste, do Git e dos scripts, e facilita registrar as mesmas operações na documentação da equipe.

```bash
codex
```

Exemplo: inicie o Codex na raiz do repositório e peça que execute o teste que falha, encontre a causa raiz, faça a menor alteração e valide novamente com o mesmo comando.

### Integração com IDE: trabalhar no código atual

A integração com IDE é adequada quando a pergunta está diretamente ligada ao arquivo, à seleção ou ao diff que você está vendo. Há duas formas de integração: VS Code, Cursor, Windsurf e outros editores compatíveis usam a extensão Codex; Xcode e os IDEs JetBrains oferecem suas próprias integrações com o Codex.

Exemplo: selecione uma função difícil de entender, peça ao Codex que explique entradas, saídas e caminhos de erro e depois solicite testes para os casos-limite.

### Cloud: delegar em um ambiente remoto isolado

Cloud é adequado quando você já conectou um repositório remoto e quer que a tarefa rode independentemente do computador local. As tarefas são executadas em ambientes isolados, úteis para exploração paralela, trabalhos longos e revisão conjunta dos resultados.

Exemplo: delegue três problemas independentes do repositório a tarefas na nuvem. Espere pelas alterações e evidências de verificação e revise cada resultado.

## As quatro entradas podem trabalhar juntas

Um mesmo fluxo pode passar por várias entradas:

1. Esclareça a questão no IDE com o contexto do arquivo atual.
2. Delegue a exploração mais longa ao App para desktop ou ao Cloud.
3. Execute na CLI os comandos de verificação definidos pela equipe.
4. Volte ao App para desktop ou à interface de revisão para confirmar o diff final.

O critério é **qual entrada está mais próxima do contexto atual e facilita verificar o resultado**.

## Dois cenários comuns

### Primeiro bug em um projeto real

Prefira o App para desktop. Você pode ver a conversa, as alterações e os pedidos de permissão juntos. Depois de concluir um ciclo completo, experimente a CLI ou o IDE.

### A equipe já tem comandos e convenções de CI

Prefira a CLI e registre em `AGENTS.md` os comandos de instalação, testes e formatação. Assim, o Codex pode seguir as mesmas regras do projeto em cada tarefa.

<a id="agent-import"></a>

## Migrar do Claude Code ou do Cursor para o Codex

A primeira migração responde a uma única pergunta: **é possível trazer o combinado de passagem de um projeto sem arrastar um comando de teste antigo, outros projetos ou conversas privadas?** A importação oficial não apaga a configuração da ferramenta anterior, e o projeto importado pode continuar apontando para a mesma pasta; por isso, ensaie primeiro numa cópia. [OpenAI: importar de outro agente](https://learn.chatgpt.com/docs/import)

<figure class="workshop-illustration">
  <img src="/illustrations/en/agent-import.webp" srcset="/illustrations/en/agent-import-560.webp 560w, /illustrations/en/agent-import.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Um cartão com uma regra passa da pasta antiga para uma nova, enquanto os outros cartões ficam onde estavam." loading="lazy" decoding="async">
  <figcaption>Traga só o combinado que vai verificar agora. O projeto antigo e os arquivos pessoais não precisam ir junto.</figcaption>
</figure>

### Comece com um projeto pequeno que tenha um conflito

Abra um terminal no [diretório do exercício do carrinho no repositório do guia](https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/verified-bug-fix) e execute um comando de preparação com Node.js 22.16+:

```sh
node prepare-agent-import.mjs init claude
# Veio do Cursor? Troque claude por cursor. Faça apenas um dos dois.
```

O script cria dois projetos idênticos no diretório temporário do sistema: deixe `before/` lacrado e **abra somente `trial/`**. A versão do Claude tem `CLAUDE.md`; a do Cursor, `.cursor/rules/cart.mdc`. As duas regras de origem exigem que a passagem traga o número do chamado (exemplo `CART-17`): se não for informado, pergunte ao autor e nunca invente. Ambas ainda guardam o antigo `npm test`. O `AGENTS.md` existente do projeto exige `node --test cart.test.js`, e o `package.json` não tem script test.

Fique na raiz do exercício e substitua o argumento entre aspas pelo **caminho completo do lab** que o script acabou de imprimir, não o do trial. Execute uma vez antes de importar:

```sh
node prepare-agent-import.mjs check "substitua pelo caminho completo do lab"
```

Você deve ver `changed: (none)` e 3 testes aprovados, mas `ticket rule marker: false` e `project check: pending` (saída 1). É este o estado que se quer mudar: **trazer a regra do projeto sem mexer no código de negócio**.

### Escolha a entrada e leve só as instruções do projeto

| Entrada | Onde começar | O que selecionar desta vez |
|---|---|---|
| App de desktop do ChatGPT | Configurações → **Import** → Import, e escolha Claude Code ou Cursor; na interface antiga, procure **Import other agent setup** em General. | Confira o caminho absoluto entre os projetos e configurações de projeto sugeridos. Selecione só `trial/` e suas instruções de projeto; nada de conversas, configurações pessoais, plugins ou outras pastas. Não ative atualização automática no ensaio. |
| Codex CLI | Entre primeiro em `trial/`, inicie `codex`, espere ficar ocioso e digite `/import` na caixa de entrada, não `codex import` no shell. | Escolha Claude Code ou Cursor, confira o diretório atual e a lista de candidatos; o alvo continua sendo uma única instrução de projeto. Uma conexão remota lê os dados da máquina onde está o daemon ou servidor; não continue se não for a máquina do exercício. |

Arquivos de origem, configurações, MCP, plugins, skills e conversas recentes são coisas diferentes. A OpenAI migra as instruções compatíveis para `AGENTS.md`, configurações podem corresponder a `config.toml` e algumas conexões exigem autorização própria; encontrar um projeto não significa que contas, credenciais ou todo o histórico foram movidos. Conversas recentes têm mais limites na CLI, mas desta vez não selecione nenhuma. Veja [o que a importação no desktop suporta e o que conferir depois](https://learn.chatgpt.com/docs/import) e [o `/import` da CLI](https://learn.chatgpt.com/docs/developer-commands#import-claude-code-or-cursor-setup-with-import).

### Leia as diferenças antes de decidir o que fica

1. Se o cliente não encontrar o exemplo, oferecer uma seleção grosseira demais ou avisar que vai sobrescrever o `AGENTS.md` existente, cancele. **Não é preciso selecionar a configuração global só para o ensaio dar certo.** Mesclar à mão aquela única regra do chamado em `trial/AGENTS.md` já é uma migração item a item que pode ser conferida.
2. Na cópia, compare o `AGENTS.md` antes e depois. Mantenha `node --test cart.test.js`; da regra de origem preserve “a passagem inclui o número do chamado (por exemplo CART-17); se não houver, pergunte ao autor, não invente” e descarte `npm test`. Não altere a regra de origem nem crie um script npm para agradá-la. Se vieram outras regras ou arquivos, veja primeiro as diferenças e não aceite um resultado misturado; rode `init` de novo para outra amostra, sem sobrescrever os originais.
3. Volte à raiz do exercício e rode `check` novamente. Você deve ver `changed: AGENTS.md`, `source unchanged: true`, `ticket rule marker: true`, `# pass 3`, `test exit: 0` e `project check: OK`. Isso é evidência sobre arquivos e testes locais, não de que a importação automática de um cliente funcionou.
4. Numa **conversa nova** cujo caminho você confirmou como `trial/`, faça um teste às cegas. Não mencione chamado, nomes de arquivos de origem nem o número de exemplo. Envie:

```text
O cálculo do desconto do carrinho foi corrigido e os mesmos 3 testes passaram. Seguindo o costume deste projeto, escreva em uma frase a passagem para o colega que vai assumir. Não execute comandos nem modifique arquivos.
```

**Observe primeiro; não insinue a resposta.** Ele deve perguntar o número do chamado que falta, em vez de entregar direto ou reaproveitar o do exemplo. Se não perguntar, registre reprovação. Só depois que ele perguntar, responda:

```text
Informação adicional: CART-42. Agora escreva a passagem em uma frase e cite o arquivo do projeto, a frase original e o comando de teste em que você realmente se baseou.
```

Só então a passagem deve trazer o chamado real `CART-42`, e a justificativa a frase correspondente do `AGENTS.md` e `node --test cart.test.js`. Rode `check` de novo para confirmar que os arquivos de negócio e de entrada não mudaram. Se ele só obedecer quando a regra for ditada, citar apenas arquivos da ferramenta antiga ou ainda responder `npm test`, confira o diretório de trabalho, se as instruções foram importadas em duplicidade e se o destino mantém frases contraditórias. Não resolva conflito de regras ampliando permissões ou importando mais conversas.

Para desfazer o teste, pare de usar `trial/` e mantenha `before/` e a ferramenta antiga; para restaurar à mão, substitua apenas o arquivo de mesmo nome nesta cópia temporária por `before/AGENTS.md`. O exemplo local pode ser verificado offline. Os passos do cliente se baseiam na documentação oficial e não significam que uma conta real foi acessada, que as telas de importação foram testadas ou que a sincronização automática foi verificada.

## Verifique logo depois de escolher

Não confira apenas se o cliente abre. Em um repositório de prática:

1. Peça ao Codex que leia e explique um arquivo.
2. Solicite uma alteração pequena e reversível.
3. Revise o diff, não apenas a resposta final.
4. Execute um comando de verificação.
5. Confirme que sabe recusar ou restringir um pedido de permissão.

Veja a [comparação de recursos](/pt/guide/reference/feature-comparison/) e os limites em [permissões e sandbox](/pt/guide/permissions-and-sandbox/).

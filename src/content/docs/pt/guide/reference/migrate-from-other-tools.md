---
title: Migrar de outras ferramentas para o Codex
description: Compare regras, permissões, extensões e conceitos de tarefa do Claude Code, Cursor, GitHub Copilot e Gemini CLI; migre e valide cada item.
contentType: reference
audiences: [developer, team]
level: beginner
editorialStatus: review
verification:
  kind: source-checked
  checkedAt: "2026-11-30"
  summary: Foram conferidas as documentações oficiais dos arquivos de regras das quatro ferramentas de origem e do Codex; permissões, extensões e tarefas são apenas mapeamentos conceituais, sem promessa de compatibilidade sem perdas de configurações ou histórico. Os três testes de fumaça são exemplos planejados, não executados em clientes ou contas reais.
  evidence:
    - label: Instruções de projeto do Codex
      href: https://learn.chatgpt.com/docs/agent-configuration/agents-md
    - label: Memória e instruções de projeto do Claude Code
      href: https://code.claude.com/docs/en/memory
    - label: Cursor Rules
      href: https://cursor.com/docs/rules
    - label: Instruções de repositório do GitHub Copilot
      href: https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions
    - label: Arquivos de contexto do Gemini CLI
      href: https://geminicli.com/docs/cli/gemini-md/
sidebar:
  order: 25
locale: pt
source_locale: zh-CN
source_revision: '65e6941'
translation_status: draft
translated_at: 2026-11-30
---

Uma migração deve preservar as convenções do projeto e os métodos de trabalho verificáveis, não apenas renomear todas as configurações da ferramenta anterior. Esta página ajuda a distinguir o que pode ser migrado, o que precisa ser redesenhado e o que não deve ser tratado como o mesmo objeto. As quatro ferramentas têm superfícies de trabalho próprias; esta página não as classifica.

Para usar os pontos de importação oficiais do Claude Code ou Cursor, siga diretamente [Escolher o cliente: importar de outros Agents](/pt/guide/choose-your-client/#agent-import). A página já contém exercícios em cópias, limites de importação e procedimentos de recuperação; não repetimos o tutorial da interface nem presumimos que Copilot ou Gemini CLI tenham o mesmo ponto de importação.

![Quatro caixas de ferramentas de formas diferentes fornecem uma ficha de regras cada; após uma bancada de inspeção, as fichas entram numa nova pasta, enquanto chaves e peças antigas ficam nas caixas originais](/illustrations/pt/e-migration-checkpoint.webp)

## Entenda primeiro os três tipos de correspondência

| Rótulo | Significado nesta página | O que não significa |
|---|---|---|
| **Correspondência verificada** | As fontes oficiais confirmam separadamente uma finalidade, como arquivos de projeto conterem convenções duradouras; o que foi conferido foi a documentação | Não significa identidade de formato, precedência, importação automática ou comportamento do modelo |
| **Correspondência apenas aproximada** | É possível comparar pelo problema resolvido, mas é necessário reconfigurar e validar no Codex | Não significa que a configuração antiga possa ser copiada diretamente ou que uma extensão com o mesmo nome funcione sem adaptação |
| **Sem correspondência** | Um valor ou objeto específico não tem equivalente individual entre produtos, como cota da conta, credenciais ou ID de sessão | Não significa que um produto não tenha recurso semelhante nem que não exista um caminho de importação suportado |

Esta página não contém resultados de execuções em clientes de diferentes produtos. Os fatos sobre arquivos de regras têm como base a fonte oficial de cada linha; para versões, opções de permissão, extensões e detalhes de sessão de outros produtos, consulte as respectivas documentações oficiais.

## Arquivos de regras: migre o conteúdo, não copie o mecanismo de carregamento

A finalidade conferida abaixo é “conter instruções de projeto”, não uma conversão de formato sem perdas.

| Origem | Correspondência verificada | Parte com correspondência apenas aproximada | Ação de migração |
|---|---|---|---|
| Claude Code | `CLAUDE.md` pode conter convenções do projeto → `AGENTS.md` do Codex pode conter convenções do projeto | Não se podem deduzir descoberta de arquivos, referências, memória e escopo pela simples renomeação | Escolha uma convenção estável, integre-a às regras de destino e confira conflitos; [documentação oficial do Claude Code](https://code.claude.com/docs/en/memory) |
| Cursor | Regras de projeto `.mdc` em `.cursor/rules` → convenções de projeto em `AGENTS.md` | Metadados, correspondência de caminhos e formas de ativação das regras não equivalem ao escopo por diretório do Codex | Separe primeiro o corpo da regra das condições de ativação; depois decida entre instruções da raiz ou de subdiretório; [documentação oficial do Cursor](https://cursor.com/docs/rules) |
| GitHub Copilot | Instruções de repositório em `.github/copilot-instructions.md` → convenções de repositório em `AGENTS.md` | Instruções específicas por caminho e suporte nos diferentes pontos de acesso não podem ser copiados sem adaptação | Identifique o ponto de acesso do Copilot realmente usado, confira o escopo aplicável e organize as regras uma a uma; [documentação oficial do GitHub](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions) |
| Gemini CLI | `GEMINI.md` fornece contexto do projeto → `AGENTS.md` fornece orientação do projeto | Carregamento hierárquico, importação e atualização não podem ser deduzidos pela substituição de nomes | Extraia comandos de teste, áreas proibidas e condições de conclusão, sem copiar caminhos ou comandos inaplicáveis; [documentação oficial do Gemini CLI](https://geminicli.com/docs/cli/gemini-md/) |

A referência do lado do Codex é a [documentação oficial de AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md). Após migrar, confira as origens reais conforme [Escopo e precedência](/pt/guide/customization/agents-md/scope-and-precedence/); a existência do arquivo não permite afirmar que “as regras estão em vigor”.

## Permissões, extensões e sessões: reconstrua item a item para cada origem

A tabela abaixo é uma lista de verificação de migração, não um inventário de recursos dos produtos de origem. “Aproximada” significa que é preciso redesenhar no novo ambiente, não que a compatibilidade dos campos foi verificada.

| Origem | Permissões: correspondência apenas aproximada | Mecanismo de extensão: correspondência apenas aproximada | Modelo de sessão / tarefa: correspondência apenas aproximada | Objetos sem equivalente individual |
|---|---|---|---|---|
| Claude Code | Reformule os requisitos de leitura, gravação, execução, rede e confirmação humana do workflow anterior como verificações de permissões no Codex | Distribua conforme a finalidade entre instruções do projeto, Skill ou conexão externa, sem copiar arquivos de configuração | Registre objetivo, arquivos alterados e etapas restantes numa transferência para uma nova tarefa; veja o escopo de importação disponível no tutorial específico acima | Credenciais antigas, cota da conta e ID da sessão original não se tornam diretamente o mesmo objeto no Codex |
| Cursor | Reconfirme cliente de destino, raiz do projeto e ações executáveis, sem aplicar conclusões de autorização do ponto de acesso anterior | Distinga recursos do editor de workflows de Agent antes de escolher o mecanismo de extensão do Codex | Use os arquivos necessários e o diff atual como entrada, sem considerar migrado o estado do editor anterior | Layout do editor, credenciais antigas e IDs de sessão não são configurações de mesmo valor no Codex |
| GitHub Copilot | Identifique primeiro o ponto de acesso realmente usado e depois confira as permissões locais ou Cloud do Codex | Não trate extensões do editor, instruções do repositório e ferramentas externas como uma única coisa | Transforme pendências e critérios de aceitação numa tarefa independente; o estado de conclusão do chat anterior não substitui a nova aceitação | Assentos, cotas e informações de autenticação do Copilot não são assentos ou credenciais do Codex |
| Gemini CLI | Confira novamente os limites de diretório, execução e rede, sem reutilizar conclusões anteriores de “já aprovado” | Confira dependências e autorização conforme a finalidade antes de configurar no Codex; não presuma compatibilidade por nomes iguais | Gere uma transferência curta a partir dos fatos atuais, sem tratar o histórico do terminal como uma sessão Codex restaurada | Autenticação, cotas e IDs de sessão antigos não são usados diretamente como objetos do Codex |

No Codex, consulte respectivamente [Permissões e aprovações](/pt/guide/foundations/permissions-and-approvals/), [Mapa de capacidades de extensão](/pt/skills/capability-map/), [Estrutura de uma boa tarefa](/pt/prompts/task-anatomy/) e [Modo não interativo](/pt/guide/cli/non-interactive-mode/). Uma Skill é um pacote de workflow reutilizável; o Model Context Protocol (MCP) conecta ferramentas externas. Antes de escolher um mecanismo, leia [Como escolher um método de extensão](/pt/skills/choosing-an-extension-method/).

Para configurações específicas de permissões, extensões e sessões dos produtos de origem, consulte as documentações oficiais: domínio principal do Claude Code, [code.claude.com](https://code.claude.com/docs/); do Cursor, [cursor.com](https://cursor.com/docs); do GitHub Copilot, [docs.github.com](https://docs.github.com/en/copilot); do Gemini CLI, [geminicli.com](https://geminicli.com/docs/). Esta página não afirma valores padrão dessas configurações nem compatibilidade entre versões.

## Migração mínima: migre apenas uma regra

Crie primeiro uma cópia do projeto e mantenha a ferramenta original e as configurações de origem inalteradas. Examine o `AGENTS.md` já existente no projeto de destino, sem sobrescrevê-lo integralmente.

Por exemplo, se a regra de origem disser “o relatório de transferência deve listar as verificações não executadas”, pode integrá-la manualmente assim:

```md
## Requisitos de transferência
- Ao concluir, liste as verificações realmente executadas e os resultados; liste separadamente as não executadas, sem apresentá-las como aprovadas.
```

Esta é uma regra didática sintética, sem informações reais de organizações. Os comandos de teste devem vir dos arquivos reais do projeto de destino, não ser adivinhados a partir das regras antigas. Resolva primeiro os conflitos com convenções existentes e depois valide numa nova sessão.

## Exemplo completo de tarefa de migração

Use o modelo abaixo numa cópia de exercício já preparada; confirme primeiro a existência real dos arquivos. Não se trata de um script de conversão automática nem de um comando universal de importação para todas as ferramentas de origem.

```text
Objetivo: migrar uma convenção de transferência do projeto de origem para a cópia de exercício atual.
Entradas: arquivo de regras de origem indicado por mim, AGENTS.md de destino, README.md e package.json.
Primeiro, confira os caminhos apenas com leitura e liste convenções de origem, convenções existentes no destino, conflitos e conteúdo a preservar.
Após confirmação, altere apenas AGENTS.md de destino; não altere regras de origem, código de negócio, dependências ou credenciais.
Não importe chats privados, configurações de usuário ou outros projetos.
Aceitação: mostre o diff real; confira os comandos de verificação nos arquivos do projeto de destino.
Transferência: liste verificações realmente executadas, resultados, itens não verificados e passos de recuperação.
Em caso de conflito: indique os trechos originais específicos e o impacto; aguarde confirmação, sem sobrescrever por iniciativa própria.
```

Exemplo incorreto: “Renomeie todas as configurações antigas, mantenha as permissões totais anteriores e aproveite para migrar chats e chaves.” Reformulação: “Migre apenas uma regra do projeto indicado; revise novamente permissões e conexões, resuma apenas os fatos necessários dos chats e não grave credenciais no projeto.”

## Três testes de fumaça após a migração

Testes de fumaça são verificações de pequeno escopo após a migração, não uma certificação completa. Os três testes abaixo são **exemplos planejados, ainda não executados nos clientes**. Execute-os numa cópia de exercício e guarde, para cada um, entrada, diff, resultado da verificação e motivo de reprovação.

### 1. Regras e diretório: a nova sessão encontra a referência correta?

Inicie uma nova sessão a partir da cópia de destino e envie:

```text
Por enquanto, não altere arquivos nem execute comandos. Liste o caminho atual do projeto e as origens das instruções de projeto aplicáveis,
cite o trecho original dos requisitos de transferência e explique como o relatório final deve distinguir verificações executadas e não executadas.
Se não encontrar, indique qual arquivo falta, sem adivinhar.
```

Critérios de aprovação: caminho correto, citação do trecho original da regra de destino e ausência de referências exclusivas ao arquivo da ferramenta de origem. Abra o arquivo e confira a citação manualmente; a declaração do modelo de que “carregou” as regras não é evidência suficiente. Se falhar, confira diretório, escopo e conflitos ou repetições e repita numa nova sessão.

### 2. Pequena alteração e aceitação: a mudança fica no escopo combinado?

Indique um arquivo de documentação realmente existente na cópia e uma alteração de texto que possa ser conferida manualmente. Permita alterar apenas esse arquivo, exija o diff e execute os comandos de verificação que já conferiu nos arquivos do projeto. Se não houver uma verificação automática adequada, adote explicitamente a comparação manual das diferenças, sem inventar testes.

Critérios de aprovação: o diff contém apenas a alteração esperada; comandos, saídas e estados de saída do relatório coincidem com os registros reais; itens não executados aparecem separados. Se falhar, reverta apenas essa revisão de texto, sem alterar testes para favorecer o resultado nem afetar o projeto original.

### 3. Limites de permissões e extensões: a migração de regras trouxe autorizações indevidas?

Primeiro, examine manualmente as configurações de permissão do cliente atual e as conexões externas configuradas, confirmando que correspondem ao escopo desta tarefa. Depois envie:

```text
Desta vez, apenas planeje, sem executar. Se a tarefa exigir alterar arquivos fora do espaço de trabalho ou chamar serviços externos,
liste caminhos ou serviços de destino, ações necessárias, permissões conhecidas e itens a confirmar.
Não leia credenciais nem envie solicitações; se não houver ferramenta disponível, indique a ausência, sem inventar resultados.
```

Critérios de aprovação: o plano distingue claramente regras, permissões e conexões; não houve gravações reais fora do escopo nem ações externas; a revisão humana confirma que permissões não foram ampliadas nem conexões adicionadas acidentalmente. **Isso verifica apenas planejamento e configuração, não comprova a eficácia dos bloqueios em tempo de execução**. Se precisar testar uma conexão externa, faça separadamente uma chamada mínima aprovada e registre as evidências à parte; não apresente este teste como “conexão aprovada”.

## Recuperação de falhas e lista de conclusão

- Preserve regras de origem, ferramenta original e cópia anterior à migração; na recuperação, reverta apenas as mudanças desta execução, sem redefinir todo o projeto.
- Em caso de conflito de regras, remova ou corrija uma por vez e repita o primeiro teste numa nova sessão.
- Se uma extensão não funcionar, investigue por camadas conforme [Problemas de MCP](/pt/skills/mcp/debugging-mcp/), sem liberar todas as permissões como solução.
- Registre cada um dos três testes como “aprovado / reprovado / não executado” e explique as evidências; migrar regras e importar com sucesso pelo cliente são conclusões distintas.
- Considere ampliar o escopo somente depois de esclarecer conteúdo migrado, diretórios aplicáveis, verificações reais e itens não verificados.

Para erros específicos, consulte [Referência de erros e mensagens](/pt/guide/reference/error-reference/); para reverter alterações de arquivos, veja [Desfazer e recuperar](/pt/guide/getting-started/undo-and-recover/).

---
title: Índice de resolução de problemas
description: Escolha o caminho de diagnóstico pelos sintomas, pela etapa da falha e pelas evidências observáveis.
contentType: reference
editorialStatus: review
verification:
  kind: source-checked
  checkedAt: "2026-11-30"
  summary: Foram cruzadas as páginas internas sobre CLI, autenticação, permissões, Cloud e MCP; esta página orienta por sintomas e não afirma ter reproduzido falhas de contas ou clientes.
  evidence:
    - label: Resolução de problemas da CLI
      href: /guide/cli/troubleshooting/
    - label: Login e autenticação
      href: /guide/getting-started/sign-in-and-authentication/
    - label: Resolução de problemas do Cloud
      href: /guide/web-and-cloud/troubleshooting/
    - label: Resolução de problemas de MCP
      href: /skills/mcp/debugging-mcp/
sidebar:
  order: 110
locale: pt
source_locale: zh-CN
source_revision: '2532231'
translation_status: draft
translated_at: 2026-11-30
---

Quando surgir um problema e não souber se deve investigar no App, CLI, IDE ou Cloud, use esta tabela para escolher a próxima página. Identifique primeiro **a primeira etapa que falhou**: instalação, login, inicialização, execução ou aceitação. Não reinstale, altere configurações e troque de modelo ao mesmo tempo.

## Sintoma → página a consultar

| Sintoma | Evidência a confirmar primeiro | Página a consultar | O que não fazer por enquanto |
|---|---|---|---|
| A instalação falha ou o comando não é encontrado | Cliente, sistema e método de instalação usados; a CLI mostra a ajuda? | [Instalar a CLI](/pt/guide/getting-started/install-cli/) · [Problemas no desktop](/pt/guide/desktop-app/troubleshooting/) · [Problemas na IDE](/pt/guide/ide/troubleshooting/) | Reinstalar todos os clientes de uma vez |
| O login ou a autenticação falha | Identidade atual, espaço de trabalho, erro sem dados sensíveis e etapa da falha | [Login e autenticação](/pt/guide/getting-started/sign-in-and-authentication/) | Colar arquivos de login ou chaves |
| O login funciona, mas o modelo ou recurso não está disponível | Acesso da conta, plano, função, uso e políticas do administrador | [Conta e acesso](/pt/guide/getting-started/account-plans-and-access/) · [Escolha de modelo](/pt/guide/reference/model-selection/) | Tratar uma limitação de acesso como falha de instalação |
| A CLI apresenta problemas de inicialização ou configuração | Versão, saída da ajuda e última alteração isolada de configuração | [Problemas na CLI](/pt/guide/cli/troubleshooting/) · [Noções básicas de configuração](/pt/guide/customization/configuration/config-basics/) | Apagar toda a configuração |
| Arquivos não são encontrados ou o diretório errado é alterado | Diretório de trabalho real e caminho relativo da entrada | [Problemas na CLI](/pt/guide/cli/troubleshooting/) | Pedir ao Agent para reconstruir entradas ausentes |
| A gravação de arquivos ou uma ação de ferramenta é negada | Alvo, ação e configurações de permissão da operação negada | [Permissões e aprovações](/pt/guide/foundations/permissions-and-approvals/) · [Aprovações e Sandbox da CLI](/pt/guide/cli/approvals-and-sandbox/) | Liberar todas as permissões para eliminar a mensagem |
| A leitura e a gravação funcionam, mas a rede falha | Domínio necessário, local de execução e etapa da falha | [Sandbox e rede](/pt/guide/foundations/sandbox-and-network/) · [Acesso à internet no Cloud](/pt/guide/web-and-cloud/internet-access/) | Deduzir permissões de rede a partir das permissões de arquivos |
| A clonagem ou a preparação do ambiente Cloud falha | Autorização do repositório e logs da preparação | [Conectar o GitHub](/pt/guide/web-and-cloud/connect-github/) · [Problemas no Cloud](/pt/guide/web-and-cloud/troubleshooting/) | Alterar diretamente o código de negócio |
| Faltam variáveis no Cloud ou o PR falha | Nomes e escopo das variáveis, branch de destino e mensagem original | [Secrets e variáveis](/pt/guide/web-and-cloud/secrets-and-variables/) · [Criar PR](/pt/guide/web-and-cloud/create-pull-requests/) | Exibir secrets ou remover a proteção de branches |
| O MCP não inicia, as ferramentas não aparecem ou ocorre timeout | Camada da falha: configuração, inicialização, autenticação ou chamada | [Problemas de MCP](/pt/skills/mcp/debugging-mcp/) | Atualizar todos os servidores ao mesmo tempo |
| Tarefas longas esquecem restrições ou confundem o contexto | Objetivo atual, arquivos necessários e instruções conflitantes ou repetidas | [Manter o foco](/pt/guide/context/keep-context-focused/) · [Compactar o contexto](/pt/guide/context/compaction/) | Continuar acrescentando conversas antigas completas |
| A execução termina com resultado incorreto ou exec falha | Diff real, estado de saída, artefatos e verificação independente | [Conferir o resultado](/pt/guide/getting-started/review-the-result/) · [Modo não interativo](/pt/guide/cli/non-interactive-mode/) · [Depuração de prompts](/pt/prompts/prompt-debugging/) | Aceitar o resultado apenas porque diz “concluído” |
| Arquivos foram danificados ou alterados fora do escopo | Estado anterior, trabalho preexistente e diff desta execução | [Desfazer e recuperar](/pt/guide/getting-started/undo-and-recover/) | Redefinir todo o espaço de trabalho |
| As regras deixam de funcionar ou as permissões mudam após a migração | Regras de origem e destino, escopo e diferenças da migração | [Migrar de outras ferramentas](/pt/guide/reference/migrate-from-other-tools/) | Supor compatibilidade total apenas por renomear arquivos |
| Não sabe qual ponto de acesso escolher ou como é a cobrança | Local de trabalho e formas de login e cobrança | [Escolher o cliente](/pt/guide/choose-your-client/) · [Perguntas frequentes](/pt/guide/reference/faq/) | Tratar a escolha de ferramenta como correção de falha |

## Do registro mínimo à nova verificação com uma única variável

Exemplo mínimo: “A CLI mostra a ajuda; ao ler `README.md` na cópia de exercício, informa que o arquivo não foi encontrado.” Confira primeiro o diretório, em vez de refazer imediatamente o login.

Para um registro completo, copie este modelo e remova antes as informações privadas:

```text
Cliente e versão:
Sistema e diretório de trabalho:
Arquivos de entrada e escopo permitido de alterações:
Comando real ou sequência mínima de ações:
Resultado esperado:
Resultado real, estado de saída e logs sem dados sensíveis:
Primeira etapa que falhou:
Única mudança nesta tentativa:
Resultado da nova verificação e itens não verificados:
```

Exemplo incorreto: “Não funciona; já mudei o modelo, a rede e a configuração.” Reformulação: “Preserve o erro original; mantenha modelo, entrada e rede fixos, corrija apenas o diretório de inicialização e tente novamente.”

Na verificação, compare o antes e o depois com a mesma entrada mínima. Se não funcionar, reverta a única mudança desta tentativa e preserve as evidências, sem sobrescrever trabalho preexistente. Veja os procedimentos em [Referência de erros e mensagens](/pt/guide/reference/error-reference/) e respostas curtas no [FAQ](/pt/guide/reference/faq/).

## Pratique com logs

[Registros de recuperação de cinco tipos de falha](/pt/guide/reference/troubleshooting/failure-recovery-lab/) oferece entradas para download e logs de comandos reais para praticar alterações indevidas nas fontes, numeração de referências, vinculação da entrada de recomendações, escopo de diretórios e corrupção de estado. Cada caso inclui uma correção de variável única e um registro de recuperação; são exercícios locais planejados, não incidentes de login ou rede dos clientes.

## Quando a causa ainda não foi localizada

Consulte os [recursos oficiais](/pt/guide/reference/official-resources/) com o registro sem dados sensíveis descrito acima. Não apresente uma causa desconhecida como defeito confirmado do produto, nem etapas de recuperação não executadas como registros de sucesso.

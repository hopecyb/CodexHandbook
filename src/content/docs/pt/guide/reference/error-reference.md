---
title: Referência de erros e mensagens
description: Encaminhe falhas comuns com uma reprodução mínima, critérios de diagnóstico e correções de variável única, sem manter uma tabela de códigos de erro não confirmados.
contentType: reference
editorialStatus: review
verification:
  kind: source-checked
  checkedAt: "2026-11-30"
  summary: Foram lidas as páginas internas de resolução de problemas e executados localmente codex --help, codex exec --help e codex --version (0.162.1); não foram reproduzidos incidentes de autenticação, rede, Cloud ou MCP, e os nomes dos sintomas não são tratados como mensagens de erro literais fixas.
  evidence:
    - label: Resolução de problemas da CLI
      href: /guide/cli/troubleshooting/
    - label: Modo não interativo
      href: /guide/cli/non-interactive-mode/
    - label: Resolução de problemas de MCP
      href: /skills/mcp/debugging-mcp/
sidebar:
  order: 100
locale: pt
source_locale: zh-CN
source_revision: 'a2ed8d4'
translation_status: draft
translated_at: 2026-11-30
---

Esta página ajuda a escolher a próxima verificação a partir de um registro de falha. Exceto pelas mensagens de terminal explicitamente identificadas, as tabelas contêm **categorias de sintomas, não textos literais de erro cuja ocorrência seja garantida**. Não deduza delas códigos de saída fixos ou significados de erros do servidor.

## Preserve primeiro uma reprodução mínima

Registre cliente, versão, sistema, diretório de trabalho, entrada, erro literal e resultado esperado. Mantenha apenas a tarefa mínima que reproduz o problema; remova credenciais e conteúdo privado dos logs.

Pode começar localmente por verificações de ajuda que não chamam o modelo:

```sh
codex --version
codex --help
codex exec --help
```

Estas três instruções foram realmente executadas durante esta edição: a versão mostrou `codex-cli 0.162.1`, as duas ajudas mostraram o uso, e todos os códigos de saída foram 0. O Sandbox também emitiu um aviso de que não foi possível criar aliases de PATH; a ajuda funcionar não comprova que instalação, login e tarefas de modelo estejam todos normais. As reproduções abaixo são **procedimentos de verificação sugeridos; nenhum incidente foi provocado numa conta real**.

## Instalação, diretório, argumentos e configuração

| Mensagem ou sintoma | Reprodução mínima / entrada de verificação | Critério de diagnóstico | Correção e nova verificação |
|---|---|---|---|
| `command not found: codex` | Abra um terminal novo e execute `codex --help` | O shell ainda não encontrou o comando; não é uma falha de tarefa do modelo | Confira o método de instalação e o `PATH` em [Instalar a CLI](/pt/guide/getting-started/install-cli/) e repita o mesmo comando de ajuda |
| A ajuda funciona, mas arquivos não são encontrados ou o projeto errado é alterado | Numa cópia de exercício, confira o diretório atual e o caminho relativo de um arquivo conhecido | O diretório de inicialização é mesmo o projeto de destino? O arquivo existe? | Entre no diretório correto; a ajuda local confirma que `-C` / `--cd <DIR>` define a raiz de trabalho. Veja [Problemas na CLI](/pt/guide/cli/troubleshooting/) |
| Um argumento não é reconhecido | Compare o comando original com `codex --help` e `codex exec --help` | A qual ponto de acesso pertence o argumento? A versão local o lista? | Mantenha apenas argumentos listados na ajuda local; não os copie de outras ferramentas ou versões. Veja [Modo não interativo](/pt/guide/cli/non-interactive-mode/) |
| A inicialização ou o carregamento falha após mudar a configuração | Preserve uma cópia anterior e compare apenas a alteração de configuração mais recente | A hierarquia do arquivo, a sintaxe e as opções suportadas pela versão atual coincidem? | Reverta essa alteração isolada e adicione as opções uma a uma conforme [Noções básicas de configuração](/pt/guide/customization/configuration/config-basics/); não apague todo o diretório de configuração |

A estrutura mínima de comando confirmada pela ajuda local é a seguinte; **foram conferidos apenas os argumentos, sem executar a tarefa de modelo abaixo**. Use-a depois de confirmar que o diretório atual é uma cópia de exercício:

```sh
codex exec --cd . --sandbox read-only "Leia README.md, resuma a sua finalidade e cite trechos originais; não altere arquivos nem acesse a rede."
```

“Não alterar” em linguagem natural é uma restrição da tarefa; `--sandbox read-only` é uma limitação de execução. Nenhuma das duas equivale a cortar toda a comunicação com o serviço do modelo. Veja os limites de rede em [Sandbox e rede](/pt/guide/foundations/sandbox-and-network/).

## Autenticação, uso e permissões

| Mensagem ou sintoma | Reprodução mínima / entrada de verificação | Critério de diagnóstico | Correção e nova verificação |
|---|---|---|---|
| O login ou a autenticação falha | Confira `codex login status` conforme a página interna de autenticação e registre a mensagem sem dados sensíveis | O comando está instalado? A identidade atual corresponde ao ponto de acesso desejado? | Siga [Login e autenticação](/pt/guide/getting-started/sign-in-and-authentication/); não coloque tokens nos logs |
| Continua sem acesso após o login ou surge um limite de uso | Consulte conta, espaço de trabalho, plano e mensagem de uso atuais | É um problema de acesso ou cota, e não de instalação? | Siga a página da conta e as políticas do administrador; veja [Conta e acesso](/pt/guide/getting-started/account-plans-and-access/), sem reinstalar repetidamente |
| Uma gravação ou chamada de ferramenta é negada | Na cópia, preserve a etapa negada, o caminho de destino e a descrição das permissões atuais, sem ampliar o teste | Trata-se de limite de arquivos, aprovação negada ou política da organização? | Restrinja a ação aos caminhos permitidos ou interrompa-a; veja [Permissões e aprovações](/pt/guide/foundations/permissions-and-approvals/) e [Aprovações e Sandbox da CLI](/pt/guide/cli/approvals-and-sandbox/) |
| O acesso à rede falha | Registre o domínio necessário à ação que falhou e a etapa em que ocorreu, sem testar sites irrelevantes | Permissão de escrita não significa permissão de rede; também é preciso distinguir ambiente local, Cloud e serviços externos | Consulte [Sandbox e rede](/pt/guide/foundations/sandbox-and-network/) ou [Acesso à internet no Cloud](/pt/guide/web-and-cloud/internet-access/); não desative todos os limites |

A referência para `codex login status` é a página interna de autenticação; ele não foi executado nesta edição e nenhuma credencial foi lida. Confira os códigos de estado retornados pelo serviço junto com o corpo da resposta na documentação oficial; esta página não atribui uma causa única a um número.

## Cloud, extensões e resultados das tarefas

| Mensagem ou sintoma | Reprodução mínima / entrada de verificação | Critério de diagnóstico | Correção e nova verificação |
|---|---|---|---|
| O Cloud não acessa o repositório | Escolha um destino ao qual deveria ter acesso e registre os logs da autorização do repositório sem dados sensíveis | Falhou a conexão com o repositório ou a preparação do ambiente? | Confira a autorização em [Conectar o GitHub](/pt/guide/web-and-cloud/connect-github/), depois consulte [Problemas no Cloud](/pt/guide/web-and-cloud/troubleshooting/) |
| Faltam variáveis ou dependências no Cloud | Compare os nomes das variáveis necessárias, a etapa de configuração e os logs, sem exibir os valores | Há inconsistência no nome, no escopo ou na preparação do ambiente? | Corrija um item conforme [Secrets e variáveis](/pt/guide/web-and-cloud/secrets-and-variables/) e repita a mesma tarefa |
| A criação de PR ou o push falha | Preserve a branch de destino e a mensagem original de recusa, sem repetir o push | Pode envolver permissões do repositório, proteção de branches ou exigências do processo | Confira [Criar Pull Request](/pt/guide/web-and-cloud/create-pull-requests/); não altere regras de proteção para eliminar o erro |
| O MCP não inicia, faltam ferramentas ou ocorre timeout | Mantenha apenas um servidor sob investigação por vez e registre o caminho do comando, os logs de inicialização e a etapa da conexão | Distinga configuração, transporte, autenticação e execução de ferramentas | Verifique por camadas conforme [Problemas de MCP](/pt/skills/mcp/debugging-mcp/); dependência ausente e timeout de ferramenta não são a mesma falha |
| O contexto fica confuso ou omite restrições | Abra uma nova tarefa com uma entrada e um objetivo claro | A nova tarefa ainda falha? O contexto antigo contém conflitos? | Faça uma transferência curta; veja [Manter o foco](/pt/guide/context/keep-context-focused/) e [Compactação](/pt/guide/context/compaction/) |
| exec termina com código diferente de zero, ou a resposta diz que houve sucesso mas o resultado é inadequado | Salve comando, estado de saída, logs e artefatos reais; confira com uma verificação independente | Distinga falha do processo de falha na aceitação do conteúdo; não avalie apenas a resposta final | Veja [Modo não interativo](/pt/guide/cli/non-interactive-mode/) e [Verificação e revisão humana](/pt/guide/foundations/verification-and-human-review/); corrija apenas um item localizado por evidências |

## Exemplo de registro completo e reformulação de erros

O modelo de relatório abaixo é sintético; não é um log de incidente real desta edição:

```text
Ponto de acesso e versão: CLI; preencher a saída real de codex --version
Sistema e diretório: preencher o sistema; o diretório atual é a cópia de exercício
Entrada mínima: README.md; apenas resumir a finalidade, sem gravar arquivos
Comando: colar o comando realmente executado, sem credenciais
Esperado: citar trechos originais de README.md
Real: colar erro literal, estado de saída e etapa; se não iniciou, escrever que não iniciou
Mudança recente: apenas o diretório de inicialização foi alterado
Nova verificação: repetir na cópia correta; registrar o resultado, sem escrever “deve passar”
```

Exemplo incorreto: “Ao ver uma falha de permissão, mude para permissões totais, depois troque o modelo, reinstale e limpe a configuração.” Reformulação: “Preserve o erro, confirme primeiro o alvo negado e a política em vigor; ajuste apenas o escopo da tarefa e repita a mesma entrada mínima.”

## Aceitação e recuperação após a correção

1. Repita a entrada mínima original nas mesmas condições e confira o resultado esperado, não apenas o desaparecimento do erro.
2. Registre a única mudança, o comando, o estado de saída, os artefatos e os itens não verificados. Marque como “não executadas” as verificações que não foram feitas.
3. Se não funcionar, restaure a configuração ou a cópia de exercício que acabou de alterar, sem sobrescrever trabalho preexistente do usuário; para recuperar arquivos, veja [Desfazer e recuperar](/pt/guide/getting-started/undo-and-recover/).
4. Se a causa continuar desconhecida, leve o registro sem dados sensíveis aos [recursos oficiais](/pt/guide/reference/official-resources/) ou volte ao [encaminhamento por sintomas](/pt/guide/reference/troubleshooting/).

---
title: Perguntas frequentes
description: Encontre o próximo passo sobre instalação, login, execução, resultados, permissões, custos e privacidade em 30 respostas curtas.
contentType: reference
editorialStatus: review
verification:
  kind: source-checked
  checkedAt: "2026-11-30"
  summary: Foram cruzadas as páginas internas sobre instalação, autenticação, contas, permissões e verificação; esta página encaminha perguntas, sem afirmar preços fixos ou permissões padrão, e não foram testados contas, instalação nem interfaces dos clientes.
  evidence:
    - label: Instalar a CLI
      href: /guide/getting-started/install-cli/
    - label: Login e autenticação
      href: /guide/getting-started/sign-in-and-authentication/
    - label: Contas, planos e acesso
      href: /guide/getting-started/account-plans-and-access/
    - label: Verificação e revisão humana
      href: /guide/foundations/verification-and-human-review/
sidebar:
  order: 20
locale: pt
source_locale: zh-CN
source_revision: 'ad6a8ea'
translation_status: draft
translated_at: 2026-11-30
---

Esta página encaminha dúvidas avulsas para as páginas de referência correspondentes, sem substituir as instruções completas. Encontre primeiro o sintoma e siga o link da resposta curta; se tiver o erro completo, consulte diretamente a [Referência de erros e mensagens](/pt/guide/reference/error-reference/).

![Um feixe de sinais de falha passa por um distribuidor e segue para uma caixa de ferramentas, uma fechadura e uma lupa; apenas o canal correspondente se ilumina](/illustrations/pt/e-faq-routing.webp)

## A instalação não funciona

**1. Que cliente devo instalar pela primeira vez?**

Escolha conforme o local de trabalho: gestão de tarefas no desktop, comandos no terminal, colaboração no editor ou tarefas de repositório na nuvem. Veja [Escolher o cliente](/pt/guide/choose-your-client/); não é preciso instalar todos os pontos de acesso ao mesmo tempo.

**2. O terminal mostra `command not found: codex`. Devo refazer o login?**

Confira primeiro a instalação e o `PATH` do shell atual; enquanto o comando não for encontrado, autenticação não é a primeira hipótese a investigar. Veja [Instalar a CLI](/pt/guide/getting-started/install-cli/).

**3. Posso usar um único comando de instalação encontrado online em todos os sistemas?**

Não copie comandos entre sistemas. Escolha o método oficial conforme o sistema e o gestor de pacotes e depois confira a versão. Veja [Instalar a CLI](/pt/guide/getting-started/install-cli/).

**4. A extensão da IDE não abre. É o mesmo que uma falha de instalação da CLI?**

Investigue primeiro o editor, a extensão e o estado do login no ponto de acesso realmente usado, sem reinstalar todos os clientes. Veja [Problemas na IDE](/pt/guide/ide/troubleshooting/); para desktop, veja [Problemas no desktop](/pt/guide/desktop-app/troubleshooting/).

## O login não funciona

**5. Posso tratar o login com ChatGPT e o login com API key como equivalentes?**

As duas formas têm limites de cobrança e gestão diferentes. Confirme primeiro a identidade e o ponto de acesso atuais e depois confira a página da conta. Veja [Login e autenticação](/pt/guide/getting-started/sign-in-and-authentication/).

**6. Por que tenho conta, mas continuo sem acesso ao recurso desejado?**

Ter feito login não significa ter todas as permissões de acesso; confira também plano, espaço de trabalho, assento, função e políticas do administrador. Veja [Contas, planos e acesso](/pt/guide/getting-started/account-plans-and-access/).

**7. O login funcionou, mas parece outra conta. Onde devo olhar primeiro?**

Confira primeiro a conta ativa, o espaço de trabalho ou a API organization; não confunda o espaço pessoal e o de equipe associados ao mesmo e-mail. Veja [Login e autenticação](/pt/guide/getting-started/sign-in-and-authentication/).

**8. A API key funciona localmente, mas o Cloud não. É uma falha?**

Não necessariamente. A página de autenticação deste site informa que o Cloud exige login com ChatGPT; também é preciso conferir plano e permissões do espaço de trabalho. Os requisitos atuais são os da documentação oficial. Veja [Conta e acesso](/pt/guide/getting-started/account-plans-and-access/).

## A execução não avança

**9. O programa inicia, mas sempre diz que não encontra arquivos. Devo mudar o prompt primeiro?**

Confirme primeiro o diretório de trabalho real, os caminhos relativos e a existência dos arquivos de entrada; não deixe o Agent adivinhar o conteúdo ausente. Veja [Problemas na CLI](/pt/guide/cli/troubleshooting/).

**10. O que fazer quando uma tarefa longa fica mais lenta e esquece as condições anteriores?**

Organize objetivo, conclusões confirmadas e etapas restantes numa transferência curta e reduza a entrada da próxima rodada. Veja [Manter o contexto focado](/pt/guide/context/keep-context-focused/) e [Compactar o contexto](/pt/guide/context/compaction/).

**11. A tarefa Cloud está presa na preparação do ambiente. Onde investigar?**

Leia primeiro os logs da preparação do ambiente e distinga problemas de dependências, acesso ao repositório e execução. Veja [Problemas no Cloud](/pt/guide/web-and-cloud/troubleshooting/); não classifique imediatamente como falha do modelo.

**12. Uma opção de modelo não está disponível. Devo trocar de cliente?**

Confira primeiro o acesso da conta atual, o ponto de acesso e a documentação do modelo, sem deduzir suporte pelo nome. Veja [Escolha de modelo](/pt/guide/reference/model-selection/); as opções disponíveis são as indicadas pela documentação oficial e pela página da conta.

**13. Posso colocar uma tarefa interativa diretamente na CI?**

Defina primeiro entradas, escopo permitido, saídas e condições de falha; depois planeje permissões para execução sem supervisão. Veja [Modo não interativo](/pt/guide/cli/non-interactive-mode/); não transfira a conversa inteira sem adaptação.

## O resultado está incorreto

**14. Se o Codex disser “concluído”, significa que os testes passaram?**

Não. Confira comandos reais, estados de saída, saídas e diff; liste separadamente as verificações não executadas. Veja [Verificação e revisão humana](/pt/guide/foundations/verification-and-human-review/).

**15. Como recuperar arquivos que não deveriam ter sido alterados?**

Pare primeiro de ampliar as alterações, preserve o diff, separe o trabalho preexistente das mudanças desta execução e reverta de forma direcionada. Veja [Desfazer e recuperar](/pt/guide/getting-started/undo-and-recover/); não limpe todo o espaço de trabalho.

**16. O prompt é demasiado amplo. Há uma reformulação mínima?**

Troque “ajude-me a corrigir” por “leia os arquivos indicados, altere apenas o escopo indicado, valide com os comandos indicados e informe itens não verificados”. Veja [Estrutura de uma boa tarefa](/pt/prompts/task-anatomy/) e [Depuração de prompts](/pt/prompts/prompt-debugging/).

**17. O `AGENTS.md` não entrou em vigor. Ajuda colar o texto inteiro repetidamente?**

Confira primeiro diretório de inicialização, arquivos aplicáveis, regras de sobreposição e conflitos; após mudar instruções, valide a origem numa nova sessão. Veja [Escopo e precedência](/pt/guide/customization/agents-md/scope-and-precedence/).

**18. Por que o resultado mudou depois de migrar regras de outra ferramenta?**

O conteúdo das regras pode ser migrado, mas não se deve presumir equivalência no carregamento, nas permissões nem no estado das sessões. Veja [Migrar de outras ferramentas](/pt/guide/reference/migrate-from-other-tools/); migre primeiro uma regra e faça um teste de fumaça.

## As permissões bloqueiam a tarefa

**19. Aprovação e Sandbox são a mesma coisa?**

Não. A aprovação determina quando perguntar, enquanto o Sandbox limita a execução; ambiente e políticas da organização também contam. Veja [Permissões e aprovações](/pt/guide/foundations/permissions-and-approvals/) e [Sandbox e rede](/pt/guide/foundations/sandbox-and-network/).

**20. Escrever “permitir todas as ações” elimina os bloqueios?**

Instruções do projeto não substituem a configuração real de permissões nem removem restrições geridas. Veja [O que é AGENTS.md](/pt/guide/customization/agents-md/what-is-agents-md/).

**21. É anormal poder gravar arquivos, mas ter a rede negada?**

Acesso a arquivos e acesso à rede são limites distintos. Identifique primeiro qual etapa precisa da rede e o domínio de destino. Veja [Sandbox e rede](/pt/guide/foundations/sandbox-and-network/); no Cloud, consulte também [Acesso à internet](/pt/guide/web-and-cloud/internet-access/).

**22. As ferramentas MCP não aparecem. Dar permissões totais resolve?**

Investigue primeiro quatro camadas separadas: configuração, inicialização, autenticação e chamada de ferramentas. Conexões pelo Model Context Protocol (MCP) também dependem das permissões do serviço externo. Veja [Problemas de MCP](/pt/skills/mcp/debugging-mcp/).

## Uso e custos

**23. A assinatura do ChatGPT equivale a uma cota de API?**

Não trate as duas cobranças como uma reserva única de cota; confirme primeiro a forma de login e cobrança desta execução. Os benefícios específicos são os da página da conta. Veja [Contas, planos e acesso](/pt/guide/getting-started/account-plans-and-access/).

**24. Quanto custa por mês agora e quantas vezes posso usar?**

Esta página não fixa preços nem cotas; consulte [Escolha de plano e fontes de preços](/chatgpt-pricing/) e confira a [página oficial de preços atuais](https://learn.chatgpt.com/docs/pricing) e a sua página de conta.

**25. Reinstalar ajuda depois de atingir um limite de uso?**

Confira primeiro a identidade atual, o uso e a janela do limite; não trate falta de cota como falha de instalação. Veja [Conta e acesso](/pt/guide/getting-started/account-plans-and-access/); o horário de reposição é o indicado na conta.

**26. Como reduzir consumo sem resultado útil?**

Reduza a tarefa, confirme primeiro entradas e critérios de aceitação e depois escolha o modelo conforme a tarefa, sem prometer uma percentagem fixa de economia. Veja [Uso, tempo e escolha de modelo](/pt/guide/quality/usage-time-and-model-choice/).

## Dados e privacidade

**27. Executar localmente significa que todos os dados ficam na máquina?**

O local de execução não revela todo o fluxo de dados; confira também serviço do modelo, rede e ferramentas externas. Veja [Sandbox e rede](/pt/guide/foundations/sandbox-and-network/) e [Segurança da equipe](/pt/guide/team-enterprise/security/).

**28. Posso colar arquivos de login ou uma API key num chamado de suporte?**

Não envie nem cole credenciais. Remova os dados sensíveis dos logs, mantendo apenas o erro e a etapa. Veja [Segurança de credenciais em Login e autenticação](/pt/guide/getting-started/sign-in-and-authentication/).

**29. Os dados do projeto são usados para treinamento? Por quanto tempo são retidos?**

Não deduza pelo nome do cliente; confira forma de login, configurações de dados da conta e políticas da organização, conforme a documentação oficial e a página da conta. Veja a [documentação oficial de autenticação e políticas de dados](https://learn.chatgpt.com/docs/auth) e a [política de uso aceitável da equipe](/pt/guide/team-enterprise/governance/acceptable-use/).

**30. Depois de conectar um Plugin ou MCP, ainda preciso conferir o destino dos dados?**

Sim. Verifique origem da conexão, escopo de autorização e ações externas item a item; estar instalado não significa ter sido revisado. Veja [Riscos de Plugin e MCP](/pt/guide/team-enterprise/security/plugin-and-mcp-risk/).

## Como perguntar se o problema persistir

Exemplo mínimo: “A CLI mostra a ajuda, mas não encontra o arquivo de entrada. O diretório atual é uma cópia de exercício e o caminho relativo da entrada é `starter/input.md`.” No registro completo, acrescente versão do cliente, sistema, comando e logs sem dados sensíveis, resultados esperado e real e a única alteração já tentada.

Exemplo incorreto: “Está tudo quebrado, reinstale tudo.” Reformulação: “Preserve a configuração atual, identifique primeiro se a falha ocorre na instalação, na autenticação ou na execução; altere uma variável por vez e confira o resultado antes de continuar.”

Na verificação, confira o resultado real conforme a página temática, sem julgar pelo tom da resposta. Após uma falha, preserve as evidências originais, reverta tentativas ineficazes e volte ao [Índice de resolução de problemas](/pt/guide/reference/troubleshooting/) para escolher o próximo caminho.

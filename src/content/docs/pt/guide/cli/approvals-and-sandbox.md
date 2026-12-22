---
title: Aprovação e Sandbox
description: Estratégias de aprovação para shell, escrita em disco e pedidos de rede na CLI, e como o Sandbox limita o comportamento do Agent.
locale: pt
source_locale: zh-CN
source_revision: 'c5fe36a'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 60
legacyVerification: {"status": "verified", "products": "CLI", "basis": "A documentação de introdução à CLI no OpenAI Help Center continua a distinguir, por approval modes, leitura/escrita, execução de comandos e fronteiras de Sandbox/rede; esta página foca os conceitos de aprovação e Sandbox e as diferenças de risco entre cenários interativos e sem supervisão, sem tratar o texto concreto de botões ou nomes de modos como fatos fixos.", "checkedAt": "2026-11-19"}
---

Na CLI, o Agent pode **ler arquivos, escrever arquivos, correr shell e eventualmente ligar à rede** — Aprovação e Sandbox são a válvula de segurança entre si e a automação. Uma configuração inadequada provoca pop-ups frequentes no modo interativo, ou risco descontrolado em CI sem supervisão.

## Conteúdo desta página

- O que o pop-up de aprovação pergunta e como escolher
- Como o nível de Sandbox afeta arquivos e rede
- Como a equipe alinha a estratégia entre a CLI e o `AGENTS.md`

## O que aprovação e Sandbox controlam cada um

Pode lembrar assim:

- **Aprovação** pergunta: «este passo deve continuar?»
- **Sandbox** limita: «mesmo que continue, até onde pode chegar?»

Juntos, determinam se o uso da CLI fica mais conservador ou com fronteiras demasiado abertas.

Base conceptual: [Permissões e aprovações](/pt/guide/foundations/permissions-and-approvals/) · [Sandbox e rede](/pt/guide/foundations/sandbox-and-network/)

## Como entender a combinação padrão atual

A combinação Auto habitual é `workspace-write + on-request`: leitura, escrita e comandos locais comuns dentro do espaço de trabalho podem ser executados automaticamente; só ao sair do espaço de trabalho, acessar a rede ou acionar outra capacidade restrita é que se pede aprovação conforme a política. Políticas gerenciadas pela organização, projetos não confiáveis e o modo que você escolher explicitamente podem ser mais rigorosos.

| preset / combinação | Leitura, escrita e comandos comuns no espaço de trabalho | Ações restritas: fora do espaço de trabalho, rede etc. |
|---|---|---|
| Auto (em geral `workspace-write + on-request`) | Normalmente executados automaticamente | Pede aprovação ou recusa conforme a política |
| Read-only | Ações só de leitura podem ser executadas; a escrita é bloqueada | Pede permissões mais amplas ou recusa |
| Full access | Fronteiras de arquivos, comandos e rede muito afrouxadas | Em geral já não depende de aprovação passo a passo; use só em ambiente confiável |
| Configuração gerenciada pela organização | Prevalecem as definições do administrador, que podem ser mais rigorosas que as acima | O usuário não pode contornar o piso da organização |

As opções do pop-up de aprovação e o período em que valem mudam com a versão, as regras e a política da organização. **Não escolha permitir de forma permanente um comando que não compreende nem um prefixo amplo demais.** Ações já permitidas dentro do sandbox atual normalmente não geram outro pop-up; por isso, «não apareceu pop-up» não significa «não há efeitos colaterais».

## Níveis de Sandbox (conceito)

| Intenção do nível | Adequado a |
|---|---|
| `read-only` | Revisar código não confiável, inspeção só de leitura |
| `workspace-write` | Repositórios de desenvolvimento do dia a dia; a escrita fica limitada ao espaço de trabalho |
| Full access / danger-full-access | Apenas ambientes confiáveis e tarefas que o exijam claramente, em conformidade com a política da empresa |

O Sandbox pode limitar:

- Alcance dos diretórios graváveis
- Se é permitido acessar outros projetos em `$HOME`
- Capacidades de subprocessos e rede

Entradas de configuração: [Configuração da CLI](/pt/guide/cli/configuration/) · Matriz: [Matriz de permissões](/pt/guide/reference/permission-matrix/)

## Interativo vs não interativo

| Modo | Características da aprovação |
|---|---|
| Interativo `codex` | Pessoa presente; pode julgar caso a caso |
| Não interativo `exec` | Sem si presente; precisa de apertar o Sandbox de antemão + Prompt fixo |

Leitura obrigatória em CI: [Modo não interativo](/pt/guide/cli/non-interactive-mode/) · [Padrões de aprovação humana](/pt/cases/workflows/human-approval-patterns/)

Princípios recomendados para CI:

- Só leitura ou caminhos de escrita limitados
- Proibir `curl` arbitrário a carregar conteúdo do repositório
- Falha = saída diferente de zero; manter registros

## Relação com regras allow/deny

As Rules, experimentais, permitem controlar em [Regras de permitir e negar](/pt/guide/customization/rules/allow-and-deny-patterns/) se um comando que sai do sandbox fica em allow, prompt ou forbidden. As Rules não respondem por todas as permissões de caminhos, rede ou MCP, nem substituem o sandbox.

## Erros comuns

- Na máquina local, «aprovar automaticamente todo o shell» e depois tratar repositórios de clientes
- Aprovar por engano comandos como `sudo`, apagar bases de dados ou alterar `~/.ssh`
- CI a usar a mesma configuração afrouxada da máquina de desenvolvimento
- Achar que o Sandbox substitui a revisão de código — evita operações erradas, não injeção de prompt malicioso

## Mal-entendidos frequentes

### Muitos pop-ups não significam necessariamente definição errada

Se está a aprender a CLI, mais aprovações costumam ser mais seguras: obrigam a perceber o que cada passo faz.

O que realmente deve preocupar é começar a aprovar sem ler o conteúdo — não o fato de perguntar muito.

### Afrouxar uma vez não significa que daí em diante é seguro

Há quem, por comodidade na primeira vez, afrouxe muito as regras e depois reutilize o mesmo conjunto noutros repositórios e tarefas.

O problema: a fronteira de segurança deve seguir o risco da tarefa; não deve assumir que «desta vez também está bem» só porque da última vez foi conveniente.

## Lista de aceitação

- [ ] Consegue explicar o que o último pedido de aprovação fazia
- [ ] Sabe onde alterar o nível de Sandbox e reiniciar a sessão
- [ ] A documentação da equipe indica: que comandos são proibidos e quais podem passar automaticamente de forma previsível

No início, manter aprovação e Sandbox da CLI mais conservadores costuma ser mais estável. Quando souber de verdade o que está a abrir, afrouxe pouco a pouco.

## Fontes de referência
- [OpenAI: Sandboxing](https://learn.chatgpt.com/docs/sandboxing)
- [OpenAI: Agent approvals & security](https://learn.chatgpt.com/docs/agent-approvals-security)

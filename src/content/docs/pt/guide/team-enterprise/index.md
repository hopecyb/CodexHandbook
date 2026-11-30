---
legacyVerification:
  status: "verified"
  products: "Versão para organizações / recursos de equipe (conforme o plano)"
  basis: "A central de ajuda atual da OpenAI e a documentação de Plugins/aplicativos continuam a destacar que a adoção de Codex/ChatGPT em equipe exige recursos de governança, como acesso por função, ativação de Plugins, aprovação de ações, limites de dados e responsabilidade pela auditoria. Esta página serve apenas como navegação do capítulo de equipes e empresas, com foco no modelo de governança e na ordem de leitura, sem depender de caminhos específicos no painel administrativo."
  checkedAt: "2026-07-26"
title: Equipes e empresas
description: Adoção, padrões, administração e governança de segurança para ampliar o uso do Codex sem perder o controle.
sidebar:
  order: 70
locale: pt
source_locale: zh-CN
source_revision: '62b8606'
translation_status: draft
translated_at: 2026-11-30
---

O capítulo **Equipes e empresas** destina-se a responsáveis de engenharia e equipes de plataforma e segurança. O foco é passar do uso individual do Codex a um uso em equipe que possa ser gerido, auditado e revisto. Em conjunto com o [percurso de aprendizagem · Equipes](/pt/guide/learning-paths/team/), este capítulo aprofunda a governança e a adoção prática.

Se ainda usa o Codex individualmente ou está a conhecer as funções básicas, pode deixar este capítulo para depois. Aqui discutimos sobretudo como organizar limites, processos e responsabilidades quando muitas pessoas usam a ferramenta em conjunto.

As principais questões são:

- Quem pode usar
- Até onde pode atuar
- Como rastrear problemas
- Como aprovar extensões de alto risco

![Ilustração: uma equipe e vários Agents colaboram em torno de regras compartilhadas, com barreiras de proteção ao redor e uma pessoa assinando a aprovação na mesa de revisão](/illustrations/pt/team-guardrails.webp)

## Conteúdo deste capítulo

- [Manutenção de instruções compartilhadas e Skills](/pt/guide/team-enterprise/shared-instructions-maintenance/): revisão, versões, descontinuação, retirada e inspeção trimestral.
- [Limites de custo e uso](/pt/guide/team-enterprise/cost-and-usage-guardrails/): orçamento por tarefa, condições de parada e relatório semanal da equipe.

- Percurso do piloto em uma pequena equipe à adoção na organização
- Segurança, conformidade e riscos de extensões (Plugin/MCP)
- Referências cruzadas a outros capítulos deste manual

## Para quem é indicado

| Função | Leitura inicial recomendada |
|---|---|
| EM / responsável | [Modelo de ameaças](/pt/guide/team-enterprise/security/threat-model/) · [Uso aceitável](/pt/guide/team-enterprise/governance/acceptable-use/) |
| Engenharia de plataforma | [Regras de equipe](/pt/guide/customization/rules/team-rules/) · [Hooks](/pt/skills/hooks/hooks-overview/) |
| Segurança | [Riscos de Plugin e MCP](/pt/guide/team-enterprise/security/plugin-and-mcp-risk/) · [Injeção de Prompt](/pt/guide/team-enterprise/security/prompt-injection/) |

## Modelo de governança (conceitual)

```text
Políticas (geridas pela organização, AUP)
    ↓
Padrões (AGENTS.md, lista de extensões aprovadas)
    ↓
Execução (regras, Sandbox, Hooks, CI)
    ↓
Observação (auditoria, métricas, retrospectivas)
```

## Navegação do capítulo (primeiros passos)

| Tema | Página |
|---|---|
| Segurança | [Modelo de ameaças](/pt/guide/team-enterprise/security/threat-model/) · [Riscos de Plugin/MCP](/pt/guide/team-enterprise/security/plugin-and-mcp-risk/) · [Injeção de Prompt](/pt/guide/team-enterprise/security/prompt-injection/) |
| Governança | [Política de uso aceitável](/pt/guide/team-enterprise/governance/acceptable-use/) |

O roteiro acrescentará tópicos como adoption, administration e deployment-patterns; veja [chapter-outline](https://github.com/hopecyb/CodexHandbook/blob/main/docs/planning/chapter-outline.md) (documento de planejamento do repositório).

## Relação com a personalização

- Camada gerida pela organização em [Prioridade do AGENTS.md](/pt/guide/customization/agents-md/scope-and-precedence/)
- [Políticas de regras de equipe](/pt/guide/customization/rules/team-rules/)

## Erros comuns

- Comprar apenas licenças, sem formação nem padrões
- Tratar permissões mais amplas do Sandbox individual como padrão da organização
- Aprovar todos os Plugins da comunidade sem uma lista de controle

## Lista de verificação para aceitação

- [ ] Existe uma AUP escrita ou política equivalente
- [ ] Extensões de alto risco têm um processo de aprovação
- [ ] Os contatos para incidentes estão definidos (segurança/plataforma)

## Equívocos comuns

### 1. Uso sozinho; preciso ler este capítulo agora?

Não é necessário aprofundar a leitura já.  
Mas vale saber que, quando o Codex passa de ferramenta individual a sistema de equipe, as questões vão além de como escrever Prompts.

### 2. Por que se fala tanto de auditoria, governança e políticas?

Em equipe, o risco maior é que os limites fiquem cada vez menos claros quando muitas pessoas usam a ferramenta juntas por muito tempo.

### 3. Quero apenas entender os conceitos; por onde começo?

Pode começar por:

- [Riscos de Plugin e MCP](/pt/guide/team-enterprise/security/plugin-and-mcp-risk/)
- [Política de uso aceitável](/pt/guide/team-enterprise/governance/acceptable-use/)

Se a sua prioridade é começar a usar individualmente, deixe este capítulo para depois; volte quando iniciar a adoção em equipe, a gestão de permissões ou o controle de riscos.

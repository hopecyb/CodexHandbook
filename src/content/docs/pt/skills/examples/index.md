---
legacyVerification:
  status: "verified"
  products: "App / CLI / IDE / Cloud"
  basis: "Esta página reúne exemplos de escrita, revisão, pesquisa e automação que correspondem a tipos comuns de workflow atualmente suportados pelo Codex/Skills."
  checkedAt: "2026-07-26"
title: Exemplos de Skills
description: Exemplos de escrita, revisão, pesquisa, automação, planejamento de atualizações, notas de versão, inspeção de segurança e sincronização de traduções.
locale: pt
source_locale: zh-CN
source_revision: 'f706ad4'
translation_status: draft
translated_at: 2026-11-30
---

Confira primeiro o estado dos materiais e depois escolha um exemplo. Os pacotes completos oferecem entradas, referências e scripts de verificação; os esqueletos exigem que você acrescente recursos e faça verificações reais, e não devem ser tratados como workflows já verificados.

| Exemplo | Estado dos materiais | Escopo verificado |
|---|---|---|
| [Skill de escrita](/pt/skills/examples/writing-skill/) | Pacote completo source-backed-writer para download | Oito testes de regressão estrutural passaram; fatos e estilo foram conferidos pelo autor, sem teste da qualidade do modelo |
| [Skill de revisão](/pt/skills/examples/review-skill/) | Pacote completo scoped-review para download | Sete testes de regressão do escopo do diff passaram; roteamento do modelo e taxa de detecção não testados |
| [Skill de pesquisa](/pt/skills/examples/research-skill/) | Pacote completo evidence-research para download | Oito testes de regressão da estrutura de fontes e evidências passaram; qualidade da pesquisa do modelo não testada |
| [Skill de automação](/pt/skills/examples/automation-skill/) | Pacote completo quiet-link-monitor para download | Oito testes de estado passaram; agendamento e entrega reais não testados |
| [Plano de atualização de dependências](/pt/skills/examples/dependency-upgrade-planner/) | Pacote de materiais-fonte dependency-upgrade-planner | Oito testes de regressão do plano somente de leitura passaram; instalação real e compatibilidade não testadas |
| [Rascunho de notas de versão](/pt/skills/examples/release-notes-drafter/) | Pacote de materiais-fonte release-notes-drafter | Oito testes de regressão de agrupamento e limites passaram; fatos do texto e publicação real não testados |
| [Inspeção leve de segurança](/pt/skills/examples/security-review-lite/) | Pacote de materiais-fonte security-review-lite | Oito testes de regressão de regras estáticas passaram; não é uma auditoria de segurança completa, e a taxa de detecção não foi testada |
| [Relatório de divergências na tradução](/pt/skills/examples/doc-translation-sync/) | Pacote de materiais-fonte doc-translation-sync | Oito testes de regressão de divergências estruturais passaram; qualidade semântica da tradução não testada |

Página relacionada: [criar o primeiro Skill](/pt/skills/create-your-first-skill/).

Use o [método de avaliação de workflows](/pt/guide/quality/workflow-evaluation/) para registrar separadamente acionamento, limites, formato, qualidade e tempo; a aprovação dos scripts de exemplo não equivale à taxa global de sucesso do modelo.

---
caseCategory: development
casePreparation: own-input
directoryOrder: 70
contentType: case
outputs: [markdown]
legacyVerification:
  status: "verified"
  products: "App / CLI / IDE / Cloud"
  basis: "Os use cases atuais do Codex em OpenAI Developers ainda incluem “Review GitHub pull requests”, com ênfase em captar regressões e problemas potenciais antes da revisão humana; o exemplo desta página exige apenas revisão estruturada do diff, saída P0/P1 e caminhos de arquivo, sem depender de UI ou comandos fixos."
  checkedAt: "2026-07-26"
title: Revisar um PR
description: Use o Codex para uma revisão estruturada do diff antes de fundir.
locale: pt
source_locale: zh-CN
source_revision: '632adcb'
translation_status: reviewed
translated_at: 2026-07-28
reviewed_at: "2026-11-30"
---


## Metadados

| Campo | Conteúdo |
|---|---|
| Público | Desenvolvedores / equipes |
| Cliente | CLI / IDE / Cloud |
| Tempo estimado | 20–40 minutos |

## 1. Objetivo e contexto

**Objetivo:** Antes de fundir, detectar alargamento de escopo, riscos de segurança e lacunas de testes.

**Critérios de sucesso:** A saída da revisão é rastreável a ficheiros/linhas concretas; P0 tratados ou a fusão bloqueada.

## 2. Prompt recomendado

```text
Confirme primeiro a branch de destino real deste PR. Revise apenas os commits entre o ancestral comum da branch de destino com a branch atual e HEAD. Exclua alterações locais sem commit e não edite o código:
1. Sai do escopo do issue?
2. Há riscos de segurança evidentes (segredos, injeção, permissões)?
3. Faltam testes ou documentação?
Produza uma checklist, marque P0/P1 e inclua caminhos de arquivo.
```

## 3. Consolidação na equipe

- Depois de instalar o [Skill de revisão do manual](/pt/skills/examples/review-skill/), invoque `$scoped-review` explicitamente e indique a branch de destino do PR. Use `main` apenas se ela for o destino real.
- Integração CI em [automatização de revisão de código](/pt/guide/developer-platform/ci-cd/code-review-automation/)

## 4. Relacionado

- [Modelo de revisão](/pt/prompts/templates/review/)
- [Revisão antes de fundir](/pt/cases/workflows/review-before-merge/)

---
title: Corrigir um Bug — por onde começar
description: Escolha o ponto de entrada para diagnóstico, reprodução ou revisão antes da integração; o caso completo é mantido na página de correção de Bug com verificação.
contentType: case
editorialStatus: review
verification:
  kind: editorial
  checkedAt: "2026-11-30"
  summary: A página foi reduzida a um ponto de navegação e o caminho do caso de referência foi conferido; não duplica materiais executáveis nem afirma ter verificado novamente esse caso.
locale: pt
source_locale: zh-CN
source_revision: '677624e'
translation_status: draft
translated_at: 2026-11-30
---

Esta é uma página de entrada breve. **O caso completo de referência está em [corrigir um Bug com verificação](/pt/cases/use-cases/software-development/fix-a-bug-with-verification/)**: briefing, código inicial, prompts por etapa, testes vermelhos e verdes e recuperação de falhas são mantidos ali. Esta página não repete os passos nem os números dos testes.

## Escolha o ponto de entrada conforme a situação atual

| Sua situação atual | Próximo passo |
|---|---|
| Sabe apenas que “o resultado está errado”, sem reprodução estável | [Diagnosticar antes de corrigir](/pt/cases/workflows/diagnose-before-fixing/) |
| Já consegue reproduzir e vai localizar e corrigir | [Corrigir um Bug com verificação — caso completo de referência](/pt/cases/use-cases/software-development/fix-a-bug-with-verification/) |
| Não conhece o módulo envolvido | [Entender uma base de código](/pt/cases/understand-a-codebase/) |
| Os testes falham ocasionalmente, com resultados instáveis | [Executar testes](/pt/guide/quality/run-tests/) |
| A correção está pronta para integração | [Revisar um PR](/pt/cases/review-a-pr/) |

No caso completo, preserve o original e use a mesma cópia de trabalho para reproduzir a falha, aplicar a correção mínima e verificar a recuperação. Sem reproduzir o teste vermelho, confira primeiro a entrada e os testes; um único resultado verde não é evidência de correção.

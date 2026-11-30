---
title: "Corregir un Bug:por dónde empezar"
description: "Elige entre diagnóstico, reproducción o revisión antes de integrar; el caso completo se mantiene en la página de corrección de Bugs con verificación."
contentType: case
editorialStatus: review
verification:
  kind: editorial
  checkedAt: "2026-11-30"
  summary: "La página se ha reducido a un punto de navegación y se ha comprobado la ruta del caso de referencia; aquí no se duplican materiales ejecutables ni se afirma haber verificado de nuevo ese caso."
locale: es
source_locale: zh-CN
source_revision: '677624e'
translation_status: draft
translated_at: 2026-11-30
---

Esta página es una entrada breve. **El caso completo de referencia está en [corregir un Bug con verificación](/es/cases/use-cases/software-development/fix-a-bug-with-verification/)**: allí se mantienen el encargo, el código inicial, los prompts por etapas, las pruebas que fallan y pasan, y la recuperación ante fallos. Aquí no se repiten los pasos ni las cifras de pruebas.

## Elige una entrada según tu situación

| Situación actual | Siguiente paso |
|---|---|
| Solo sabes que «el resultado es incorrecto», sin una reproducción estable | [Diagnosticar antes de corregir](/es/cases/workflows/diagnose-before-fixing/) |
| Ya puedes reproducirlo y vas a localizarlo y corregirlo | [Corregir un Bug con verificación:caso completo de referencia](/es/cases/use-cases/software-development/fix-a-bug-with-verification/) |
| No conoces el módulo afectado | [Entender una base de código](/es/cases/understand-a-codebase/) |
| Las pruebas fallan de forma intermitente y los resultados no son estables | [Ejecutar pruebas](/es/guide/quality/run-tests/) |
| Ya has corregido el fallo y vas a integrar el cambio | [Revisar un PR](/es/cases/review-a-pr/) |

En el caso completo, conserva el original y usa una misma copia de trabajo para reproducir el fallo, aplicar la corrección mínima y verificar la recuperación. Si no has reproducido una prueba fallida, comprueba primero la entrada y las pruebas; una ejecución que pasa no demuestra por sí sola una corrección.

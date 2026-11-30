---
legacyVerification:
  status: "verified"
  products: "App / CLI / IDE / Cloud"
  basis: "Esta página reúne ejemplos; los de escritura, revisión, investigación y automatización corresponden a tipos habituales de workflow que Codex/Skills admite actualmente."
  checkedAt: "2026-07-26"
title: Ejemplos de Skill
description: Ejemplos de escritura, revisión, investigación, automatización, planificación de actualizaciones, notas de versión, revisión de seguridad y sincronización de traducciones.
locale: es
source_locale: zh-CN
source_revision: 'f706ad4'
translation_status: draft
translated_at: 2026-11-30
---

Comprueba primero el estado de los materiales y después elige un ejemplo. Los paquetes completos ofrecen entradas, referencias y scripts de verificación; los esqueletos requieren que añadas recursos y comprobaciones reales, y no deben tratarse directamente como workflows verificados.

| Ejemplo | Estado de los materiales | Alcance comprobado |
|---|---|---|
| [Skill de escritura](/es/skills/examples/writing-skill/) | Paquete completo descargable source-backed-writer | Pasaron ocho pruebas de regresión estructural; el autor comprobó hechos y estilo, pero no se midió la calidad del modelo |
| [Skill de revisión](/es/skills/examples/review-skill/) | Paquete completo descargable scoped-review | Pasaron siete pruebas de regresión del alcance del diff; no se midieron el enrutamiento del modelo ni la tasa de detección |
| [Skill de investigación](/es/skills/examples/research-skill/) | Paquete completo descargable evidence-research | Pasaron ocho pruebas de regresión de la estructura de fuentes y evidencias; no se midió la calidad de investigación del modelo |
| [Skill de automatización](/es/skills/examples/automation-skill/) | Paquete completo descargable quiet-link-monitor | Pasaron ocho pruebas de estado; no se probaron la programación ni la entrega reales |
| [Plan de actualización de dependencias](/es/skills/examples/dependency-upgrade-planner/) | Paquete de materiales fuente dependency-upgrade-planner | Pasaron ocho pruebas de regresión de planificación de solo lectura; no se probaron la instalación real ni la compatibilidad |
| [Borrador de notas de versión](/es/skills/examples/release-notes-drafter/) | Paquete de materiales fuente release-notes-drafter | Pasaron ocho pruebas de regresión de agrupación y límites; no se comprobaron los hechos del texto ni una publicación real |
| [Revisión ligera de seguridad](/es/skills/examples/security-review-lite/) | Paquete de materiales fuente security-review-lite | Pasaron ocho pruebas de regresión de reglas estáticas; no es una auditoría de seguridad completa y no se midió la tasa de detección |
| [Informe de divergencias de traducción](/es/skills/examples/doc-translation-sync/) | Paquete de materiales fuente doc-translation-sync | Pasaron ocho pruebas de regresión de divergencias estructurales; no se midió la calidad semántica de las traducciones |

Página relacionada: [Crear tu primer Skill](/es/skills/create-your-first-skill/).

Usa el [método de evaluación de workflows](/es/guide/quality/workflow-evaluation/) para registrar por separado activación, límites, formato, calidad y tiempo; que los scripts de ejemplo pasen no equivale a la tasa global de éxito del modelo.

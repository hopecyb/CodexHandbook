---
prev: false
next:
  link: /es/prompts/basics/
  label: Fundamentos de los prompts
title: Prompts
description: Aprende a formular con claridad la tarea, el contexto, las entradas, las restricciones y los criterios de aceptación.
locale: es
source_locale: zh-CN
source_revision: '7cf021d'
translation_status: reviewed
translated_at: 2026-09-20
reviewed_at: "2026-11-30"
---

La sección de prompts explica cómo expresar una tarea para que Codex conozca el objetivo, el contexto, los límites y los criterios de finalización. Un buen prompt también permite señalar incertidumbres durante la ejecución, pedir confirmación cuando sea necesaria y entregar un resultado comprobable.

![Ilustración: cuatro piezas de puzle —objetivo, contexto, límites y criterio de finalización— forman una tarjeta de tarea completa para el agente](/illustrations/es/task-brief.webp)

## Orden recomendado

1. [Fundamentos de prompts](/es/prompts/basics/)
2. [Cuándo ejecutar directamente y cuándo planificar primero](/es/prompts/ask-for-a-plan/)
3. [Anatomía de una tarea](/es/prompts/task-anatomy/)
4. [Objetivos y contexto](/es/prompts/goals-and-context/)
5. [Restricciones y límites](/es/prompts/constraints-and-boundaries/)
6. [Definir criterios de finalización](/es/prompts/define-done/)
7. [Prompts con imágenes](/es/prompts/prompting-with-images/)
8. [Prompts para tareas largas](/es/prompts/long-running-tasks/)
9. [Depuración de prompts](/es/prompts/prompt-debugging/)
10. [Antipatrones](/es/prompts/anti-patterns/)
11. Usa las [plantillas de prompts](/es/prompts/templates/) para tareas habituales

## Comparación con entradas fijas

La [comparación de prompts para tres tareas](/es/prompts/comparison-lab/) ofrece entradas fijas A/B y criterios comunes para un informe semanal, un artículo y una corrección de código. Cada par se ejecutó dos veces por tarea: 12 ejecuciones en total. Consulta los [tiempos registrados](/downloads/prompt-comparison-results/runs.json) y la [revisión por criterio](/downloads/prompt-comparison-results/review.md). La muestra es pequeña y la evaluación no fue ciega; no demuestra que un prompt sea mejor o más rápido en general.

## Recursos reutilizables

- [Biblioteca de plantillas de prompts](/es/prompts/templates/): parte del tipo de tarea y sustituye las variables.
- [Lista de estructura de tareas](/es/prompts/task-anatomy/): comprueba objetivo, contexto, entradas, restricciones y criterios de finalización.
- [Método para depurar prompts](/es/prompts/prompt-debugging/): cuando el resultado sea inestable, identifica si falla el objetivo, el contexto o los límites.

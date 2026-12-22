---
legacyVerification:
  status: "verified"
  products: "App / CLI / IDE / Cloud"
  basis: "Esta página solo describe cómo dividir tareas largas y el traspaso; se han revisado enlaces y ejemplos de fases, y el cuerpo no depende de hechos volátiles del producto."
  checkedAt: "2026-07-26"
title: Prompts para tareas largas
description: Dividir en fases, puntos de control e información de traspaso.
locale: es
source_locale: zh-CN
source_revision: 'bfcc6ef'
translation_status: draft
translated_at: '2026-12-22'
---

Las formas habituales de fallar en tareas largas:

- hacer demasiado de un golpe
- sin puntos de control intermedios
- el hilo se alarga y las restricciones anteriores empiezan a chocar

Lo importante no es alargar el prompt, sino dividir la tarea en una cadena de fases pequeñas con puntos de control.

Divide la tarea larga en fases; cada una con aceptación:

```text
Fase 1: solo investigar y listar opciones (sin cambiar código)
Fase 2: implementar el cambio mínimo
Fase 3: añadir tests y ejecutar……
Al final de cada fase, para y espera mi confirmación.
```

![Ilustración: un largo camino sinuoso con banderas de control; un asistente con mochila avanza y una persona en un punto de control orienta la dirección](/illustrations/es/long-running-tasks.webp)

## Por qué las tareas largas se desvían con facilidad

Suelen mezclar varios tipos de trabajo:

- entender el problema
- diseñar la solución
- implementar cambios
- ejecutar verificación
- escribir el traspaso

Si todo se mezcla en un solo «hazlo de una vez», cuando algo se desvía es más difícil saber si el problema estuvo en la comprensión, el diseño, la implementación o la verificación. Aquí se subraya la posibilidad de localizar el fallo; no afirmamos haber medido un cambio uniforme en la tasa de fallos.

## Malentendidos habituales

### 1. Una tarea larga no es solo una corta más detallada

Necesita **gestión por fases**, no solo más contexto.

### 2. Listar las fases no basta

Cada fase debería tener una salida clara, por ejemplo:

- solo propuesta, sin código
- solo implementación mínima
- solo tests y verificación

### 3. Insistir en un solo hilo hasta el final no siempre es mejor

Cuando la tarea es muy larga, preparar un traspaso, resumir y continuar en un hilo nuevo suele ser más claro.

## Un enfoque de fases suficiente

Ante una tarea larga, empieza por estas 4:

1. Investigación: entender el problema, sin actuar
2. Plan: pasos, riesgos, verificación
3. Ejecución: cambio mínimo
4. Verificación: checks, conclusión, preparar el traspaso

## Una redacción más práctica

```text
Fase 1: investiga y lista opciones; no cambies código; espera mi confirmación
Fase 2: solo el cambio mínimo; al terminar, informa el impacto
Fase 3: añade verificación y ejecuta los checks relevantes
Fase 4: resume cambios, riesgos y siguientes pasos
```

Lo más adecuado es poder parar a comprobar en cada tramo, no terminarlo de un golpe.

Complementos: [Progreso y reorientación](/es/guide/agent-work/progress-and-steering/) · [Traspaso y reanudación](/es/guide/agent-work/handoff-and-resume/)

---
legacyVerification:
  status: "verified"
  products: "App / CLI / IDE / Cloud"
  basis: "Esta página solo explica el posicionamiento básico de Codex, las tareas adecuadas y la forma de colaborar; se revisaron enlaces internos y formulaciones conceptuales, y el cuerpo no conserva valores predeterminados detallados o variables del producto."
  checkedAt: "2026-07-26"
title: Qué es Codex
description: Explica en lenguaje sencillo qué puede y qué no puede hacer Codex, y cuáles son sus entradas principales.
locale: es
source_locale: zh-CN
source_revision: 'fd73011'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 2
---

Codex es un **Agent de programación y trabajo con IA** de OpenAI. Le das un objetivo; combina archivos del proyecto, herramientas y tu aprobación para leer, editar, ejecutar comandos y generar resultados, y luego te entrega el proceso y los cambios para que los revises.

Se parece más a un colega digital que usa herramientas. Tú defines el objetivo, los límites y los criterios de aceptación; él investiga, edita archivos y ejecuta pasos, pero la decisión final es tuya.

La documentación oficial del producto es [OpenAI Codex](https://developers.openai.com/codex). Este manual es una guía comunitaria de código abierto para aprender de forma sistemática y poner manos a la obra; no sustituye la documentación oficial.

![Ilustración: entregas a Codex una tarjeta de tarea y este avanza por el portátil, los documentos y la terminal marcando cada paso](/illustrations/es/what-is-codex.webp)

## En qué se diferencia de un chat de IA normal

Al ver Codex por primera vez, mucha gente lo entiende como «un chat de IA un poco más potente». La diferencia principal está en la capacidad de ejecutar.

| Lo que usas a diario | Cómo pensarlo |
|---|---|
| Chatbot normal | Da consejos, explica conceptos, escribe un texto |
| Codex | Además de responder, puede **leer archivos, editarlos, ejecutar comandos y generar artefactos** |

Las herramientas de chat se quedan sobre todo en la respuesta; Codex, dentro de lo que autorices, actúa de verdad.

## Qué tareas conviene delegarle

Si una tarea, además de «hablar», necesita leer material, cambiar cosas, ejecutar pasos y producir un resultado, encaja bien con Codex.

Si solo preguntas un concepto, pides una idea suelta o un consejo genérico, un chat de IA normal también sirve.

<span id="choose-human-script-or-codex"></span>

## ¿Se lo das a Codex, escribes un script o lo haces tú?

Imagina que mañana sale el aviso de un evento. Cambiar la fecha de miércoles a jueves, encontrar identificadores duplicados en la lista de inscripción y convertir diez entrevistas en una presentación parecen todos «tratar texto», pero lo que merece delegarse es distinto.

<figure class="workshop-illustration">
  <img src="/illustrations/en/choose-human-script-or-codex.webp" srcset="/illustrations/en/choose-human-script-or-codex-560.webp 560w, /illustrations/en/choose-human-script-or-codex.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Tres puestos de trabajo: escribir a mano en una hoja, estampar con una plantilla fija y montar materiales distintos en un borrador." loading="lazy" decoding="async">
  <figcaption>Un cambio pequeño puedes hacerlo tú, una regla repetida encaja en un script y un borrador que exige criterio vuelve a una persona para revisarlo.</figcaption>
</figure>

| Pregúntate en orden | Si la respuesta es «sí» | Cómo validar |
|---|---|---|
| ① ¿Un error tendría efecto externo, o no hay forma fiable de saber si está bien? | **Decide una persona.** Codex puede extraer pruebas o redactar un borrador, pero no fija fechas, promete ni envía avisos por ti. | El responsable comprueba el texto original y los destinatarios; si no puede verificarse, deja la duda abierta y no publiques. |
| ② ¿La regla está clara y se usará repetidamente? | **Conviértela en script.** Por ejemplo, buscar duplicados a diario por número de inscripción; Codex puede ayudar a escribirlo, sin volver a adivinar la regla cada día. | Prepara dos números iguales, uno distinto y uno vacío, y compara con lo esperado escrito de antemano; primero genera la lista sobre una copia. |
| ③ ¿La regla es difícil de enumerar, pero puedes señalar qué cuenta como prueba y deshacer el cambio? | **Que Codex haga un borrador revisable.** Por ejemplo, tres ideas de diez entrevistas, cada una con su número de párrafo. | Abre tú esos párrafos, comprueba que se respeta el sentido y que no falta ningún contraejemplo; conserva los originales. |
| ④ ¿Ninguna de las anteriores, o explicar y revisar cuesta más que hacerlo? | **Hazlo tú.** Cambiar una fecha confirmada no justifica automatizar. | Previsualiza esa línea antes de publicar y contrástala con el calendario o la programación. |

**Un mismo entregable también puede dividirse.** Un script deduplica los inscritos por número; Codex redacta un párrafo con el resultado y señala los números vacíos; el responsable decide si cuentan y después si se envía. Así se separa «si puede verificarse» de «quién tiene autoridad para decidir»: aunque la cifra sea correcta, no autoriza a enviar un aviso en nombre de nadie.

Para la parte de Codex puedes escribir:

```text
Usando solo el resumen de inscripciones y los extractos de entrevistas, redacta una presentación del evento. Indica la fila de la tabla en cada cifra y el número de párrafo en cada afirmación.
Si hay identificadores vacíos o materiales contradictorios, anótalos en «Por confirmar» y no decidas por mí. Guarda el borrador aparte, sin sobrescribir los originales y sin enviar nada.
```

## En qué cosas puedes usarlo

Aunque no seas programador, puedes pensarlo así:

- **Leer y organizar material**: resumir documentos, actas, capturas, tablas
- **Escribir y editar contenido**: pulir artículos, completar índices, mejorar documentación
- **Hacer proyectos pequeños**: montar una página, cambiar una configuración, completar una plantilla
- **Investigar y corregir problemas**: localizar dónde falla y qué mirar después
- **Automatizar trabajo repetitivo**: dejar que ejecute primero un flujo fijo

Si sabes programar, puedes integrarlo en tu flujo de desarrollo; si no, puedes usarlo como un asistente que ejecuta pasos.

## Qué puede hacer

- **Comprender**: resumir información de repositorios, documentos, tablas y capturas
- **Crear y modificar**: escribir textos, editar código, generar páginas y configuraciones
- **Ejecutar**: con tu autorización, correr comandos de terminal, buscar y navegar
- **Colaborar**: continuar tareas entre App, CLI, IDE, Cloud y otras entradas
- **Ampliar**: conectar flujos repetibles y sistemas externos con Skills, Plugins, MCP, Hooks, etc. (capítulos avanzados más adelante)

## Qué no puede hacer (importante)

- No sustituye tu responsabilidad final sobre hechos, seguridad y decisiones de negocio
- No garantiza que la primera generación sea correcta; el resultado debe ser verificable
- No puede eludir los límites del sandbox, la red ni las políticas de la organización sin autorización
- No debe usarse como «pipeline de publicación automática sin aceptación»

## Criterio básico al usarlo

Trátalo como asistente; no le pases también la responsabilidad.

Puede hacer, investigar y editar primero, pero al final confirma tú:

- si cambió lo correcto
- si entendió mal tu objetivo
- si los hechos que da son fiables
- si los cambios pueden traer efectos secundarios

## Flujo habitual

El flujo suele ser así:

1. Tú planteas un objetivo
2. Él responde o propone un plan
3. Si hay que editar archivos o ejecutar comandos, puede pedirte aprobación
4. Al terminar, te dice qué cambió
5. Tú compruebas si el resultado cumple lo esperado

Un ejemplo completo de este flujo está en [Ejecuta tu primera tarea](/es/guide/getting-started/run-your-first-task/).

## Entradas principales

| Entrada | Encaja bien cuando |
|---|---|
| App de escritorio | Por defecto para principiantes; proyectos, tareas y revisión de diffs visuales |
| CLI | Usuarios de terminal, scripts y automatización |
| Extensión IDE | Trabajar en el editor con archivos abiertos y selección |
| Web / Cloud | Conectar repositorios, entornos cloud y tareas largas |
| Móvil y remoto | Supervisar, aprobar y hacer seguimiento ligero |

Tabla comparativa: [Comparación de funciones](/es/guide/reference/feature-comparison/). Relaciones de conceptos: [Mapa de capacidades](/es/guide/start-here/).

## Siguiente paso

Si solo quieres retener tres ideas:

1. Codex no es solo chat: tras autorización, también ejecuta acciones
2. En cada tarea deja claros el objetivo, los límites y «cómo se sabe que está hecho»
3. Revisa cualquier resultado; no confíes a ciegas

Páginas relacionadas:

1. [Elige un cliente de Codex](/es/guide/choose-your-client/)
2. [Terminología para principiantes](/es/guide/start-here/terminology-for-beginners/)
3. [Ejecuta tu primera tarea](/es/guide/getting-started/run-your-first-task/)

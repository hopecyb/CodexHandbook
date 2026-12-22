---
title: Hoja de ruta de aplicaciones de IA
description: Distingue artículos académicos, lanzamientos de productos, artículos de ingeniería y recomendaciones de aprendizaje del autor, y conecta cada tema con la práctica.
locale: es
source_locale: zh-CN
source_revision: '95054c7'
translation_status: draft
translated_at: '2026-12-22'
prev: false
next:
  link: /es/ai-roadmap/timeline/
  label: Índice de eventos y temas
verification:
  kind: source-checked
  checkedAt: "2026-11-19"
  summary: Los eventos de la hoja de ruta se siguen organizando según fuentes primarias; se añade una entrada a los cambios actuales de los productos para no confundir la historia de los temas con un registro de actualizaciones.
  evidence:
    - label: OpenAI Changelog
      href: https://learn.chatgpt.com/docs/changelog
    - label: OpenAI What's new
      href: https://learn.chatgpt.com/docs/whats-new
---
Este mapa separa los eventos públicos verificables de las recomendaciones de aprendizaje. **Las fechas se refieren solo a los artículos académicos, anuncios o textos de la tabla. No indican automáticamente cuándo nació un concepto, cuándo se generalizó en el sector ni cuándo maduró una capacidad.** Pueden usarse distintas técnicas a la vez; la cronología no es un orden de aprendizaje obligatorio.

Cada página temática ofrece fuentes primarias, límites de aplicación y una práctica del sitio. Comprobar fuentes no equivale a ejecutar software. Se conservan las URL originales; el año o mes de una URL puede diferir de la fecha corregida del evento. Prevalece el texto de la página.

## Cambios actuales de los productos

Esta página es una hoja de ruta de temas y eventos públicos, **no un registro de actualizaciones de productos de 2026**. A fecha de 2026-11-19, los productos actuales incluyen además GPT‑6.2 Sol/Astra, Hooks GA, Automations/Team Tasks activados por eventos de las App compatibles, Record & Replay, Appshots, las annotations del navegador y el acceso remoto desde el móvil, entre otras capacidades. Difieren en planes, regiones, clientes y grado de madurez, así que no puedes saber solo con esta hoja de ruta si tu cuenta las tiene disponibles.

- Elección de modelo: [Cómo elegir modelos de ChatGPT y Codex](/es/guide/reference/model-selection/)
- Automatización: [Scheduled tasks](/es/skills/automations/)
- Novedades oficiales: [Changelog](https://learn.chatgpt.com/docs/changelog) · [What’s new](https://learn.chatgpt.com/docs/whats-new)
- Páginas oficiales de las capacidades nuevas: [Hooks](https://learn.chatgpt.com/docs/hooks) · [Record & Replay](https://learn.chatgpt.com/docs/extend/record-and-replay) · [Appshots](https://learn.chatgpt.com/docs/appshots)

Contrasta los datos de producto en las entradas fechadas anteriores; la cronología que sigue se ocupa solo de la historia de los temas y de la orientación del aprendizaje.

![Hoja de ruta de ingeniería de aplicaciones de IA: Harness Engineering, Skills, ingeniería del contexto, colaboración multiagente, uso de herramientas, MCP, llamadas a funciones, ingeniería de prompts y RAG en orden cronológico inverso, con las mismas fechas que la tabla siguiente](/illustrations/es/roadmap-ai-application.webp)

## Eventos verificables

| Fecha | Tipo | Tema y evento concreto |
|---|---|---|
| 2026-02-11 | Artículo de ingeniería | [Harness Engineering (ingeniería del arnés de ejecución)](/es/ai-roadmap/timeline/2026-02-harness-engineering/): Artículo de ingeniería sobre Harness Engineering |
| 2025-10-16 | Artículo de ingeniería | [Skills (habilidades)](/es/ai-roadmap/timeline/2026-04-skills/): Presentación pública de Agent Skills |
| 2025-09-29 | Artículo de ingeniería | [Context Engineering (ingeniería del contexto)](/es/ai-roadmap/timeline/2025-09-context-engineering/): Artículo sobre ingeniería de contexto |
| 2025-06-13 | Artículo de ingeniería | [Multi-agent (colaboración entre agentes)](/es/ai-roadmap/timeline/2025-06-multi-agent/): Artículo de ingeniería sobre un sistema de investigación multiagente |
| 2025-03-11 | Lanzamiento de producto | [Tool Use (uso de herramientas)](/es/ai-roadmap/timeline/2025-03-tool-use/): Anuncio de herramientas para agentes |
| 2024-11-25 | Publicación de protocolo | [MCP (protocolo de contexto de modelo)](/es/ai-roadmap/timeline/2024-11-mcp/): Anuncio público de MCP |
| 2023-06-13 | Lanzamiento de producto | [Function Calling (llamadas a funciones)](/es/ai-roadmap/timeline/2023-06-function-calling/): Anuncio del lanzamiento de Function Calling |
| 2022-11-30 | Lanzamiento de producto | [Prompt Engineering (ingeniería de prompts)](/es/ai-roadmap/timeline/2022-11-prompt-engineering/): Anuncio del lanzamiento de ChatGPT |
| 2020-05-22 | Publicación académica | [RAG (generación aumentada por recuperación)](/es/ai-roadmap/timeline/2023-11-rag/): Artículo original de RAG e historial de envío |

## Proyectos específicos

Lee estos proyectos por separado, sin ordenarlos según fechas de primera publicación no confirmadas.

- [OpenSpec (desarrollo guiado por especificaciones)](/es/ai-roadmap/timeline/2026-01-openspec/): La página oficial de lanzamientos del proyecto documenta v1.0.0 (The OPSX Release). Esta revisión no deduce de esa versión la fecha de primera publicación del proyecto ni conserva una fecha inicial en npm que la evidencia revisada no confirma.
- [OpenClaw (proyecto de asistente personal de IA)](/es/ai-roadmap/timeline/2026-01-openclaw/): Esta página utiliza el repositorio oficial de OpenClaw como fuente de identidad y descripción del proyecto. No se obtuvo evidencia suficiente para confirmar su primera publicación, por lo que no se muestra esa fecha.

## Elige una práctica según la tarea actual

- Primera vez: empieza por la [ruta para principiantes](/es/guide/learning-paths/); no hace falta estudiar toda la cronología antes.
- Mejorar instrucciones: usa los [materiales de comparación de prompts](/es/prompts/comparison-lab/) para guardar resultados y puntuaciones. El sitio aún no tiene una conclusión medida sobre la eficacia de los modelos.
- Necesitas fuentes: practica la correspondencia entre afirmaciones y pruebas con el [artículo con fuentes](/es/cases/write-an-article/).
- Necesitas reutilización estable: elige un [ejemplo de Skill](/es/skills/examples/) y comprueba entradas, límites y registro de verificación.
- La ejecución falla repetidamente: usa el [laboratorio de recuperación](/es/guide/reference/troubleshooting/failure-recovery-lab/) para leer registros y cambiar una variable cada vez.

El valor de un tema para aprender depende de tu tarea. Esta sección ya no usa etiquetas como «rising» o «emerging» para dividir a toda la industria en etapas sin una base de medición común.

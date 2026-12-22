---
title: Trabajo orientado a artefactos
description: Acuerda primero la forma y la ruta del entregable final, luego deduce los pasos — ideal para docs, configs e informes.
locale: es
source_locale: zh-CN
source_revision: 'db770b2'
translation_status: draft
translated_at: '2026-12-22'
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  environment: "macOS arm64 / Python 3.12.11; muestra local incluida."
  summary: "Muestra fija de 4 elementos; revisa compromisos, propuestas, responsables y plazos, sin valorar la redacción libre."
  evidence:
    - label: "Muestra, criterios de aceptación y cómo repetirlo"
      href: /downloads/meeting-actions/README.md
assets:
  - path: /downloads/meeting-actions/meeting-actions-1.0.0.zip
    purpose: "Frases de la reunión, tabla de acciones vacía, respuesta de referencia y revisión de campos"
    license: CC0-1.0
    version: 1.0.0
---
**Trabajo orientado a artefactos** consiste en dejar claras la forma y la ubicación del entregable antes de que Codex deduzca los pasos. Encaja con Markdown, OpenAPI, scripts de migración, esquemas de diapositivas y otras tareas con salida definida; también puede combinarse con [trabajo impulsado por especificación](/es/cases/workflows/specification-driven-work/).

## Enfoque de esta página

- Cómo describir la estructura del artefacto, no el detalle del proceso
- Comprobaciones de coherencia en artefactos multiarchivo
- Alineación con [Archivos y artefactos](/es/guide/files-and-artifacts/)

<span id="meeting-actions"></span>

## Convertir las notas de una reunión en acciones con seguimiento

La tabla que envías tras la reunión debe distinguir «yo me encargo» de «puedes preguntarle». [Descargar el ejercicio de acciones de reunión (ZIP)](/downloads/meeting-actions/meeting-actions-1.0.0.zip), descomprímelo y entrega a Codex las 5 frases de `starter/notes.md`. La tabla usa tres estados fijos de los materiales chinos: `已承诺` (comprometido), `提议` (propuesta) y `待确认` (por confirmar).

<figure class="workshop-illustration">
  <img src="/illustrations/en/meeting-actions.webp" srcset="/illustrations/en/meeting-actions-560.webp 560w, /illustrations/en/meeting-actions.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Una silla vacía junto a una mesa de reuniones; sobre ella, una tarjeta de tarea que alguien ha firmado y una nota aún sin dueño." loading="lazy" decoding="async">
  <figcaption>Anota quién dijo qué y después decide si es un compromiso, una sugerencia o algo por confirmar.</figcaption>
</figure>

```text
Con el encabezado de starter/actions-template.csv, organiza las notas de la reunión en my-actions.csv sin modificar el original. Para cada elemento indica la tarea, el estado (usa exactamente los tres estados de README.md), responsable, plazo, número y texto de la frase original, y cómo hacer el seguimiento. Si no hay persona o fecha concreta, pon «未定»; no tomes a quien sugirió algo como quien lo hará. Conserva los encabezados, estados y citas en chino simplificado de los materiales, sin convertir caracteres. Escribe los plazos concretos como YYYY-MM-DD HH:MM.
```

**Al validar no te limites a contar filas.** En M02, 方晴 acepta el texto de la página de inscripción y da un plazo; en M05, 周禾 acepta revisar la hoja de ruta sin dar fecha. Las dos filas son compromisos, pero solo la primera puede llevar plazo. Revisa otras dos: M03 es una propuesta, y 林舟, mencionado en M04, no ha asumido el trabajo.

Lee primero el resultado con tus palabras y después compáralo con `solution/actions.csv`, o pide a Codex que ejecute `python3 scripts/check.py my-actions.csv` en la carpeta del ejercicio para revisar cuatro citas y los campos clave. A continuación, prueba las [preguntas de veredicto de entrega](/es/guide/quality/definition-of-done/#delivery-verdict).

## Práctica mínima viable

```text
Artefacto objetivo:
- docs/api/auth.md (con 3 secciones: resumen, endpoints, códigos de error)
- Estilo coherente con @docs/api/users.md

Primero un esquema de directorios y los puntos clave de cada sección; no escribas el texto completo.
Tras mi confirmación, genera y comprueba que los enlaces internos funcionan.
```

## Flujo recomendado

```text
Definir inventario de artefactos (ruta + formato + referencia de ejemplo)
    → Esquema o archivos esqueleto
    → Confirmación humana
    → Rellenar contenido + enlaces cruzados
    → Verificar (lint, comprobación de enlaces, previsualización)
```

Para artefactos visuales puedes pedir capturas o notas de previsualización; ver [Verificar artefactos](/es/guide/quality/verify-artifacts/).

## Errores frecuentes

- La ruta del artefacto no coincide con las convenciones del repo (directorio equivocado)
- Generar solo un archivo e ignorar navegación y actualización del index
- No contrastar con el ejemplo: estilos incoherentes
- Artefactos binarios (pptx/docx) sin indicar cómo abrirlos y comprobarlos manualmente

## Límites de seguridad

- Si el artefacto generado incluye contenido con copyright de terceros, hace falta revisión humana de cumplimiento
- No sobrescribas rutas de configuración de producción; genera primero en una rama o bajo `draft/`

## Checklist de aceptación

- [ ] Todos los archivos declarados existen y se pueden abrir
- [ ] Formato coherente con el ejemplo de referencia
- [ ] Enlaces / índice / frontmatter válidos
- [ ] Cumple [Definir terminado](/es/prompts/define-done/)

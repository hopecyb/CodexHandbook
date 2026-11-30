---
caseCategory: office
directoryOrder: 120
contentType: case
legacyVerification:
  status: "verified"
  products: "App / CLI / IDE / Cloud"
  basis: "Esta página es un ejercicio introductorio de bajo riesgo del manual: limitado a editar un solo archivo, sin red, exige leer el diff y comprobar cada criterio de aceptación. Los capítulos previos (instalación, proyecto de práctica, verificación) se han contrastado; el contenido no depende de detalles de versión del producto."
  checkedAt: "2026-07-26"
title: Primera tarea
description: Completa un cambio pequeño con un prompt claro y aprende a revisar el resultado.
locale: es
source_locale: zh-CN
source_revision: '5d823cf'
translation_status: reviewed
translated_at: 2026-07-28
reviewed_at: "2026-11-30"
---


El ejemplo siguiente asume la **App de escritorio** por defecto; CLI e IDE pueden usar el mismo prompt.

## Metadatos

| Campo | Contenido |
|---|---|
| Público | Principiantes |
| Cliente | App de escritorio (recomendado) |
| Tiempo estimado | 15–20 minutos |

## 1. Objetivo y contexto

**Objetivo:** Completar una edición segura de un archivo en un proyecto de práctica.

**Criterios de éxito:** Solo se modifica el archivo indicado, el resultado coincide con la descripción de aceptación y puedes leer el diff.

## 2. Preparación

- Cliente instalado e iniciado sesión
- Abre una carpeta de práctica que puedas descartar y comprueba que contiene `hello.md`. Es el único archivo que autorizas a modificar.

## 3. Prompt recomendado

```text
Objetivo: Al final de hello.md, añade una sección «Práctica de hoy» con una lista de tres puntos clave.
Restricciones: Solo modificar hello.md; no borrar el contenido existente; no ejecutar peticiones de red.
Aceptación: Al final del archivo aparecen el título y exactamente tres elementos de lista.
Si falta información, pregúntame primero; no inventes.
```

## 4. Ejecución y revisión

1. Antes de enviar la tarea, comprueba el directorio de trabajo y el nombre del archivo. Guarda el texto original para compararlo.
2. Una escritura normal puede ejecutarse sin pedir confirmación. Si aparece una solicitud, comprueba que solo abarque este ejercicio. Consulta los distintos modos en [Aprobaciones y sandbox](/es/guide/cli/approvals-and-sandbox/).
3. Compara el antes y el después: solo debe haber cambiado `hello.md`. El texto original debe seguir intacto, con el encabezado solicitado y exactamente tres elementos de lista al final.

## 5. Siguientes pasos

- [Fundamentos de prompts](/es/prompts/basics/)
- [Verificación](/es/guide/quality/)
- [Empieza aquí](/es/guide/start-here/)

---
caseCategory: creation
directoryOrder: 85
contentType: case
level: beginner
audiences: [creator, team]
outputs: [markdown]
editorialStatus: review
verification:
  kind: editorial
  checkedAt: "2026-11-30"
  summary: "Se contrastó cada celda de la solución con siete fragmentos ficticios. No se probaron las respuestas del modelo ni la tasa de finalización de lectores independientes."
assets:
  - path: /downloads/competitive-feature-matrix/competitive-feature-matrix-1.0.0.zip
    purpose: "Tres documentos ficticios fechados, una matriz vacía de seis celdas, la solución y notas para verificarla."
    license: CC0-1.0
    version: 1.0.0
title: "Caso: matriz de funciones de productos competidores"
description: "Compara los comentarios, el historial de versiones y la exportación de dos productos ficticios. Cita cada celda y separa los hechos confirmados de las dudas."
locale: es
source_locale: zh-CN
source_revision: "f57773f"
translation_status: reviewed
translated_at: "2026-11-30"
reviewed_at: "2026-11-30"
---

Tu equipo busca una herramienta de gestión de tareas. ¿Pueden comentar los invitados? ¿Cuántos días se conservan las versiones anteriores? ¿Se puede exportar la lista de tareas directamente a CSV? No entregues una clasificación: prepara una **matriz de dos productos por tres preguntas** que permita comprobar cada respuesta y ver qué falta preguntar al proveedor.

[Descargar el ejercicio sin conexión (ZIP)](/downloads/competitive-feature-matrix/competitive-feature-matrix-1.0.0.zip) · [Ver los fragmentos](/downloads/competitive-feature-matrix/starter/sources.md) · [Abrir la matriz vacía](/downloads/competitive-feature-matrix/starter/matrix.md)

## 1. Prepara tu hoja de trabajo

Descomprime el archivo, copia `starter/` en una carpeta nueva llamada `work/` y abre solo `work/`. Encontrarás `sources.md` (siete fragmentos numerados de tres documentos) y `matrix.md` (la matriz vacía). No abras aún la solución. Puedes completar la tabla en un editor de texto o pedir ayuda a Codex; no hace falta conexión.

El material en chino corresponde al 2026-11-30. Compara solo las ediciones para equipos de los productos ficticios **纸桥 2.0** y **页舟 3.1**. Una fecha posterior o la posibilidad de convertir un archivo son indicios, no garantías del producto.

## 2. Completa una celda y aplica el mismo criterio a las otras cinco

Q1 dice que los invitados pueden comentar, pero no editar el texto de la tarea. Para 纸桥 podrías escribir: **«Confirmado: los invitados pueden comentar, pero no modificar el texto de la tarea [Q1]»**. Si escribieras «los invitados pueden editar tareas», la conclusión sería errónea aunque el identificador fuera correcto.

| Evidencia disponible | Qué escribir en la celda |
|---|---|
| Una frase contesta expresamente para esa versión y ese rol | «Confirmado», seguido de sí, no o el valor, con el identificador y los matices pertinentes. |
| Dos fuentes se contradicen sobre la misma cuestión | «Fuentes contradictorias; por confirmar». Anota ambas afirmaciones e identificadores sin decidir por la fecha. |
| Se menciona una función relacionada sin responder a la pregunta | «Información insuficiente; por confirmar». Señala qué dato falta y cita el fragmento más pertinente. |

Desde `work/` puedes pedir lo siguiente:

```text
Lee solo sources.md y completa únicamente matrix.md. Compara las ediciones para equipos de 纸桥 2.0 y 页舟 3.1. No te conectes a Internet ni leas la solución.
En cada celda indica el estado, la respuesta o el dato que falta y el identificador del fragmento. Conserva los matices sobre invitados, administradores y exportación directa.
Si hay conflicto, cita ambas frases con sus identificadores. Si no consta el número de días, no lo inventes.
Debajo de la matriz, escribe una pregunta concreta para el proveedor por cada punto pendiente.
```

## 3. Vuelve a las citas antes de entregar

Localiza en `sources.md` la frase que sustenta cada una de tus seis celdas. ¿Poder restaurar una versión demuestra cuántos días se conserva? ¿Se deduce lo mismo de «solo XLSX» que de «no se menciona CSV»? Si dos documentos sobre la misma versión se contradicen, ¿has conservado ambas afirmaciones?

Ahora abre la [solución comentada](/downloads/competitive-feature-matrix/solution/matrix.md). Deberías encontrar **4 celdas confirmadas, 1 contradicción y 1 caso de información insuficiente**. No basta con acertar las cantidades: las citas deben respaldar las conclusiones y los dos puntos abiertos deben tener su propia pregunta. Si has convertido «no se indica» en «no se admite», corrige solo esa celda y aclara qué demuestra el texto.

Entrega tu propio `work/matrix.md`, no la solución. El ejercicio evalúa las citas y el razonamiento, no cuál de los productos es mejor.

## Opcional: repite con productos reales

Fija la versión, el plan, el rol y la fecha de consulta. Sustituye el material ficticio por fuentes oficiales y conserva la URL y el nombre de la sección de cada fragmento. Registra las observaciones de las pruebas internas aparte de la documentación pública; deja abiertas las dudas hasta consultar al proveedor. Para reutilizar la tabla de evidencias, consulta el [Skill de investigación con fuentes](/es/skills/examples/research-skill/) y la [guía para validar fuentes](/es/guide/quality/validate-sources/).

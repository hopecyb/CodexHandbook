---
contentType: guide
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  environment: "macOS arm64, Python 3.12.14, Poppler 26.11.0, pdfplumber 0.11.9."
  summary: "Se renderizaron las cuatro páginas de las dos muestras ficticias y se comprobaron tres citas, posiciones entre páginas y la zona dañada de la imagen; no es una prueba de otros PDF ni de la tasa de reconocimiento de ningún cliente."
  evidence:
    - label: "Creación de la muestra, renderizado página por página y registro de extracción"
      href: /downloads/pdf-change-review/validation/record.md
assets:
  - path: /downloads/pdf-change-review/pdf-change-review-1.0.0.zip
    purpose: "Dos versiones de un aviso de entrega ficticio, hoja de cotejo vacía, respuesta de referencia punto por punto y materiales de prueba"
    license: CC0-1.0（原创材料）；OFL-1.1（嵌入字体）
    version: 1.0.0
title: PDF y documentos
description: Alcance, herramientas y puntos de aceptación al hacer que Codex lea, resuma o genere documentos tipo PDF.
locale: es
source_locale: zh-CN
source_revision: 'e0deba4'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 30
---

Los PDF se usan a menudo para especificaciones, papers, escaneos e informes exportados. A diferencia del texto plano, un PDF tiene **estructura compleja, mucho tamaño y un diff difícil**; conviene acordar por separado cómo encarar la tarea.

Al entregar un PDF a Codex, lo más habitual es una comprensión incompleta de la estructura o un alcance demasiado grande.

## Contenido de esta página

- Cómo hacer que el Agent «lea» bien el contenido del PDF
- [Cotejar dos PDF cláusula por cláusula](#pdf-change-review)
- Acuerdos de formato y ruta al generar o modificar PDF
- Cómo evitar en la aceptación «parece que hay archivo pero no se abre»

## Por qué el PDF falla con especial facilidad

Un PDF es más complejo de procesar que un archivo de texto porque puede mezclar:

- Imágenes escaneadas
- Maquetación a varias columnas
- Encabezados y pies
- Tablas
- Texto e imágenes mezclados

Cuanto más claro digas «qué tramo mirar y qué resultado quieres», más estable suele ser el efecto.

## Leer PDF

### Enfoque recomendado

1. **Indica la ruta del archivo**: `docs/spec.pdf` o referencia `@` (según soporte del cliente)
2. **Di qué quieres**: resumen, contraste de un capítulo, extracción de datos de tablas
3. **Páginas o capítulos**: en documentos largos limita el alcance y ahorra contexto
4. **Contenido sensible**: contratos, escaneos de identidad, etc. siguen el flujo de [contexto sensible](/es/guide/context/sensitive-context/)

### Límites

- Un PDF escaneado puede necesitar OCR; el resultado puede contener errores y requiere comprobaciones humanas por muestreo
- Maquetaciones complejas, varias columnas y notas a pie pierden estructura con facilidad
- No metas un PDF enorme entero en una sola tarea; procesa por tramos o conviértelo antes en un esquema Markdown

<span id="pdf-change-review"></span>

## Dos versiones de un PDF: ¿qué cláusulas cambiaron de verdad?

Antes de montar una exposición recibes dos versiones de un aviso de entrega de piezas (《展品交接须知》). Quien las recibe quiere saber si hay que cambiar el calendario de trabajo y las etiquetas de las cajas, no dos resúmenes que suenen bien. Con el [ejercicio sin conexión](/downloads/pdf-change-review/pdf-change-review-1.0.0.zip) haz una hoja de cotejo de tres filas; el evento y los materiales son ficticios y están en chino simplificado.

<figure class="workshop-illustration">
  <img src="/illustrations/en/pdf-change-review.webp" srcset="/illustrations/en/pdf-change-review-560.webp 560w, /illustrations/en/pdf-change-review.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Dos pruebas de imprenta lado a lado, con marcas en páginas distintas y una huella poco clara bajo una lupa." loading="lazy" decoding="async">
  <figcaption>Busca primero la misma cláusula y luego compara el texto; la ilustración no es el original del ejercicio, así que básate en los dos PDF.</figcaption>
</figure>

1. **Identifica las versiones.** Abre lado a lado la [prueba A (antigua)](/downloads/pdf-change-review/input/old.pdf) y la [prueba B (nueva)](/downloads/pdf-change-review/input/new.pdf), de 2 páginas cada una. Copia la [hoja vacía](/downloads/pdf-change-review/starter/review.md), revisa solo las cláusulas primera a tercera y no trates las marcas de edición ni los pies de página como cláusulas.
2. **Busca por número de cláusula, no por página.** Copia la página antigua y la frase original y después busca la misma cláusula en la versión nueva. Si una frase desaparece de la antigua página 1, mira primero la nueva página 2. Si no ha cambiado ni un carácter, lo que cambió es la referencia de página, no el procedimiento.
3. **Vuelve a la página.** Amplía «第三条　签收» (cláusula tercera, acuse de recibo) en la nueva página 2. El título se puede seleccionar, pero el cuerpo es una imagen; copia solo los caracteres que se lean bien y pon corchetes donde esté dañado. Que una herramienta de extracción no lo leyera no significa que se haya borrado, y la cifra antigua no puede responder por la versión nueva.

```text
Coteja input/old.pdf e input/new.pdf; rellena solo mi hoja y no modifiques los originales.
En cada punto indica página antigua + frase original, página nueva + frase original, veredicto (cambia el contenido / solo cambia de página / por verificar) y repercusión.
Localiza primero la correspondencia por número de cláusula y después mira la página real; marca lo que no se distinga y di qué material falta.
Dile en dos frases a quien recibe: qué cambiar ya y qué esperar a confirmar.
```

**Aceptación:** tapa la columna «veredicto»; ¿puede otra persona comprobarlo por su cuenta con los dos números de página? En la primera cláusula debe señalar que cambió la fecha pero no la hora; en la segunda, encontrar los dos sitios con la misma frase; en la tercera, decir qué campo falta y a quién pedir un original legible. Después mira la [respuesta de referencia](/downloads/pdf-change-review/solution/review.md) y el [registro de las cuatro páginas](/downloads/pdf-change-review/validation/record.md). La tabla solo responde a diferencias demostrables en el papel; no juzga la validez de un contrato real.

## Malentendidos habituales

### 1. Tirar el PDF entero no garantiza un extracto estable de lo importante

Si el PDF es largo, complejo y además mezcla páginas escaneadas, lo más sólido sigue siendo:

- Acotar el alcance
- Acotar la tarea
- Procesar por tramos

### 2. Un PDF escaneado y uno de texto normal difieren mucho

El escaneado suele depender primero de OCR; si el OCR falla, el resumen, la extracción y el juicio posteriores también se desvían.

### 3. Generar un archivo PDF no equivale a haber terminado

Aún debes confirmar:

- Si se abre
- Si el texto tiene caracteres ilegibles por errores de codificación
- Si páginas, índice y tablas son correctos
- Si las fuentes chinas (u otras) están realmente incrustadas

## Generar o actualizar PDF

| Forma | Sirve para |
|---|---|
| Compilar desde Markdown/LaTeX | Documentación técnica, informes (reproducible) |
| Imprimir desde HTML | Maquetación simple |
| Generar con librería (p. ej. reportlab) | Tickets y etiquetas programáticos |

En el prompt deja claro:

- Ruta de salida y nombre de archivo
- Tamaño de página, idioma, requisitos de fuentes (en PDF con CJK, presta especial atención a la incrustación)
- Si se hace commit en Git (binarios grandes suelen ir como artifact o release)

## Forma de escritura aplicable directamente

Puedes pedir:

```text
Lee solo las páginas 12-18 de `docs/spec.pdf` y extrae los criterios de aceptación.
No resumas el documento entero.
Si el OCR o el reconocimiento de maquetación son dudosos, márcalo con claridad.
```

## Relación con la política del repositorio

- PDF binarios grandes: considera **Git LFS** o no meterlos en el repo
- Cuando el diff no es legible, la aceptación es **abrir el archivo** + contrastar con [Verificar artefactos](/es/guide/quality/verify-artifacts/)
- Lista de generados: [Aceptación de artefactos generados](/es/guide/files-and-artifacts/generated-artifacts/)

## Errores habituales

- Pedir «cambia una palabra del PDF» sin aportar el fuente editable (`.md` / `.tex`)
- Meter un PDF confidencial en un repo público y luego procesarlo en Cloud
- No abrir para aceptar; solo mirar «el archivo existe»

## Lista de verificación

- [ ] El PDF se abre en el lector/entorno de impresión objetivo
- [ ] Páginas, índice y tablas clave coinciden con lo esperado
- [ ] Tamaño del repo y política LFS cumplen la norma del equipo

Con PDF, cuanto más claro el alcance, más estable. Tras generar, no mires solo si el archivo está: confirma que se abre bien y que el contenido es correcto de verdad.

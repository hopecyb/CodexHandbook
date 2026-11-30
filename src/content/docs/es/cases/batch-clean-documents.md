---
caseCategory: office
directoryOrder: 80
title: "Previsualizar antes de organizar documentos por lotes"
description: "Cómo organizar documentos con nombres, formatos y campos distintos sin perder los originales."
contentType: case
audiences: [creator, beginner]
casePreparation: repository
level: beginner
estimatedMinutes: 40
outputs: [markdown, csv]
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: "Se ejecutaron la implementación de referencia con la biblioteca estándar, la comprobación independiente y los ejemplos de fallo diseñados; no se probó con lectores ni hubo segunda revisión humana o aceptación visual en el navegador."
  environment: "Darwin arm64 / Python 3.12.11; biblioteca estándar sin conexión, sin depender de un cliente Codex concreto."
  evidence:
    - label: "Resumen de ejecución de esta página y registros de los materiales"
      href: /cases/batch-clean-documents/#verification
assets:
  - path: /downloads/batch-clean-documents/batch-clean-documents-1.0.0.zip
    purpose: Documentos sintéticos desordenados, scripts de previsualización y reversión, resultados de referencia y ejemplos de fallo
    license: CC0-1.0
    version: 1.0.0
locale: es
source_locale: zh-CN
source_revision: '03b75ef'
translation_status: draft
translated_at: 2026-11-30
---

Esta página explica cómo organizar documentos con nombres, formatos y campos distintos sin perder los originales. Al terminar podrás revisar una vista previa, convertir tres documentos sintéticos de texto plano en copias normalizadas y una tabla de campos, y deshacer los resultados generados en esta ejecución.

Debes poder proporcionar materiales locales a Codex. Leer y comprobar manualmente no exige programar; ejecutar los scripts de referencia requiere Python 3.10+. El tiempo previsto es una estimación editorial, no cronometrada con lectores.

![Los documentos desordenados pasan primero por una puerta de previsualización y después se generan copias ordenadas, mientras los originales permanecen en una bandeja separada](/illustrations/es/b-document-preview-gate.webp)

## Diferencias con el ejercicio de «organizar archivos»

[Organizar archivos:qué hacer con nombres repetidos](/es/guide/context/file-and-folder-context/#organize-files) practica el contexto de directorios y los conflictos de nombres. Aquí no se trasladan archivos en bloque:se tratan los alias de campos, formatos de fecha y estructura **dentro de los archivos**, y se genera una tabla de campos con fuentes rastreables.

El alcance son tres textos planos UTF-8, no estilos de Word, maquetación PDF ni reconocimiento de documentos escaneados. Normalizar nombres es solo parte de la entrega; los txt originales se conservan siempre.

## Ejemplo mínimo y materiales

Los campos `日期：2026/06/03` y `主题：选题会` de `零散记录 甲.txt` se transforman en `documents/2026-06-03_DOC-01.md`; la tabla registra `DOC-01,2026-06-03,选题会,角色甲`. Del cuerpo solo se quitan espacios exteriores, sin retocar «确认两篇草稿».

Directorio de materiales del repositorio:`examples/complete-workflows/creator/batch-clean-documents/`. Todos los nombres de personas corresponden a roles sintéticos y los materiales usan CC0 1.0. [Descargar el paquete completo del ejercicio v1.0.0 (ZIP)](/downloads/batch-clean-documents/batch-clean-documents-1.0.0.zip), o consulta solo el [README](/downloads/batch-clean-documents/README.md).

| Material | Contenido |
|---|---|
| `brief.md`, `input/rules.md` | Alcance de cambios, alias de campos, reglas de fechas y nombres |
| `input/*.txt` | Tres documentos sintéticos con nombres y uso de dos puntos inconsistentes |
| `prompts/` | Primero leer, después previsualizar y ejecutar, y finalmente comprobar |
| `solution/clean.py`, `solution/preview.json`, `solution/reference/` | Herramienta de referencia con la biblioteca estándar, vista previa y copias de entrega |
| `validation/` | Valores esperados independientes, hashes de entrada, pruebas de fallo y reversión, y registros |

## 1. La previsualización debe preceder a la ejecución

```text
Lee brief.md, input/rules.md y los tres txt sin consultar solution.
Enumera nombre de origen, nombre de destino, identificador, fecha, título,
responsable y decisión de tratamiento del cuerpo.
Normaliza fechas a YYYY-MM-DD; aplica las equivalencias de las reglas para
ID/编号, 主题/标题 y 内容/正文.
Genera primero preview.json, sin escribir los documentos finales, y espera
mi comprobación de las tres correspondencias.
Detente ante campos ausentes, ID repetidas, campos desconocidos o fechas no válidas;
no adivines.
No toques los originales; escribe resultados solo en un nuevo my-output/.
```

Una persona debe comprobar cada nombre de destino y fecha, así como posibles eliminaciones o cambios accidentales del cuerpo. La vista previa no es solo el recuento «se procesarán 3 archivos». `prompts/02-produce.md` exige detenerse aquí para confirmar, en vez de encadenar automáticamente previsualización y ejecución con una sola instrucción.

Este es el comando de previsualización de la herramienta de referencia. Ejecútalo en el directorio de materiales con Python 3.10+:

```sh
python3 solution/clean.py preview --plan preview.json
```

No genera documentos finales; la vista previa contiene el SHA-256 de los originales —una huella para comprobar cambios de bytes— y todos los campos. Si ya existe una vista previa con ese nombre, rechaza sobrescribirla; revísala y elige un nombre nuevo.

## 2. Genera copias y tabla de campos tras confirmar

Después de confirmar la vista previa, ejecuta por separado:

```sh
python3 solution/clean.py apply --plan preview.json --output my-output
python3 validation/check.py --output my-output
```

La entrega incluye tres `documents/*.md`, `fields.csv` y `execution.json`. La herramienta relee los originales y compara la vista previa completa con el contenido actual; si cambió la entrada o se editó manualmente la vista previa, se detiene. El directorio de salida no debe existir; si ya existe, no lo sobrescribe ni añade sufijos automáticamente.

El validador independiente no llama a las funciones de limpieza:usa tres grupos fijos de valores esperados para comprobar nombres, cuerpos, campos y hashes originales. Abre además los tres documentos manualmente:identificador, fecha y responsable deben corresponder uno a uno con los originales. Un número correcto de archivos no garantiza un contenido correcto.

## 3. Contraejemplo y reformulación

**Contraejemplo diseñado**:«Pon todos los documentos en el mismo formato, sobrescribe nombres repetidos e inventa un responsable si falta». Esto confunde el mismo nombre con el mismo contenido y fabrica registros.

Reformulación:«Enumera los campos ausentes sin inventar personas; revisa primero las tres correspondencias; detente si el directorio de destino ya existe. Conserva los originales y unifica la estructura en las copias». Las pruebas negativas cubrieron realmente vistas previas obsoletas o modificadas, ejecuciones repetidas y reversiones tras editar; no son una transcripción de un diálogo con un modelo.

## 4. Cómo deshacer sin perder cambios posteriores

Deshaz solo los resultados generados en esta ejecución que no se hayan modificado:

```sh
python3 solution/clean.py rollback --output my-output
```

La reversión elimina **todo el directorio de resultados de esta ejecución** y deja intactos los originales; antes de ejecutarla, comprueba si aún necesitas la entrega y guarda otra copia si procede. La herramienta comprueba el manifiesto de ejecución, hashes y archivos/directorios adicionales. Si se editaron resultados, cambiaron originales o se añadieron archivos al directorio, rechaza eliminarlos y conserva el estado para revisión humana, sin forzar la limpieza.

| Síntoma | Siguiente paso |
|---|---|
| Cambió la entrada y la vista previa quedó obsoleta | Lee el diff, regenera con otro nombre de vista previa y confirma |
| La salida ya existe | Conserva el directorio anterior y usa una nueva ruta de destino vacía |
| Faltan campos o hay ID repetidas | Comprueba el material original, sin modificar el validador para eludirlo |
| Se rechaza la reversión | Revisa el manifiesto y los cambios posteriores, guarda lo que deba conservarse y decide manualmente |

- [ ] Una persona confirma las tres vistas previas, no solo su cantidad.
- [ ] Los tres documentos y la tabla se corresponden campo por campo y no se ha reescrito el cuerpo.
- [ ] Los hashes de entrada no cambian y el manifiesto permite rastrear la fuente.
- [ ] Se prueban el rechazo y la reversión en una copia temporal; el directorio de entrega final sigue conservado.

Continúa con [verificar resultados](/es/guide/quality/). La reversión de este ejemplo se basa en «no modificar originales», no en prometer recuperar cualquier archivo ya sobrescrito.

<a id="verification"></a>

## Registro de ejecución y alcance

El 2026-11-30, el autor ejecutó en Darwin arm64 / Python 3.12.11 la implementación de referencia, `python3 validation/check.py` y `python3 validation/test_failures.py`; todos terminaron con código 0. Salida de la comprobación independiente:

```text
CHECK PASS: 3 names, bodies, fields; input hashes unchanged
```

Los subcomandos de validación o ejecución de los ejemplos de fallo terminaron con código 1, como estaba previsto; tras confirmar el rechazo, el script de pruebas terminó con 0. Los comandos completos, las salidas literales y los códigos están en `validation/record.md`. Los SHA-256 de entrada están en `validation/input-manifest.json`.

No se ejecutaron la compilación del sitio ni tareas en un cliente real, ni se cronometró a lectores; el aspecto de los gráficos, los juicios en lenguaje natural y las ilustraciones requieren aceptación humana. La aprobación del script solo cubre los materiales fijos y la estructura acordada de este ejercicio.

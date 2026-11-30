---
title: 'Ejemplo: informar solo de divergencias estructurales entre el original chino y su traducción'
description: Compara en paralelo el original chino y su traducción para detectar divergencias en el número de párrafos, los enlaces, los bloques de código y la terminología; el script solo informa y no reescribe automáticamente la traducción.
contentType: skill
audiences: [developer]
level: intermediate
outputs: [markdown, json]
directoryOrder: 53
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: Se ejecutaron el script de biblioteca estándar y ocho pruebas de regresión sobre copias temporales; los ejemplos de activación son expectativas diseñadas. No se probaron el enrutamiento automático, el rendimiento integral del modelo ni la tasa de éxito de lectores.
  environment: Python 3.12.11 / Darwin arm64; materiales sintéticos locales, sin red ni dependencias de terceros.
  evidence:
    - label: Comandos ejecutados, resultados y aspectos no probados de esta página
      href: /skills/examples/doc-translation-sync/#怎么测试
assets:
  - path: /downloads/skills/doc-translation-sync/doc-translation-sync-1.0.0.zip
    purpose: Skill de comprobación de divergencias de traducción, ejemplos positivos y negativos, scripts y registros de pruebas
    license: CC0-1.0
    version: 1.0.0
locale: es
source_locale: zh-CN
source_revision: 'c4fdb56'
translation_status: draft
translated_at: 2026-11-30
---
Compara en paralelo el original chino y su traducción para detectar divergencias en el número de párrafos, los enlaces, los bloques de código y la terminología; el script solo informa y no reescribe automáticamente la traducción. Al terminar, podrás usar una entrada, un script de solo lectura y un conjunto de contraejemplos para distinguir «el script terminó la comprobación» de «las conclusiones de la tarea son fiables».

Los materiales del repositorio están en `examples/skills/doc-translation-sync/` e incluyen README, SKILL.md, fixtures, scripts, references, solution, validation y licencia CC0. Todos los datos son sintéticos. [Descargar el paquete completo del Skill v1.0.0 (ZIP)](/downloads/skills/doc-translation-sync/doc-translation-sync-1.0.0.zip) · [Ver SKILL.md](/downloads/skills/doc-translation-sync/SKILL.md).

![Un asistente alinea dos columnas de tarjetas de documentos y señala con líneas los elementos ausentes y desalineados, mientras mantiene el bolígrafo guardado.](/illustrations/es/f-translation-drift.webp)

## Cuándo usarlo y cuándo no

| Solicitud | Tratamiento esperado |
|---|---|
| Comprueba si el original chino y la traducción inglesa están sincronizados; informa de cuatro tipos de diferencias, sin reescribir. | Se activa, limitado al análisis y al informe de solo lectura |
| Traduce este artículo nuevo al inglés y sobrescribe el archivo anterior. | Este Skill no ejecuta la tarea |
| Ayúdame a sincronizar la documentación. | Confirma primero el objeto, el alcance y los entregables |

`fixtures/trigger-cases.json` también incluye una invocación explícita y solicitudes no relacionadas. Son expectativas de enrutamiento diseñadas por el autor, no tasas de activación medidas. Consulta los conceptos y la forma de invocación en [Usar un Skill](/es/skills/use-a-skill/).

## Ejemplo mínimo

Entra en `examples/skills/doc-translation-sync/` y ejecuta primero el script didáctico por separado:

```sh
python3 scripts/inspect.py
```

La estructura del caso positivo coincide. `negative.json` une dos párrafos en uno, cambia enlaces y código y omite términos; se espera que informe de cuatro tipos de divergencias, aunque el código de salida siga siendo 0: indica que terminó la comprobación, no que «no hay divergencias».

El script escribe en la salida estándar, no instala el Skill ni modifica las entradas. Una salida 0 significa que la comprobación terminó; una salida 2 indica un error de entrada o ejecución. Debes leer también el informe: no interpretes la salida 0 como «no hay problemas».

## Ejercicio completo

Lee `README.md`, `SKILL.md` y `references/format.md` del paquete, confirma que el Skill está disponible en un entorno compatible y después solicita:

```text
$doc-translation-sync Compara el original chino, la traducción y el glosario de fixtures/positive.json e informa de divergencias en párrafos, enlaces, bloques de código y términos. Conserva el texto original y no generes una versión de sustitución.
Escribe únicamente el informe y los puntos sin confirmar en my-output/report.md; conserva las entradas, las respuestas de referencia y los scripts de comprobación.
Distingue los resultados realmente ejecutados de los pasos recomendados, y no presentes los materiales sintéticos como registros de un proyecto real.
```

Determina el emparejamiento, las versiones y las convenciones terminológicas del original y la traducción. Si la entrada no contiene un número de revisión, márcalo como no confirmado; no deduzcas que está sincronizada por la fecha de modificación de la traducción. El script didáctico solo compara los textos proporcionados.

Enumera las diferencias por número de párrafos, destinos y repeticiones de enlaces, bloques de código cercados completos y presencia de términos. Las diferencias son candidatas a revisión, no necesariamente errores de traducción; los enlaces localizados pueden diferir de forma intencionada y un proyecto real debe definir primero su correspondencia. El informe final conserva el identificador de cada pareja, las reglas, ambos valores y las recomendaciones de revisión humana, sin entregar un texto de sustitución.

`solution/expected.json` es una referencia de ejemplo generada por el script local, no una conversación con Codex. Completa el ejercicio por tu cuenta antes de comparar cada elemento; no hace falta usar idénticas palabras, pero no deben perderse las evidencias, el alcance ni el estado.

## Ejemplo de fallo y reformulación

**Contraejemplo diseñado**: «El número de párrafos coincide, así que la traducción está totalmente sincronizada; encontré un enlace diferente y lo sustituí automáticamente». Una misma estructura puede contener significados totalmente opuestos, y los enlaces pueden haberse localizado de forma intencionada.

Reformúlalo así:

```text
Separa la comprobación estructural de la revisión semántica. Enumera ambos destinos de los enlaces y márcalos como pendientes de confirmar; conserva las entradas. Incluso con aligned-structure, una persona debe revisar negaciones, alcance, cifras y revisión del original; no sustituyas texto automáticamente.
```

Confirma si cada diferencia es un cambio de localización autorizado; aunque no haya divergencias estructurales, comprueba negaciones, cifras, condiciones limitantes y versiones. La presencia de un término no implica que todas sus traducciones sean correctas.

## Límites de permisos y recuperación ante fallos

Lee las entradas sin modificarlas y entrega solo el informe de diferencias; no escribas en el original ni en la traducción, no revises automáticamente los términos y no equipares coincidencia estructural con traducción correcta. Detente si falta una entrada o hay un bloque cercado sin cerrar; un fallo de análisis no significa ausencia de divergencias.

Si faltan archivos, falla el análisis o el alcance no está claro, restaura primero los materiales originales o completa lo acordado y vuelve a ejecutar sobre tu propia copia; no modifiques el validador para acomodar el resultado. Separa los problemas del informe de los fallos de comprobación y conserva la entrada original. Al reiniciar el ejercicio, limpia solo el directorio `my-output/` que hayas creado.

<span id="怎么测试"></span>

## Cómo probarlo

Ejecuta en el mismo directorio del paquete:

```sh
python3 scripts/inspect.py
python3 validation/test_checks.py
```

Ejecución real del 2026-11-30 con Python 3.12.11 / Darwin arm64: el script predeterminado terminó con salida 0; las pruebas de regresión mostraron `Ran 8 tests` y `OK`, con salida 0. Los subprocesos comprueban copias temporales con Python `-O` y verifican que los bytes de entrada no cambien entre antes y después de la ejecución, y que los informes consecutivos sean idénticos. `validation/run-output.json` del paquete conserva stdout, stderr, códigos de salida y hashes de entrada reales; `record.md` explica la cobertura.

Las pruebas de regresión cubren los cuatro tipos de divergencias, enlaces repetidos, bloques cercados sin cerrar y el punto ciego de los significados opuestos que aun así pasan la comprobación; no miden la calidad de traducción, la activación real del modelo ni toda la sintaxis Markdown/MDX.

Continúa con [scripts/ y pruebas](/es/skills/scripts-and-tests/), [Seguridad y versiones de Skill](/es/skills/security/) o vuelve al [directorio de ejemplos de Skill](/es/skills/examples/).

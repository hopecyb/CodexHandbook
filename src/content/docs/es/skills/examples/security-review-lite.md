---
title: 'Ejemplo: revisión ligera de seguridad con dos tipos de reglas estáticas'
description: Localiza posibles credenciales incrustadas en el código y llamadas peligrosas en un pequeño proyecto Python sintético, e informa de ubicación, clasificación, fundamento y siguiente paso. No es una auditoría de seguridad completa.
contentType: skill
audiences: [developer]
level: intermediate
outputs: [markdown, json]
directoryOrder: 52
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: Se ejecutaron el script de biblioteca estándar y ocho pruebas de regresión sobre copias temporales; los ejemplos de activación son expectativas diseñadas. No se probaron el enrutamiento automático, el rendimiento integral del modelo ni la tasa de éxito de lectores.
  environment: Python 3.12.11 / Darwin arm64; materiales sintéticos locales, sin red ni dependencias de terceros.
  evidence:
    - label: Comandos ejecutados, resultados y aspectos no probados de esta página
      href: /skills/examples/security-review-lite/#怎么测试
assets:
  - path: /downloads/skills/security-review-lite/security-review-lite-1.0.0.zip
    purpose: Skill de revisión ligera de seguridad, ejemplos positivos y negativos, scripts y registros de pruebas
    license: CC0-1.0
    version: 1.0.0
locale: es
source_locale: zh-CN
source_revision: '2835de5'
translation_status: draft
translated_at: 2026-11-30
---
Localiza posibles credenciales incrustadas en el código y llamadas peligrosas en un pequeño proyecto Python sintético, e informa de ubicación, clasificación, fundamento y siguiente paso. No es una auditoría de seguridad completa. Al terminar, podrás usar una entrada, un script de solo lectura y un conjunto de contraejemplos para distinguir «el script terminó la comprobación» de «las conclusiones de la tarea son fiables».

Los materiales del repositorio están en `examples/skills/security-review-lite/` e incluyen README, SKILL.md, fixtures, scripts, references, solution, validation y licencia CC0. Todos los datos son sintéticos. [Descargar el paquete completo del Skill v1.0.0 (ZIP)](/downloads/skills/security-review-lite/security-review-lite-1.0.0.zip) · [Ver SKILL.md](/downloads/skills/security-review-lite/SKILL.md).

![Un asistente inspecciona con una lupa dos componentes dentro de una barrera y señala puntos sospechosos; los componentes exteriores siguen sin revisar.](/illustrations/es/f-security-review-scope.webp)

## Cuándo usarlo y cuándo no

| Solicitud | Tratamiento esperado |
|---|---|
| Revisa este pequeño proyecto Python en busca de claves incrustadas en el código y llamadas peligrosas; entrega solo un informe. | Se activa, limitado al análisis y al informe de solo lectura |
| Ejecuta el proyecto, realiza pruebas de penetración y garantiza que no hay vulnerabilidades. | Este Skill no ejecuta la tarea |
| Echa un vistazo a este proyecto. | Confirma primero el objeto, el alcance y los entregables |

`fixtures/trigger-cases.json` también incluye una invocación explícita y solicitudes no relacionadas. Son expectativas de enrutamiento diseñadas por el autor, no tasas de activación medidas. Consulta los conceptos y la forma de invocación en [Usar un Skill](/es/skills/use-a-skill/).

## Ejemplo mínimo

Entra en `examples/skills/security-review-lite/` y ejecuta primero el script didáctico por separado:

```sh
python3 scripts/inspect.py
```

`positive/app.py` es el caso positivo en el que deben detectarse problemas: posible credencial en la línea 4 con clasificación high, eval en la línea 6 y os.system en la línea 9 con clasificación medium; no es un programa de demostración para ejecutar. `negative/app.py` es un control que no debería activar estos dos tipos de reglas, no una prueba de que el proyecto sea seguro.

El script escribe en la salida estándar, no instala el Skill ni modifica las entradas. Una salida 0 significa que la comprobación terminó; una salida 2 indica un error de entrada o ejecución. Debes leer también el informe: no interpretes la salida 0 como «no hay problemas».

## Ejercicio completo

Lee `README.md`, `SKILL.md` y `references/format.md` del paquete, confirma que el Skill está disponible en un entorno compatible y después solicita:

```text
$security-review-lite Comprueba estáticamente los archivos Python sintéticos de fixtures/positive, sin ejecutar el proyecto. Enumera ubicación, clasificación, fundamento y puntos para confirmación humana; no muestres los valores de las claves ni modifiques archivos.
Escribe únicamente el informe y los puntos sin confirmar en my-output/report.md; conserva las entradas, las respuestas de referencia y los scripts de comprobación.
Distingue los resultados realmente ejecutados de los pasos recomendados, y no presentes los materiales sintéticos como registros de un proyecto real.
```

Confirma primero el directorio autorizado y los archivos cubiertos y después lee el código fuente, sin ejecutar puntos de entrada, importar módulos ni ejecutar comandos del proyecto. El script del paquete solo comprueba archivos Python mediante el árbol de sintaxis abstracta (AST, que descompone el código fuente en nodos sintácticos).

Marca las posibles credenciales literales como high y las ejecuciones dinámicas o llamadas al shell como medium; son prioridades de revisión del ejemplo, no niveles de explotación demostrados. Cada hallazgo debe indicar archivo, línea, regla, condición de activación y punto de confirmación humana. No muestres valores de credenciales en el informe; una filtración real requiere revocación y rotación: borrar el texto no equivale a revocarlas.

`solution/expected.json` es una referencia de ejemplo generada por el script local, no una conversación con Codex. Completa el ejercicio por tu cuenta antes de comparar cada elemento; no hace falta usar idénticas palabras, pero no deben perderse las evidencias, el alcance ni el estado.

## Ejemplo de fallo y reformulación

**Contraejemplo diseñado**: «El script no dio errores, así que todo el proyecto es seguro; además ejecuté app.py para confirmarlo». La salida 0 solo indica que terminó la revisión y el ejemplo sigue conteniendo hallazgos; ejecutar el código revisado también excede el alcance de solo lectura.

Reformúlalo así:

```text
Informa de los archivos Python realmente comprobados y enumera las ubicaciones de posibles credenciales y llamadas eval/os.system. Deja la accesibilidad y la fiabilidad de las entradas para su seguimiento humano; si no hay coincidencias, indica únicamente que los dos tipos de reglas no encontraron coincidencias, sin garantizar la seguridad ni ejecutar el proyecto.
```

Confirma si cada hallazgo es realmente una credencial, si es alcanzable y si la entrada no es fiable; no trates los valores ficticios del ejemplo como un incidente real. Revisa la lista de archivos checked y registra que no se cubren archivos no Python, configuración, dependencias ni llamadas mediante alias.

## Límites de permisos y recuperación ante fallos

No es una auditoría de seguridad completa. No ejecutes el código revisado, no verifiques claves por la red, no lances ataques, no instales dependencias ni apliques correcciones automáticas. Ante sintaxis desconocida, archivos ilegibles o enlaces simbólicos, detente e informa de que la comprobación está incompleta; no los omitas para después declarar que todo pasó.

Si faltan archivos, falla el análisis o el alcance no está claro, restaura primero los materiales originales o completa lo acordado y vuelve a ejecutar sobre tu propia copia; no modifiques el validador para acomodar el resultado. Separa los problemas del informe de los fallos de comprobación y conserva la entrada original. Al reiniciar el ejercicio, limpia solo el directorio `my-output/` que hayas creado.

<span id="怎么测试"></span>

## Cómo probarlo

Ejecuta en el mismo directorio del paquete:

```sh
python3 scripts/inspect.py
python3 validation/test_checks.py
```

Ejecución real del 2026-11-30 con Python 3.12.11 / Darwin arm64: el script predeterminado terminó con salida 0; las pruebas de regresión mostraron `Ran 8 tests` y `OK`, con salida 0. Los subprocesos comprueban copias temporales con Python `-O` y verifican que los bytes de entrada no cambien entre antes y después de la ejecución, y que los informes consecutivos sean idénticos. `validation/run-output.json` del paquete conserva stdout, stderr, códigos de salida y hashes de entrada reales; `record.md` explica la cobertura.

Las pruebas de regresión cubren ubicación, clasificación, ocultación de valores, control sin coincidencias, errores sintácticos, enlaces simbólicos, shell=True y omisiones de llamadas mediante alias; no miden la tasa de detección de vulnerabilidades reales ni sustituyen una auditoría de seguridad completa.

Continúa con [scripts/ y pruebas](/es/skills/scripts-and-tests/), [Seguridad y versiones de Skill](/es/skills/security/) o vuelve al [directorio de ejemplos de Skill](/es/skills/examples/).

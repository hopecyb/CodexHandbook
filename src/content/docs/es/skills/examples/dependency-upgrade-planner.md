---
title: 'Ejemplo: delimitar el impacto y la reversión antes de actualizar dependencias'
description: Divide «actualizar a esta versión» en una lista de impactos, controles de verificación y puntos de reversión revisables, sin confundir un plan con una actualización terminada.
contentType: skill
audiences: [developer]
level: intermediate
outputs: [markdown, json]
directoryOrder: 50
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: Se ejecutaron el script de biblioteca estándar y ocho pruebas de regresión sobre copias temporales; los ejemplos de activación son expectativas diseñadas. No se probaron el enrutamiento automático, el rendimiento integral del modelo ni la tasa de éxito de lectores.
  environment: Python 3.12.11 / Darwin arm64; materiales sintéticos locales, sin red ni dependencias de terceros.
  evidence:
    - label: Comandos ejecutados, resultados y aspectos no probados de esta página
      href: /skills/examples/dependency-upgrade-planner/#怎么测试
assets:
  - path: /downloads/skills/dependency-upgrade-planner/dependency-upgrade-planner-1.0.0.zip
    purpose: Skill de planificación de actualizaciones de solo lectura, ejemplos positivos y negativos, scripts y registros de pruebas
    license: CC0-1.0
    version: 1.0.0
locale: es
source_locale: zh-CN
source_revision: '44c359e'
translation_status: draft
translated_at: 2026-11-30
---
Divide «actualizar a esta versión» en una lista de impactos, controles de verificación y puntos de reversión revisables, sin confundir un plan con una actualización terminada. Al terminar, podrás usar una entrada, un script de solo lectura y un conjunto de contraejemplos para distinguir «el script terminó la comprobación» de «las conclusiones de la tarea son fiables».

Los materiales del repositorio están en `examples/skills/dependency-upgrade-planner/` e incluyen README, SKILL.md, fixtures, scripts, references, solution, validation y licencia CC0. Todos los datos son sintéticos. [Descargar el paquete completo del Skill v1.0.0 (ZIP)](/downloads/skills/dependency-upgrade-planner/dependency-upgrade-planner-1.0.0.zip) · [Ver SKILL.md](/downloads/skills/dependency-upgrade-planner/SKILL.md).

![Un asistente sigue las conexiones entre bloques de dependencias para comprobar los puntos afectados y conserva una copia en su posición original antes de moverlos.](/illustrations/es/f-dependency-upgrade-plan.webp)

## Cuándo usarlo y cuándo no

| Solicitud | Tratamiento esperado |
|---|---|
| Antes de actualizar sample-kit, enumera referencias, pasos de verificación y puntos de reversión, sin instalar. | Se activa, limitado al análisis y al informe de solo lectura |
| Añade un botón de filtro a la página de listado. | Este Skill no ejecuta la tarea |
| Ayúdame con las dependencias. | Confirma primero el objeto, el alcance y los entregables |

`fixtures/trigger-cases.json` también incluye una invocación explícita y solicitudes no relacionadas. Son expectativas de enrutamiento diseñadas por el autor, no tasas de activación medidas. Consulta los conceptos y la forma de invocación en [Usar un Skill](/es/skills/use-a-skill/).

## Ejemplo mínimo

Entra en `examples/skills/dependency-upgrade-planner/` y ejecuta primero el script didáctico por separado:

```sh
python3 scripts/inspect.py
```

El caso positivo encuentra `src/app.js` y `tests/app.test.js`, y los marca como `major-change`. `negative.json` solicita una dependencia ausente del manifiesto; se espera una salida 2, en lugar de inventarla silenciosamente.

El script escribe en la salida estándar, no instala el Skill ni modifica las entradas. Una salida 0 significa que la comprobación terminó; una salida 2 indica un error de entrada o ejecución. Debes leer también el informe: no interpretes la salida 0 como «no hay problemas».

## Ejercicio completo

Lee `README.md`, `SKILL.md` y `references/format.md` del paquete, confirma que el Skill está disponible en un entorno compatible y después solicita:

```text
$dependency-upgrade-planner Lee fixtures/positive.json y redacta un plan para actualizar sample-kit de ^1.2.0 a 2.0.0. Analiza solo la instantánea proporcionada, sin conectarte a la red ni instalar.
Escribe únicamente el informe y los puntos sin confirmar en my-output/report.md; conserva las entradas, las respuestas de referencia y los scripts de comprobación.
Distingue los resultados realmente ejecutados de los pasos recomendados, y no presentes los materiales sintéticos como registros de un proyecto real.
```

Lee el manifiesto de dependencias, la versión objetivo, el archivo de bloqueo y las referencias relacionadas; si el usuario solo proporciona una instantánea, explicita el alcance y no la trates como un repositorio completo. Enumera referencias directas, pruebas, configuración y materiales ausentes. Un cambio de versión principal solo indica qué revisar: el número de versión por sí solo no demuestra compatibilidad.

Para cada dependencia, entrega las versiones actual y objetivo, los puntos afectados, los aspectos de migración pendientes de comprobar, los comandos de verificación recomendados, los criterios de aprobación y los puntos de reversión. Si no se proporciona documentación de migración, márcala como pendiente de comprobar y no inventes comportamientos de la nueva versión. Las coincidencias de texto del script no son un grafo de importaciones; conserva la advertencia de que puede omitir importaciones dinámicas y dependencias transitivas.

`solution/expected.json` es una referencia de ejemplo generada por el script local, no una conversación con Codex. Completa el ejercicio por tu cuenta antes de comparar cada elemento; no hace falta usar idénticas palabras, pero no deben perderse las evidencias, el alcance ni el estado.

## Ejemplo de fallo y reformulación

**Contraejemplo diseñado**: «La versión principal es la misma, así que actualiza directamente; si falla, revierte el manifiesto». Confunde una señal de versión con una garantía de compatibilidad y omite el archivo de bloqueo.

Reformúlalo así:

```text
Conserva la señal de versión principal, pero marca la compatibilidad como no confirmada; enumera la documentación de migración pendiente de consultar y las pruebas existentes. Guarda primero el manifiesto y el archivo de bloqueo de una misma línea base; explica en el plan que, si falla, se restaurarán juntos. No lo ejecutes ahora.
```

Comprueba cada referencia, si realmente se leyó la documentación de migración, si los criterios de aprobación de las pruebas son observables y si la reversión cubre tanto el manifiesto como el archivo de bloqueo. Registra la fuente de las etiquetas de versión; no marques comandos pendientes de ejecución como «aprobados».

## Límites de permisos y recuperación ante fallos

No ejecutes instalaciones, scripts de ciclo de vida del gestor de paquetes, compilaciones, commits ni restauraciones de archivos. Los comandos del plan de actualización son recomendaciones; ejecutarlos requiere otra tarea explícita. La reversión debe conservar el manifiesto y el archivo de bloqueo de una misma línea base: no basta con revertir package.json.

Si faltan archivos, falla el análisis o el alcance no está claro, restaura primero los materiales originales o completa lo acordado y vuelve a ejecutar sobre tu propia copia; no modifiques el validador para acomodar el resultado. Separa los problemas del informe de los fallos de comprobación y conserva la entrada original. Al reiniciar el ejercicio, limpia solo el directorio `my-output/` que hayas creado.

<span id="怎么测试"></span>

## Cómo probarlo

Ejecuta en el mismo directorio del paquete:

```sh
python3 scripts/inspect.py
python3 validation/test_checks.py
```

Ejecución real del 2026-11-30 con Python 3.12.11 / Darwin arm64: el script predeterminado terminó con salida 0; las pruebas de regresión mostraron `Ran 8 tests` y `OK`, con salida 0. Los subprocesos comprueban copias temporales con Python `-O` y verifican que los bytes de entrada no cambien entre antes y después de la ejecución, y que los informes consecutivos sean idénticos. `validation/run-output.json` del paquete conserva stdout, stderr, códigos de salida y hashes de entrada reales; `record.md` explica la cobertura.

Las pruebas de regresión cubren el cambio de versión principal, la misma versión principal, formatos de versión desconocidos, dependencias desconocidas, entradas ausentes y el carácter de solo lectura; no demuestran que exista la versión objetivo, que la actualización sea compatible ni que la activación automática tenga éxito.

Continúa con [scripts/ y pruebas](/es/skills/scripts-and-tests/), [Seguridad y versiones de Skill](/es/skills/security/) o vuelve al [directorio de ejemplos de Skill](/es/skills/examples/).

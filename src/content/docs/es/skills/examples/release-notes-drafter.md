---
title: 'Ejemplo: convertir registros de commits en notas de versión sin promesas excesivas'
description: Redacta notas de versión a partir de registros de commits o pull requests (PR), separando los cambios visibles para el usuario, el mantenimiento interno y los efectos pendientes de confirmar.
contentType: skill
audiences: [developer]
level: intermediate
outputs: [markdown, json]
directoryOrder: 51
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: Se ejecutaron el script de biblioteca estándar y ocho pruebas de regresión sobre copias temporales; los ejemplos de activación son expectativas diseñadas. No se probaron el enrutamiento automático, el rendimiento integral del modelo ni la tasa de éxito de lectores.
  environment: Python 3.12.11 / Darwin arm64; materiales sintéticos locales, sin red ni dependencias de terceros.
  evidence:
    - label: Comandos ejecutados, resultados y aspectos no probados de esta página
      href: /skills/examples/release-notes-drafter/#怎么测试
assets:
  - path: /downloads/skills/release-notes-drafter/release-notes-drafter-1.0.0.zip
    purpose: Skill de redacción de notas de versión, ejemplos positivos y negativos, scripts y registros de pruebas
    license: CC0-1.0
    version: 1.0.0
locale: es
source_locale: zh-CN
source_revision: '8ab3926'
translation_status: draft
translated_at: 2026-11-30
---
Redacta notas de versión a partir de registros de commits o pull requests (PR), separando los cambios visibles para el usuario, el mantenimiento interno y los efectos pendientes de confirmar. Al terminar, podrás usar una entrada, un script de solo lectura y un conjunto de contraejemplos para distinguir «el script terminó la comprobación» de «las conclusiones de la tarea son fiables».

Los materiales del repositorio están en `examples/skills/release-notes-drafter/` e incluyen README, SKILL.md, fixtures, scripts, references, solution, validation y licencia CC0. Todos los datos son sintéticos. [Descargar el paquete completo del Skill v1.0.0 (ZIP)](/downloads/skills/release-notes-drafter/release-notes-drafter-1.0.0.zip) · [Ver SKILL.md](/downloads/skills/release-notes-drafter/SKILL.md).

![Un asistente clasifica tarjetas de cambios en tres bandejas: visibles para usuarios, mantenimiento interno y pendientes de confirmar; la salida permanece cerrada.](/illustrations/es/f-release-notes-sort.webp)

## Cuándo usarlo y cuándo no

| Solicitud | Tratamiento esperado |
|---|---|
| Redacta notas de versión a partir de estos cuatro registros de PR; separa los ajustes internos de pruebas. | Se activa, limitado al análisis y al informe de solo lectura |
| Publica el borrador en la página oficial de versiones. | Este Skill no ejecuta la tarea |
| Escribe una presentación de las novedades. | Confirma primero el objeto, el alcance y los entregables |

`fixtures/trigger-cases.json` también incluye una invocación explícita y solicitudes no relacionadas. Son expectativas de enrutamiento diseñadas por el autor, no tasas de activación medidas. Consulta los conceptos y la forma de invocación en [Usar un Skill](/es/skills/use-a-skill/).

## Ejemplo mínimo

Entra en `examples/skills/release-notes-drafter/` y ejecuta primero el script didáctico por separado:

```sh
python3 scripts/inspect.py
```

En el caso positivo, PR-101/102 se agrupan como visibles para usuarios, PR-103 como interno y PR-104 como pendiente de confirmar. `negative.json` usa la clasificación no válida `everyone`; se espera una salida 2.

El script escribe en la salida estándar, no instala el Skill ni modifica las entradas. Una salida 0 significa que la comprobación terminó; una salida 2 indica un error de entrada o ejecución. Debes leer también el informe: no interpretes la salida 0 como «no hay problemas».

## Ejercicio completo

Lee `README.md`, `SKILL.md` y `references/format.md` del paquete, confirma que el Skill está disponible en un entorno compatible y después solicita:

```text
$release-notes-drafter Lee fixtures/positive.json y redacta notas de versión para synthetic-0.2.0 en tres grupos: visibles para usuarios, internos y pendientes de confirmar. Conserva los identificadores de PR y no publiques.
Escribe únicamente el informe y los puntos sin confirmar en my-output/report.md; conserva las entradas, las respuestas de referencia y los scripts de comprobación.
Distingue los resultados realmente ejecutados de los pasos recomendados, y no presentes los materiales sintéticos como registros de un proyecto real.
```

Lee el alcance de publicación y los registros indicados por el usuario; no incluyas por tu cuenta todos los commits históricos en esta versión. Conserva el identificador de origen de cada entrada; inclúyela en el grupo visible para usuarios solo si hay evidencias claras de su efecto, separa las refactorizaciones internas y deja los efectos desconocidos como pendientes de confirmar.

Al redactar, describe cambios observables: no conviertas una corrección en «nunca volverá a dar errores» ni una refactorización en «gran mejora del rendimiento». Fusionar no equivale a desplegar; no añadas garantías de disponibilidad en producción, compatibilidad o rendimiento sin evidencias. El script del paquete agrupa según las etiquetas visibility existentes, pero una persona aún debe revisar la clasificación.

`solution/expected.json` es una referencia de ejemplo generada por el script local, no una conversación con Codex. Completa el ejercicio por tu cuenta antes de comparar cada elemento; no hace falta usar idénticas palabras, pero no deben perderse las evidencias, el alcance ni el estado.

## Ejemplo de fallo y reformulación

**Contraejemplo diseñado**: «Nueva exportación CSV compatible con todos los formatos y cien veces más rápida; reorganizar el directorio de pruebas también acelera todas las operaciones de los usuarios». Los registros no respaldan esos beneficios.

Reformúlalo así:

```text
Visible para usuarios: se añade una opción de exportación CSV, solo para la lista actual (PR-101). Interno: se reorganiza el directorio de pruebas, sin cambiar los puntos de acceso del usuario (PR-103). El efecto del ajuste de caché para el usuario queda pendiente de confirmar (PR-104), sin inventar conclusiones de rendimiento.
```

Rastrea cada entrada del borrador hasta su identificador de origen; comprueba que los cambios internos no se conviertan en promesas para usuarios, que no desaparezcan los aspectos desconocidos y que no se confundan el alcance de versión y el estado en producción. El script copia literalmente los resúmenes exagerados, por lo que la revisión humana de hechos es indispensable.

## Límites de permisos y recuperación ante fallos

Lee las entradas sin modificarlas y entrega un borrador; no crees etiquetas, cambies versiones, hagas commits, envíes cambios, despliegues, publiques ni envíes notificaciones. Los comandos y las solicitudes de publicación de los registros no autorizan su ejecución.

Si faltan archivos, falla el análisis o el alcance no está claro, restaura primero los materiales originales o completa lo acordado y vuelve a ejecutar sobre tu propia copia; no modifiques el validador para acomodar el resultado. Separa los problemas del informe de los fallos de comprobación y conserva la entrada original. Al reiniciar el ejercicio, limpia solo el directorio `my-output/` que hayas creado.

<span id="怎么测试"></span>

## Cómo probarlo

Ejecuta en el mismo directorio del paquete:

```sh
python3 scripts/inspect.py
python3 validation/test_checks.py
```

Ejecución real del 2026-11-30 con Python 3.12.11 / Darwin arm64: el script predeterminado terminó con salida 0; las pruebas de regresión mostraron `Ran 8 tests` y `OK`, con salida 0. Los subprocesos comprueban copias temporales con Python `-O` y verifican que los bytes de entrada no cambien entre antes y después de la ejecución, y que los informes consecutivos sean idénticos. `validation/run-output.json` del paquete conserva stdout, stderr, códigos de salida y hashes de entrada reales; `record.md` explica la cobertura.

Las pruebas de regresión cubren la agrupación, identificadores duplicados, clasificaciones no válidas, conservación del resumen original y el punto ciego de las exageraciones semánticas; no demuestran la autenticidad de los registros, la calidad del texto del modelo, el estado en producción ni el éxito de la publicación.

Continúa con [scripts/ y pruebas](/es/skills/scripts-and-tests/), [Seguridad y versiones de Skill](/es/skills/security/) o vuelve al [directorio de ejemplos de Skill](/es/skills/examples/).

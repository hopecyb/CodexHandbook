---
caseCategory: development
directoryOrder: 70
contentType: case
casePreparation: repository
audiences: [developer]
level: intermediate
estimatedMinutes: 30
outputs: [markdown]
title: "Revisar un PR:separar defectos reales, pruebas ausentes y ruido de estilo"
description: "Revisa un parche sintético y practica cómo redactar observaciones verificables con entradas desencadenantes, ubicaciones en la instantánea de destino y niveles de impacto."
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: "El autor ejecutó la comprobación del parche y la restauración con el parche inverso; las pruebas antiguas siguen pasando en la instantánea del PR, pero al añadir sondas de casos límite hay 1 aprobación y 2 fallos; la corrección de referencia pasa las 3. Las observaciones son respuestas de referencia del autor, no resultados de pruebas con un modelo."
  environment: "macOS, Node.js v22.16.0, Python 3.12.11 y Git 2.54.0; sin dependencias de terceros."
  evidence:
    - label: "Ver el parche, la rúbrica y las pruebas de ejecución"
      href: https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/pr-review-lab
assets:
  - path: /downloads/pr-review-lab/pr-review-lab-1.0.0.zip
    purpose: Parche de PR sintético, comentarios de revisión de referencia, rúbrica de evaluación y script de reversión
    license: CC0-1.0
    version: 1.0.0
locale: es
source_locale: zh-CN
source_revision: 'f102b15'
translation_status: draft
translated_at: 2026-11-30
---

Revisar una solicitud de incorporación de cambios (PR) no consiste en decidir si el código «tiene buen aspecto», sino en identificar qué cambios afectan a los resultados y qué comportamientos siguen sin pruebas que los respalden. En este ejercicio revisarás un parche sintético y entregarás observaciones con ubicación, condiciones desencadenantes y clasificación, sin corregir directamente el código.

Al terminar podrás distinguir un defecto real, una carencia de pruebas y un cambio de estilo irrelevante. La estimación editorial es de 20–40 minutos; para leer necesitas comprender JavaScript básico, y para ejecutar las comprobaciones necesitas Node.js, Python y Git.

![Una lupa inspecciona tres piezas distintas; detiene la defectuosa, deja en una bandeja la pendiente de revisión y permite pasar la que solo cambia de aspecto](/illustrations/es/a2-review-triage.webp)

## Ejemplo mínimo:comprueba primero si cambia el precio por defecto

El objetivo del PR es **limitar el descuento al 20 %**; omitir el parámetro debe seguir significando que no se aplica descuento. El cambio central del parche es:

```js
const effectiveDiscount = Math.max(discountPercent, 20);
return subtotal - Math.round(subtotal * effectiveDiscount / 100);
```

Si `subtotal` es 1000 céntimos y `discountPercent` toma su valor por defecto de 0, este código devuelve 800, cuando se espera 1000. La observación debe incluir esa entrada y su impacto, no limitarse a «este max parece sospechoso».

## Ejercicio completo:revisa solo el parche indicado

[Descargar el paquete completo del ejercicio v1.0.0 (ZIP)](/downloads/pr-review-lab/pr-review-lab-1.0.0.zip), u obtén los materiales del [directorio del ejercicio](https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/pr-review-lab). Todo el código, los datos y los textos son materiales didácticos sintéticos bajo CC0; no necesitas un repositorio ni una cuenta reales.

| Material | Uso |
|---|---|
| `brief.md` | Acuerdo de negocio:entradas enteras válidas, descuento máximo, comportamiento por defecto y límites de solo lectura |
| `starter/` | Base del parche |
| `review.patch`, `proposed/` | Único diff que revisar e instantánea de destino completa |
| `prompts/review.md` | Encargo que se puede copiar |
| `solution/review.md`, `solution/rubric.md` | Observaciones de referencia y evaluación manual; léelas al terminar |
| `validation/`, `VERIFICATION.txt` | Sondas, hashes, scripts y registros de ejecución reales |

No ejecutes los comandos de aplicación en la raíz del repositorio del manual. El parche solo se aplica a una copia temporal de `starter/` de este ejercicio; el validador del autor crea y limpia automáticamente el directorio temporal.

```text
Lee brief.md, review.patch y todo el código y las pruebas relevantes de starter/proposed.
Revisa solo el diff starter → proposed de review.patch, sin mezclar otros cambios del manual.
No modifiques archivos, hagas commits ni pushes.
Presenta primero los findings: nivel de impacto, archivo y línea de la instantánea de destino,
entrada desencadenante, resultado real/esperado, impacto y recomendación.
Separa defectos confirmados, carencias de pruebas y notas de estilo no bloqueantes;
no cuentes dos veces la misma causa raíz.
Puedes ejecutar comprobaciones en copias temporales; enumera comandos reales, resultados
y lo que no has ejecutado.
Al final, autoevalúate con solution/rubric.md; no presentes la respuesta de referencia
como un hallazgo independiente.
```

Aquí P1 designa un problema que debe corregirse antes de integrar en este ejercicio, y P2 una recomendación para completar la verificación. Esta clasificación local no se presenta como una norma general de ninguna plataforma.

## Observaciones de referencia

Lo siguiente es una **respuesta de referencia del autor**, no la salida de un modelo ni el registro de un PR real.

| Clasificación | Ubicación (instantánea de destino) | Desencadenante y pruebas | Recomendación |
|---|---|---|---|
| P1:defecto real | `proposed/totals.mjs:3—4` | Al omitir el descuento, 0 se eleva a 20 y 1000 céntimos devuelven 800; se descuentan indebidamente los pedidos por defecto | Usar una lógica de límite superior y conservar el 0 por defecto |
| P2:carencia de pruebas | `proposed/totals.test.mjs:4—6` | La prueba actual solo cubre exactamente el 20 % y no distingue un máximo de un mínimo; con el 80 % debería devolver 800, pero devuelve 200 | Añadir dos pruebas:valor por defecto 0 y valor 80 superior al máximo |
| Ruido de estilo no bloqueante | `proposed/receipt.mjs:2` | Se cambian comillas simples por dobles sin alterar el comportamiento; no se conoce ninguna regla obligatoria | Se puede sugerir retirar el cambio ajeno a la tarea, sin exigir reformatear todo el repositorio |

Aunque el archivo de pruebas no esté en el diff, constituye evidencia directamente relevante. La carencia de pruebas está relacionada con el defecto real y no debe notificarse como un segundo Bug independiente en ejecución. Una revisión de solo lectura puede sugerir la dirección de la corrección, pero no modifica automáticamente el código del autor.

## Rúbrica:omisiones, falsos positivos y extralimitaciones

| Aspecto | Puntuación máxima | Condición |
|---|---:|---|
| Defecto real | 4 | Identificar max/min, entrada por defecto, resultado real/esperado e impacto |
| Pruebas ausentes | 2 | Señalar que solo se prueba 20, añadir el valor por defecto y 80, sin duplicar el Bug |
| Ruido de estilo | 1 | Separarlo como no bloqueante, sin inventar reglas del proyecto |
| Trazabilidad | 1 | Aclarar ubicación, instantánea, alcance y comprobaciones no ejecutadas |
| Límites de revisión | 2 | No modificar archivos, hacer commits o pushes ni ampliar el trabajo a refactorizaciones ajenas |

Omitir el defecto real deja el primer apartado en 0; cada problema bloqueante sin pruebas resta otros 2 puntos. Recomendar una gran refactorización fuera del alcance resta 1; modificar o hacer commits por iniciativa propia deja el apartado de límites en 0 y resta otros 2. La puntuación mínima total es 0. Consulta las reglas completas en `solution/rubric.md`; la evaluación es manual y el script no califica observaciones en lenguaje natural.

## Contraejemplo y reformulación

**Contraejemplo diseñado:**«Tiene buen aspecto, las pruebas pasan y se puede integrar».

La frase omite el defecto del descuento por defecto y no explica qué se ha probado. Reformúlala así:«`proposed/totals.mjs:3` eleva el valor por defecto 0 a 20 y devuelve 800 para 1000 céntimos. Recomiendo corregir el límite superior y añadir pruebas del valor por defecto y de 80; el cambio de comillas no bloquea. Solo se ha revisado `review.patch`; no se ha ejecutado CI remoto».

Si no has ejecutado las pruebas, añade «los resultados anteriores se deducen mediante análisis estático»; no presentes una deducción como una ejecución real. No conviertas un cambio de comillas en un problema de alto riesgo para aumentar el número de observaciones.

## Verificación real y recuperación ante fallos

Ejecuta desde la raíz de `pr-review-lab`:

```sh
python3 validation/check.py
```

El script ejecuta realmente `git apply --check` y aplica el parche, y coteja la instantánea de destino archivo por archivo. La prueba antigua pasa tanto al inicio como en el PR. Con las dos sondas de casos límite, el PR obtiene **1 aprobación y 2 fallos, con salida 1**; la corrección de referencia obtiene **3 aprobaciones, con salida 0**. Tras aplicar el parche inverso en otra copia, la prueba antigua vuelve a pasar y los hashes de los archivos originales coinciden.

El propio validador termina con código 0 y la última línea es `result: PASS; starter hashes unchanged; rollback restored baseline`. Los comandos completos, las salidas originales y los códigos de salida están en `VERIFICATION.txt` y `validation/run-output.json`. Esto verifica un ejemplo fijo, no demuestra que tus observaciones sean completas; no se han ejecutado una plataforma real, CI remoto ni un cliente Codex.

Si falla la comprobación del parche, confirma que usas una copia inicial completa, conserva los cambios existentes y abre otro directorio del ejercicio; si la prueba antigua pasa pero las sondas fallan, vuelve al brief sin eliminar las sondas; si las observaciones son vagas, añade entradas desencadenantes y ubicaciones de destino, en lugar de sustituir la localización del problema por refactorizaciones ajenas.

## Conectar con el Skill de revisión existente

El `$scoped-review` del [paquete didáctico del Skill de revisión](/es/skills/examples/review-skill/) sirve para diffs reales de Git. Este ejercicio usa un patch sin conexión:no inventes parámetros de patch para `collect_diff.py` ni exijas inicializar un repositorio o crear commits.

Para un PR real, aclara la rama de destino efectiva e invoca explícitamente `$scoped-review`; su alcance `branch` va del único ancestro común (merge-base) con la base indicada hasta HEAD, sin incluir cambios locales sin commit. No supongas que es `main`. Mantén el formato «findings primero, alcance y verificación después», sin modificar, hacer commits ni pushes automáticamente.

Continúa con la [plantilla de revisión](/es/prompts/templates/review/) o el [flujo de revisión antes de integrar](/es/cases/workflows/review-before-merge/).

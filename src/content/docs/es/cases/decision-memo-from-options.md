---
caseCategory: office
directoryOrder: 90
title: "Convertir tres opciones en un memorando de decisión que admita preguntas"
description: "Cómo evitar que una recomendación seleccione solo evidencia favorable aunque se hayan leído todas las opciones."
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
      href: /cases/decision-memo-from-options/#verification
assets:
  - path: /downloads/decision-memo-from-options/decision-memo-from-options-1.0.0.zip
    purpose: Materiales de tres opciones sintéticas, memorando de referencia, script de comprobación independiente y contraejemplos
    license: CC0-1.0
    version: 1.0.0
locale: es
source_locale: zh-CN
source_revision: '31845b5'
translation_status: draft
translated_at: 2026-11-30
---

Esta página aborda un problema:haber leído todas las opciones, pero recomendar una seleccionando solo la evidencia favorable. Al terminar podrás comparar tres propuestas sintéticas con el mismo criterio y escribir un memorando de decisión con evidencia contraria, riesgos y condiciones que cambiarían la recomendación.

Debes poder proporcionar materiales locales a Codex. Leer y comprobar manualmente no exige programar; ejecutar los scripts de referencia requiere Python 3.10+. El tiempo previsto es una estimación editorial, no cronometrada con lectores.

![La evidencia de tres opciones se coloca en una misma balanza y se conservan los riesgos de la opción recomendada](/illustrations/es/b-balanced-evidence.webp)

## Ejemplo mínimo:toda recomendación debe incluir evidencia contraria

> Recomendar B con condiciones:cumple presupuesto, plazo y exportación, y permite mantenimiento por turnos; pero cuesta 1200 yuanes más que A y tarda 3 días más, se desconoce el precio de renovación y no se ha probado la exportación de adjuntos. No pagar hasta completar la verificación y confirmar el presupuesto.

El objetivo no es que la recomendación suene firme, sino que los compañeros puedan preguntar «qué material la respalda y qué cambio la invalidaría». Es un ejercicio sintético de soluciones de colaboración de oficina, no un consejo de compra real.

## Materiales y criterio de comparación común

Directorio de materiales del repositorio:`examples/complete-workflows/creator/decision-memo-from-options/`. Entradas, textos y código son materiales sintéticos originales publicados bajo CC0 1.0; [Descargar el paquete completo del ejercicio v1.0.0 (ZIP)](/downloads/decision-memo-from-options/decision-memo-from-options-1.0.0.zip), o consulta solo el [README](/downloads/decision-memo-from-options/README.md).

| Material | Uso |
|---|---|
| `input/criteria.md` | Requisitos obligatorios de presupuesto, plazo y exportación; preferencias de permisos y turnos |
| De `input/option-A.md` a `option-C.md` | Tres opciones; cada evidencia tiene un identificador estable como A-1 |
| `brief.md`, `prompts/` | Alcance y prompts en tres pasos |
| `solution/` | Matriz y memorando de referencia, script de composición fija y plantilla |
| `validation/` | Comprobación independiente de cifras y fuentes, contraejemplo sesgado, lista manual y registros |

Los requisitos obligatorios deben cumplirse:coste fijo del primer año ≤2400 yuanes, implantación ≤7 días y exportación CSV. Las preferencias son comodidades que solo se comparan tras superar esos requisitos:permisos por rol y mantenimiento por turnos. No inventes una «puntuación global de 98» sin base ni presentes el coste fijo del primer año como coste total a largo plazo.

## 1. Prepara primero la matriz, sin precipitar la recomendación

```text
Lee brief.md y todo input/ sin consultar solution.
Crea primero matrix.csv: option,cost_cny,setup_days,csv_export,eligible,evidence.
Compara para las tres opciones el coste fijo del primer año, plazo de implantación y
exportación CSV; evalúa requisitos obligatorios antes que preferencias.
En evidence conserva los tres identificadores de fuente de cada opción, separados por
punto y coma; usa yes/no en eligible.
Guarda el resultado en un nuevo my-output/, sin modificar input, solution ni validation.
Enumera evidencia a favor y en contra de cada opción; marca lo desconocido como tal,
sin inventar puntuaciones ni mejoras de eficiencia.
```

| Opción | Coste fijo del primer año | Implantación | Requisitos obligatorios |
|---|---:|---:|---|
| A | 600 yuanes | 2 días | Cumple |
| B | 1800 yuanes | 5 días | Cumple |
| C | 3600 yuanes | 10 días | No cumple coste ni plazo |

Las tres afirman admitir exportación CSV, pero «admitir» no significa que se haya comprobado la integridad de los adjuntos. Las citas deben señalar archivo e identificador, por ejemplo `input/option-B.md, B-3`; «según la documentación» no permite rastrear la fuente.

## 2. Redacta juntos recomendación, riesgos y condiciones de suspensión

Continúa con `prompts/02-produce.md` del paquete:escribe `memo.md` con recomendación y condiciones, comparación a favor y en contra de las tres opciones, compromisos, incógnitas y siguientes pasos.

Los permisos y el mantenimiento por turnos de B encajan con las preferencias del grupo, pero no son una mejora de productividad ya medida. No omitas el bajo precio ni la rápida implantación de A; los permisos detallados de C no compensan que exceda presupuesto y plazo. Conservar las ventajas reales de las opciones descartadas revela de qué condiciones depende la recomendación.

La respuesta de referencia exige que el rol A pruebe la exportación de adjuntos antes del 2026-06-10 y que el rol B confirme el precio de renovación antes de comprar; no se paga hasta completar ambas tareas. Si falla la exportación de B, se suspende la recomendación, sin dar por hecho que A resuelva el problema; si el presupuesto baja a 1000 yuanes, B deja de cumplir el requisito y también deben revisarse los permisos necesarios en A.

El script de referencia solo organiza materiales fijos en una respuesta de ejemplo:no es un motor de decisión general y no debes trasladar la recomendación de B a materiales distintos.

## 3. El error de dejarse convencer y su reformulación

**Contraejemplo diseñado, no una transcripción de un modelo**, en `validation/failures/biased-memo.md`:

> Recomiendo B. Sus permisos y turnos demuestran que es la mejor opción; A tiene pocas funciones y C es cara. Adoptar B aumentará necesariamente la eficiencia; se puede pagar directamente.

No se equivoca en todas las cifras:elimina la evidencia contraria y convierte lo desconocido en certeza. Aunque la tabla comparativa sea correcta, el texto no es aceptable.

Reformulación:«Recomendar B con condiciones, conservar las ventajas de precio e implantación de A, explicitar el precio de renovación desconocido y los riesgos de adjuntos de B, y no pagar antes de verificar». No basta con añadir algunos identificadores de fuentes al apéndice si el cuerpo sigue afirmando que B no tiene riesgos.

## 4. Comprobación y recuperación ante fallos

Ejecuta en el directorio de materiales:

```sh
python3 validation/check.py --output my-output
```

La comprobación independiente extrae precios y días de los materiales originales, reevalúa requisitos y comprueba matriz, identificadores y condiciones necesarias. La prueba negativa conserva la matriz correcta y sustituye el memorando por el sesgado para confirmar su rechazo. **Que aparezcan todos los identificadores no garantiza una interpretación imparcial**; la comprobación automática no sustituye la lectura humana.

- [ ] Cada hecho clave se puede rastrear en los tres materiales, sin inventar beneficios ni costes a largo plazo.
- [ ] Se conserva evidencia contraria a la opción recomendada y ventajas de las descartadas.
- [ ] Diferencia de coste:1800 − 600 = 1200 yuanes; diferencia de plazo:5 − 2 = 3 días.
- [ ] Se incluyen incógnitas, responsables de confirmación, fechas límite y condiciones de suspensión.
- [ ] Haz una lectura contraria:si quisiera oponerme a B, ¿el texto actual aporta la evidencia con fidelidad?

Si cambian los requisitos, conserva primero la matriz anterior y reevalúa, sin cambiar solo la frase de recomendación. Si hay fuentes contradictorias, enumera el conflicto y suspende una recomendación definitiva; si falla la validación, corrige solo `my-output/`, sin adaptar los originales a la conclusión. Continúa con [verificar resultados](/es/guide/quality/) o vuelve a los [casos prácticos](/es/cases/).

<a id="verification"></a>

## Registro de ejecución y alcance

El 2026-11-30, el autor ejecutó en Darwin arm64 / Python 3.12.11 la implementación de referencia, `python3 validation/check.py` y `python3 validation/test_failures.py`; todos terminaron con código 0. Salida de la comprobación independiente:

```text
CHECK PASS: A/B eligible; C excluded; evidence IDs and conditions present
```

Los subcomandos de validación o ejecución de los ejemplos de fallo terminaron con código 1, como estaba previsto; tras confirmar el rechazo, el script de pruebas terminó con 0. Los comandos completos, las salidas literales y los códigos están en `validation/record.md`. Los SHA-256 de entrada están en `validation/input-manifest.json`.

No se ejecutaron la compilación del sitio ni tareas en un cliente real, ni se cronometró a lectores; el aspecto de los gráficos, los juicios en lenguaje natural y las ilustraciones requieren aceptación humana. La aprobación del script solo cubre los materiales fijos y la estructura acordada de este ejercicio.

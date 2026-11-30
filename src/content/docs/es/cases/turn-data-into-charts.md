---
caseCategory: office
directoryOrder: 70
title: "Convertir datos mensuales en un gráfico y una conclusión de una frase"
description: "Cómo evitar que un gráfico y su conclusión induzcan a error aunque las cifras estén bien calculadas."
contentType: case
audiences: [creator, beginner]
casePreparation: repository
level: beginner
estimatedMinutes: 35
outputs: [markdown, csv, svg]
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: "Se ejecutaron la implementación de referencia con la biblioteca estándar, la comprobación independiente y los ejemplos de fallo diseñados; no se probó con lectores ni hubo segunda revisión humana o aceptación visual en el navegador."
  environment: "Darwin arm64 / Python 3.12.11; biblioteca estándar sin conexión, sin depender de un cliente Codex concreto."
  evidence:
    - label: "Resumen de ejecución de esta página y registros de los materiales"
      href: /cases/turn-data-into-charts/#verification
assets:
  - path: /downloads/turn-data-into-charts/turn-data-into-charts-1.0.0.zip
    purpose: Datos mensuales sintéticos, gráficos de referencia, script de comprobación independiente y ejemplos de fallo
    license: CC0-1.0
    version: 1.0.0
locale: es
source_locale: zh-CN
source_revision: '5fac425'
translation_status: draft
translated_at: 2026-11-30
---

Esta página explica cómo evitar que un gráfico y su conclusión induzcan a error aunque las cifras estén bien calculadas. Al terminar podrás representar seis meses de datos sintéticos en un gráfico y una conclusión verificable, sin confundir cantidades de visitas con personas ni cambios correlacionados con causas.

Debes poder proporcionar materiales locales a Codex. Leer y comprobar manualmente no exige programar; ejecutar los scripts de referencia requiere Python 3.10+. El tiempo previsto es una estimación editorial, no cronometrada con lectores.

![Seis barras parten de una misma línea base cero y una lupa compara cada altura con los datos originales](/illustrations/es/b-chart-zero-baseline.webp)

## Primero, el resultado mínimo

La entrada son seis meses naturales completos, con 1200, 1500, 1350, 1800, 1650 y 2100 visitas, respectivamente. La conclusión mínima es:

> En junio de 2026 hubo 2100 visitas en total, 900 más que en enero (75 %); el aumento no fue continuo mes a mes.

No es la suma de seis meses ni el rendimiento de cada publicación. El diccionario aclara que las visitas totales de un mes pueden proceder de contenido publicado antes; no se puede dividir el total entre las publicaciones del mes para evaluar la calidad de cada una.

## Materiales y entrega

Directorio de materiales del repositorio:`examples/complete-workflows/creator/turn-data-into-charts/`. Ábrelo y lee `README.md` y `brief.md`. Los materiales son datos sintéticos publicados bajo CC0 1.0; [Descargar el paquete completo del ejercicio v1.0.0 (ZIP)](/downloads/turn-data-into-charts/turn-data-into-charts-1.0.0.zip), o consulta solo el [README](/downloads/turn-data-into-charts/README.md).

| Directorio o archivo | Uso |
|---|---|
| `input/monthly.csv`, `input/data-dictionary.md` | Tabla original de seis meses, criterios y restricciones del gráfico |
| De `prompts/01-inspect.md` a `03-verify.md` | Tres pasos:leer materiales, producir y comprobar de forma independiente |
| `solution/` | Generador con la biblioteca estándar, gráfico de referencia, CSV de datos y página de informe |
| `validation/` | Comprobación independiente, pruebas de fallo, hashes de entrada, lista manual y registros de ejecución |

Los entregables finales son `my-output/chart.svg`, `chart-data.csv` y `report.md`. SVG es un formato vectorial que se abre sin conexión en el navegador; el ejemplo no instala bibliotecas gráficas ni accede a la red. Los meses y valores del gráfico son resultados didácticos generados con precisión, no una ilustración conceptual.

## 1. Elige el gráfico antes de fijar las coordenadas

Una serie de totales mensuales puede compararse con barras; una línea también puede expresar la tendencia temporal. El ejercicio usa barras para facilitar su comprobación individual. Los meses no son partes de un total, así que no uses un gráfico circular. Publicaciones y visitas tienen unidades distintas:no las pongas en el mismo eje vertical ni exageres su relación con un doble eje.

El eje vertical va de 0 a 2400 visitas, con intervalos de 600; el horizontal ordena enero a junio. Cada barra muestra el valor original arriba y el título indica periodo y criterio de medición. El máximo sirve para este ejemplo; con otros datos debes comprobar de nuevo que el gráfico cabe en el lienzo.

Entrega a Codex la tarea mínima:

```text
Lee brief.md, input/monthly.csv e input/data-dictionary.md sin consultar solution.
Enumera primero meses, unidades y comprobaciones de ausencias y duplicados;
explica por qué usar barras.
Escribe en un nuevo my-output/: chart.svg, chart-data.csv y report.md.
El eje vertical parte de 0, con máximo 2400 e intervalos de 600; etiqueta cada barra
con el valor original.
Escribe solo una conclusión respaldada por los datos, con fuente y criterio,
sin explicar causas del crecimiento.
No modifiques input, solution ni validation; informa primero de cualquier conflicto.
```

El proceso completo usa los tres prompts de `prompts/`. Haz que confirme primero la lectura de las seis filas y después genere el gráfico; no le des una conclusión para que busque una «demostración».

## 2. Comprueba de forma independiente gráfico, tabla y conclusión

Ejecuta en el directorio de materiales:

```sh
python3 validation/check.py --output my-output
```

El validador no importa la función generadora:lee la tabla original por separado, comprueba el CSV, analiza alturas y línea base del SVG y coteja las cifras clave de la conclusión. Está diseñado para el formato fijo del ejercicio, no es un revisor general de cualquier SVG.

Recalcula a mano:2100 − 1200 = 900; 900 ÷ 1200 = 75 %. Marzo tiene 150 menos que febrero y mayo 150 menos que abril, por lo que no hubo «crecimiento continuo». Las visitas no equivalen a personas únicas y los datos tampoco explican las causas del cambio.

## 3. Contraejemplo y reformulación

**Contraejemplo diseñado, no una transcripción de un modelo**:«Dibuja las barras desde 600 para destacar el crecimiento; concluye que aumentan todos los meses y demuestran que mejora la calidad del contenido».

Reformulación:«Restablece la línea base de las barras en 0 y conserva todos los meses; compara solo el primero y el último, indica los retrocesos intermedios y no expliques causas». La prueba negativa restó en una copia temporal una altura equivalente a 600 visitas y confirmó que el validador la rechaza. Consulta `validation/failure.md`.

## 4. Recuperación ante fallos y lista de entrega

| Síntoma | Acción de recuperación |
|---|---|
| No se encuentra la entrada | Vuelve al directorio de materiales y confirma que existe; no dejes que el modelo invente seis meses de datos |
| Caracteres chinos ilegibles o gráfico recortado | Abre el SVG en el navegador y comprueba fuentes locales y posiciones de etiquetas; corrige solo la copia generada |
| Cifras iguales pero gráfico engañoso | Comprueba conjuntamente línea base cero, alturas, escala y etiquetas, y regenera el gráfico |
| Falla la validación | Corrige my-output según los errores, sin cambiar la tabla original ni el validador |

- [ ] Están los seis meses y el CSV del gráfico coincide punto por punto con la tabla original.
- [ ] Las barras parten de cero, la unidad es el número de visitas y el navegador permite leerlo.
- [ ] La conclusión indica el periodo base y no afirma crecimiento continuo, personas únicas ni causas.
- [ ] El registro de ejecución y la revisión humana se guardan por separado; los hashes originales no cambian.

Si necesitas repetirlo, conserva el antiguo `my-output/` para comparar y genera en otro directorio, sin sobrescribir la tabla original. Continúa con el [caso de informe semanal de ventas](/es/cases/analyze-a-spreadsheet/) para entender limpieza y agregación; esta página se centra en la expresión gráfica y no repite la limpieza de transacciones.

<a id="verification"></a>

## Registro de ejecución y alcance

El 2026-11-30, el autor ejecutó en Darwin arm64 / Python 3.12.11 la implementación de referencia, `python3 validation/check.py` y `python3 validation/test_failures.py`; todos terminaron con código 0. Salida de la comprobación independiente:

```text
CHECK PASS: 6 bars; zero baseline; 900 / 1200 = 75%
```

Los subcomandos de validación o ejecución de los ejemplos de fallo terminaron con código 1, como estaba previsto; tras confirmar el rechazo, el script de pruebas terminó con 0. Los comandos completos, las salidas literales y los códigos están en `validation/record.md`. Los SHA-256 de entrada están en `validation/input-manifest.json`.

No se ejecutaron la compilación del sitio ni tareas en un cliente real, ni se cronometró a lectores; el aspecto de los gráficos, los juicios en lenguaje natural y las ilustraciones requieren aceptación humana. La aprobación del script solo cubre los materiales fijos y la estructura acordada de este ejercicio.

---
title: Límites de coste y uso
description: Distingue el uso de la suscripción de la facturación de API y evita repeticiones sin límite con presupuestos por tarea, condiciones de parada e informes semanales de equipo.
contentType: guide
audiences: [team]
level: intermediate
outputs: [markdown, csv]
sidebar:
  order: 50
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: Se cotejaron las fuentes oficiales de facturación y se ejecutaron la evaluación de presupuestos, la agregación y las ramas de error sobre registros sintéticos; no se accedió a cuentas ni facturas reales ni se ejecutaron modelos. Las condiciones de parada son un diseño del equipo, no límites estrictos de la plataforma.
  environment: Darwin / arm64, Python 3.12.11, biblioteca estándar.
  evidence:
    - label: Ejecución real de los materiales sintéticos y límites de la verificación
      href: /guide/team-enterprise/shared-instructions-maintenance/#验证固定材料不把静态检查当成行为保证
    - label: Explicación oficial del uso de Codex
      href: https://learn.chatgpt.com/docs/pricing
    - label: Facturación separada de ChatGPT y API
      href: https://help.openai.com/en/articles/9039756-managing-billing-for-chatgpt-and-the-api-platform
    - label: Precios oficiales de API
      href: https://developers.openai.com/api/docs/pricing
locale: es
source_locale: zh-CN
source_revision: '98caa29'
translation_status: draft
translated_at: 2026-11-30
---

Limitar las pérdidas del equipo no consiste en pedir que «cueste un poco menos», sino en definir antes de empezar cuánto tiempo puede pasar sin aceptación, cuánto retrabajo se permite y quién puede aprobar otra ejecución. Al terminar esta página podrás fijar presupuestos por tarea y decidir si continuar, reducir el alcance o pausar a partir de un informe semanal que incluya los fallos.

Para registrar el uso individual y comparar modelos, consulta [uso, duración y elección de modelo](/es/guide/quality/usage-time-and-model-choice/); utiliza la [plantilla de registro de uso](/downloads/usage-log/README.md). Para el calendario del piloto, consulta la [ruta de dos semanas para equipos](/es/guide/learning-paths/team/). Esta página solo añade la capa de decisión del equipo; no repite clasificaciones de modelos ni tablas de precios.

![Bandejas de tareas avanzan sobre una vía; junto a un reloj de arena, una compuerta se cierra al alcanzar el presupuesto y los materiales sin terminar quedan en una caja de conservación](/illustrations/es/c-task-budget-stop.webp)

## Primero, confirma dónde se contabilizan el dinero y el uso

Los siguientes datos del producto se comprobaron el **2026-11-30**. Los precios, las cuotas, los permisos de la cuenta y los puntos de acceso disponibles cambian; consulta siempre la página de tu cuenta.

| Modalidad | Qué confirmar | Qué no deducir |
|---|---|---|
| Uso de Codex incluido en la suscripción | Ventana de uso, saldo y momento de restablecimiento de la cuenta actual | Prometer un número fijo de tareas a partir del número de mensajes o convertir directamente el porcentaje restante en un importe de API |
| Créditos adicionales o facturación del espacio de trabajo | Reglas aplicables al plan actual y registros comprobados | Considerar todo consumo de Codex como una misma cuota de suscripción |
| Modalidad con API key | Organización de API, modelo y funciones reales, detalle de uso y factura | Sustituir las tarifas de API por el precio de la suscripción o tratar una estimación como un cargo real |
| Modalidad desconocida | Confirmación de una persona autorizada para consultar la cuenta | Rellenar los vacíos con cero o cambiar de modalidad por cuenta propia para seguir ejecutando |

La explicación oficial indica que hay que consultar el panel de uso para confirmar los límites actuales y el momento de restablecimiento; el uso con API key se factura según las tarifas de API. Este artículo no establece cuotas fijas ni recomienda compras. [Explicación del uso de Codex](https://learn.chatgpt.com/docs/pricing)

ChatGPT y la plataforma API tienen sistemas de facturación separados; los créditos asociados a una organización de API tampoco equivalen al saldo de créditos dentro de ChatGPT. El coste de API depende del modelo, el uso de Token y los conceptos aplicables, como herramientas o almacenamiento. Contrástalo con los precios actuales y la factura; no supongas que la suscripción cubre el gasto de API. [Explicación oficial de facturación](https://help.openai.com/en/articles/9039756-managing-billing-for-chatgpt-and-the-api-platform), [precios de API](https://developers.openai.com/api/docs/pricing)

No pidas a quienes ejecutan las tareas que compartan cuentas ni credenciales. Usa alias de cuenta y referencias a pruebas anonimizadas en el informe semanal; las personas autorizadas comprobarán los registros originales. Si la información mostrada es incompleta, indica «consulta la página de tu cuenta».

## Presupuesto mínimo: comprobarlo antes de repetir una ejecución

Incluye el presupuesto en el encargo. Es un acuerdo del equipo; escribirlo en un prompt no lo convierte en un límite estricto automático de la plataforma. En ejecuciones largas, quien ejecuta debe revisar el progreso y la persona responsable debe confirmar que la parada se ha producido realmente.

```text
Objetivo: entregar resultados verificables, sin rebajar los criterios de aceptación por falta de presupuesto.
Alcance permitido: <entradas, archivos modificables, acciones permitidas>.
Presupuesto: espera acumulada del modelo <segundos>; retrabajo humano acumulado <minutos>; como máximo <número> repeticiones después de la ejecución inicial.
Tras cada ronda, guarda resultados, causas de fallo, duración real y presupuesto restante.
Si se alcanza cualquier límite o se desconoce la modalidad de facturación, detén las ejecuciones adicionales y entrega el trabajo actual y el punto de reanudación.
Termina cuando se acepte el resultado; para continuar, la persona responsable debe confirmar el motivo, los nuevos límites y el presupuesto. No compres ni cambies de facturación por tu cuenta.
```

Registra por separado la espera, la revisión humana y el retrabajo. Si también importa la fecha de entrega, fija además un plazo de tiempo transcurrido desde el inicio hasta la entrega. La espera puede solaparse con el trabajo humano: no basta con sumarlos para obtener las horas totales de trabajo. Tampoco se pueden sumar sin más las duraciones de tareas paralelas e interpretarlas como tiempo transcurrido.

## Ejemplo completo: tres tareas sin reintentos indefinidos porque «ya casi está»

Los materiales comparten el directorio `examples/complete-workflows/team/shared-instructions/` con [mantenimiento de reglas compartidas](/es/guide/team-enterprise/shared-instructions-maintenance/). Lee `brief.md`, `starter/budgets.json` y `starter/runs.csv`, y genera tu informe semanal con `prompts/03-budget-review.md`. Todas las filas de ejecución se han creado manualmente como datos sintéticos; no son mediciones de duración de Codex.

El presupuesto sintético es de **900 segundos** de espera acumulada, **10 minutos** de retrabajo y un máximo de **1 repetición** después de la ejecución inicial. Son parámetros del ejercicio, no precios del producto, cuotas ni recomendaciones generales. Detente al alcanzar el límite de tiempo o retrabajo; cuando se agoten las repeticiones, no inicies otra ronda.

| Tarea | Observación | Decisión |
|---|---|---|
| T01 | Dos rondas fallidas, 900 segundos de espera acumulada y 1 repetición | Detener las ejecuciones adicionales; investigar el fallo antes de iniciar una tercera ronda |
| T02 | Una ronda aceptada, 240 segundos de espera y ningún retrabajo | Terminar tras la aceptación, sin seguir puliendo solo porque quede presupuesto |
| T03 | Una ronda pausada, modalidad de facturación unknown | Detener las ejecuciones adicionales; la persona responsable debe confirmar primero la modalidad, sin registrar el coste como cero |

Los cuatro registros suman 1320 segundos de espera, 8 minutos de revisión humana y 9 minutos de retrabajo. Los materiales no incluyen instantáneas de cuenta, facturas de API ni una referencia de trabajo manual; por ello no permiten concluir importes, cuota restante, porcentaje de ahorro ni eficiencia de modelos.

Ejecuta dentro del directorio de materiales:

```sh
python3 validation/check.py
# PASS: rules=6 active=3; T01=stop T02=accepted T03=stop
python3 validation/check.py --self-test
# También muestra SELF-TEST: PASS (15 cases)
```

El script comprueba los totales del registro fijo, las decisiones de parada y las ramas con valores desconocidos o no válidos. No supervisa tareas en curso ni interrumpe Codex por sí mismo. `solution/weekly-report.md` es un texto de referencia cuya explicación aún requiere comprobación humana. Si cambias tus presupuestos, ajusta también la validación y los resultados esperados: superar una prueba con una muestra fija no demuestra que cualquier regla empresarial sea correcta.

## Las condiciones de parada deben indicar quién toma el relevo

| Condición | Qué guarda quien ejecuta | Qué confirma la persona responsable antes de reanudar |
|---|---|---|
| Se alcanza el presupuesto de tiempo o retrabajo, o se agotan las repeticiones | Versión de entrada, entregables actuales, salida de fallo y acumulados | Si el fallo se debe a falta de materiales, al alcance o al método; si conviene reducir la tarea o hacerla manualmente |
| Se repite el mismo error sin nuevas pruebas | Reproducción mínima y diferencias entre antes y después | Resolver primero el bloqueo, sin reenviar el prompt original sin cambios |
| No están claros la modalidad de facturación, la cuota o las pruebas de coste | Registros anonimizados e incógnitas | Una persona autorizada confirma los datos de la cuenta y vuelve a aprobar el presupuesto |
| Anomalías de permisos, límites de datos o acciones externas | Tareas activas, colas y efectos ya producidos | Seguir el [procedimiento de reversión ante incidentes](/es/guide/learning-paths/team/) existente, sin relajar reglas para ahorrar tiempo |

Tras dejar de enviar nuevas solicitudes, comprueba también si siguen activos los procesos, las tareas Cloud o las colas existentes. Conservar los entregables no revierte los efectos externos ya producidos. Este ejercicio sintético no aporta pruebas de una parada real de procesos ni de un tope efectivo de gasto.

## Cómo leer los registros: primero los fallos, luego los totales

Mantén la estructura de una fila por ejecución de `usage-log/runs.csv`: agrupa una misma tarea mediante `task_id` y relaciona las repeticiones con `retry_of`. No conviertas cada fallo en una nueva tarea independiente exitosa. `starter/runs.csv` es una tabla reducida para practicar, no un sustituto de la plantilla completa.

En la retrospectiva semanal, filtra primero los fallos, las interrupciones, las repeticiones y las modalidades desconocidas. Después evalúa la comparabilidad según la versión de entrada, la dificultad, la etiqueta del modelo y la versión de las reglas. Separa los importes de API por moneda y condiciones de facturación; no mezcles valores comprobados, estimaciones e incógnitas en un solo total. Para las instantáneas de suscripción, considera tanto el restablecimiento de la ventana como las tareas paralelas: no atribuyas directamente la diferencia entre dos instantáneas a una única tarea.

**Ejemplo incorrecto:** «Esta semana hubo tres éxitos, la cuota bajó un poco y el coste fue bajo; repetiremos los fallos hasta que salgan bien». Se pierden el denominador de fallos, las pruebas de facturación y los límites de parada.

**Reescritura:** «Esta semana hubo tres tareas y cuatro rondas: una aceptada, dos fallidas y una pausada. T01 se detuvo al alcanzar el límite y la modalidad de T03 está pendiente de comprobación; no se comunican importes por falta de pruebas de coste. La semana próxima solo completaremos la reproducción del fallo, sin ampliar permisos ni el alcance de la muestra».

## Plantilla de informe semanal y decisión de reanudación

```markdown
# Informe semanal de uso · <fechas de inicio y fin y zona horaria>
- Responsable, alcance de tareas y versiones de entradas/reglas:
- Número de tareas / ejecuciones / repeticiones / aceptadas / fallidas / interrumpidas:
- Criterios de aceptación y muestras no comparables:
- Segundos de espera / minutos de revisión humana / minutos de retrabajo:
- Ventana de suscripción, restablecimiento, tareas paralelas y pruebas de instantáneas:
- Importe de API comprobado y moneda / supuestos de estimación / incógnitas:
- Condiciones de parada alcanzadas, entregables actuales y confirmación de parada de tareas activas:
- Clasificación de causas, cuestiones pendientes y punto de reanudación:
- Continuar/reducir/pausar la semana próxima, ajuste individual, responsable y fecha de retrospectiva:
- Aspectos no probados y carencias de referencia manual:
```

Reanudar no consiste en ampliar el presupuesto: primero, la persona responsable debe leer las pruebas del fallo y elegir entre completar materiales, corregir reglas, dividir la tarea o terminarla manualmente. Después debe definir el nuevo presupuesto, quién revisa y el punto de parada. Si el problema procede de las instrucciones compartidas, revisa el cambio mediante el [proceso de mantenimiento de instrucciones compartidas](/es/guide/team-enterprise/shared-instructions-maintenance/), sin añadir una excepción provisional en cada tarea.

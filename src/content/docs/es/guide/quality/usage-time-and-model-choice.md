---
title: Uso, tiempo y selección de modelos
description: Registra por separado la cuota de suscripción, los costes de API, la espera y las correcciones; elige modelos con tareas comparables sin confundir consumo con calidad.
contentType: guide
audiences: [beginner, creator, developer, team]
level: intermediate
outputs: [csv]
editorialStatus: review
verification:
  kind: source-checked
  checkedAt: "2026-09-18"
  summary: Se cotejaron las explicaciones oficiales de uso, precios de API y facturación del razonamiento; las plantillas y estimaciones son un diseño didáctico, sin mediciones de velocidad, costes ni porcentajes de ahorro de modelos.
  evidence:
    - label: Uso y precios oficiales de Codex
      href: https://learn.chatgpt.com/docs/pricing
    - label: Precios oficiales de API
      href: https://developers.openai.com/api/docs/pricing
    - label: Explicación de los modelos de razonamiento
      href: https://developers.openai.com/api/docs/guides/reasoning
assets:
  - path: /downloads/usage-log/usage-log-1.0.0.zip
    purpose: Dos plantillas para registrar costes y tiempos de ejecución e instantáneas de cuota, con explicación de las fuentes
    license: CC0-1.0
    version: 1.0.0
locale: es
source_locale: zh-CN
source_revision: 'b859055'
translation_status: draft
translated_at: 2026-11-30
---

Primero aclara qué registras: cuánta cuota queda en la cuenta, cuánto cuesta una llamada a la API, cuánto has esperado o cuánto trabajo humano de corrección has invertido. Son magnitudes con unidades distintas y no se sustituyen entre sí.

[Descargar las plantillas de registro](/downloads/usage-log/usage-log-1.0.0.zip) · [Instrucciones para rellenarlas](/downloads/usage-log/README.md)

## Lleva cuatro registros separados

| Indicador | Base del registro | Interpretación errónea habitual |
|---|---|---|
| Cuota de suscripción | Ventana, porcentaje restante y hora de restablecimiento que muestra la interfaz actual | Convertir directamente el porcentaje restante a dólares o a un número fijo de tareas |
| Coste de API | Uso real de esa ejecución, modelo y precio aplicable; cotejar la factura | Sustituir la tarifa de API por el precio de suscripción o tratar una estimación como un cargo real |
| Tiempo de espera | Inicio, fin, colas y reintentos de la misma tarea | Registrar solo el último intento satisfactorio y omitir el tiempo de los fallos |
| Trabajo humano | Medir por separado la revisión y las correcciones | Contar toda la espera del modelo como ahorro de trabajo humano |

La explicación oficial de precios indica que el uso de una tarea depende del modelo, el contexto, el razonamiento, las herramientas y la caché; las estimaciones de mensajes no son límites fijos. La cuota actual es la que indica el panel de uso; en una sesión CLI puedes consultarla con `/status`. El uso mediante API key se factura según las tarifas de API. [Explicación oficial](https://learn.chatgpt.com/docs/pricing)

Las instantáneas de cuota pueden incluir otras tareas y restablecimientos de ventana. No afirmes que una tarea consume siempre un 5 % porque «entre antes y después bajó un 5 %», ni prometas a los lectores cuántas veces más podrán ejecutarla.

## Confirma primero cómo se factura antes de estimar costes de API

Consulta el precio correspondiente al modelo, las categorías de entrada/caché/salida y las condiciones de servicio; después calcula con el uso real. Añade por separado otros conceptos facturables, si los hay. Esta página no mantiene otra tabla fija de precios de modelos. [Precios de API](https://developers.openai.com/api/docs/pricing)

Los Token de razonamiento se facturan como Token de salida. Al contabilizarlos, comprueba si el campo ya incluye el razonamiento para evitar sumarlo dos veces. Coteja también los niveles de razonamiento disponibles con los que admite el modelo concreto. [Explicación de los modelos de razonamiento](https://developers.openai.com/api/docs/guides/reasoning)

Cálculo didáctico: supongamos 10.000 Token de entrada y 2.000 de salida, sin caché ni otros costes, con tarifas **ficticias** de 2 dólares por millón de entrada y 10 dólares por millón de salida. El coste estimado sería de 0,04 dólares. Solo ilustra la conversión de unidades; no corresponde al precio de ningún modelo ni a una factura real.

## Compara configuraciones con el mismo conjunto de tareas

Elige primero un conjunto de tareas con criterios de aceptación claros y establece una referencia con la configuración disponible actualmente. Mantén iguales las entradas, los permisos de herramientas, las instrucciones del proyecto y el método de evaluación; cambia solo un factor principal del modelo o del razonamiento cada vez.

Compara exactitud, límites, evidencias y correcciones, no solo la rapidez de respuesta. Si una configuración más ligera no cumple los criterios de forma consistente, averigua si el fallo procede de información ausente, un alcance ambiguo o razonamiento insuficiente antes de decidir si aumentas el nivel. Una configuración superior no sustituye la comprobación de fuentes ni las pruebas.

Esta es una recomendación de evaluación del manual, no una conclusión experimental de que un modelo concreto siempre gana. Puedes usar directamente los [materiales de comparación de tres grupos de prompts](/es/prompts/comparison-lab/) y las [muestras de evaluación de flujos de trabajo](/es/guide/quality/workflow-evaluation/) para registrar tus observaciones.

## Registra las condiciones de muestreo

La [tabla de ejecuciones](/downloads/usage-log/runs.csv) registra el hash de entrada, la etiqueta real del modelo, el cliente, la configuración de razonamiento, la vía de facturación, los tiempos, los reintentos, los resultados y las evidencias de costes. La [tabla de instantáneas de cuota](/downloads/usage-log/allowance-snapshots.csv) registra aparte las ventanas y las horas de restablecimiento.

Conserva los fallos y las interrupciones; registra por separado la revisión humana y las correcciones. Deja vacíos los campos desconocidos y explícalos: no escribas 0 para aparentar que no hubo consumo. Usa alias de cuentas; los materiales públicos no deben incluir claves, cuentas ni registros privados.

Las tablas descargables actuales no contienen ninguna fila de mediciones reales. Sin una referencia humana comparable no calcules porcentajes de ahorro; sin muestras repetidas no afirmes una ventaja de velocidad estable. Aunque el modelo tarde menos, podría no compensar si exige más correcciones.

## Qué hacer al acercarte al límite

Guarda primero los resultados actuales, los asuntos pendientes y el punto desde el que reanudar. Comprueba si la tarea ha entrado en reintentos repetidos o lee materiales irrelevantes. Reduce el alcance no esencial según el objetivo, manteniendo los criterios de calidad y seguridad; no omitas comprobaciones fundamentales para terminar antes de agotar la cuota.

Si necesitas seguir ejecutando, comprueba tu cuota actual y la vía de facturación antes de elegir. Esta página no cambia automáticamente a facturación de API, compra cuota ni ajusta la cuenta. Los equipos pueden apoyarse en la [ruta piloto de dos semanas](/es/guide/learning-paths/team/) para registrar los motivos de adopción y las condiciones de reversión.

Para consultar los modelos actuales, las diferencias entre puntos de acceso y las recomendaciones por tarea, ve a [selección de modelos: encuentra un punto de partida según la tarea](/es/guide/reference/model-selection/).

Para aplicarlo en equipo, continúa con [límites de coste y uso](/es/guide/team-enterprise/cost-and-usage-guardrails/) y conecta los registros con los presupuestos por tarea, las condiciones de parada y las decisiones del informe semanal; revisa las cuestiones de reglas mediante el [mantenimiento de instrucciones compartidas](/es/guide/team-enterprise/shared-instructions-maintenance/).

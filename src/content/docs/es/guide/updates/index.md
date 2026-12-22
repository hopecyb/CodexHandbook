---
title: Actualizaciones y correcciones del manual
description: Consulta los cambios del manual, los ejercicios afectados y los límites de verificación, y comunica problemas vinculados a una página concreta.
contentType: reference
editorialStatus: review
verification:
  kind: editorial
  checkedAt: "2026-11-30"
  summary: Redactado a partir del contenido actual del repositorio y los registros de ejecución. Es un registro de cambios del manual, no un anuncio de productos de OpenAI ni una confirmación de despliegue público.
locale: es
source_locale: zh-CN
source_revision: 'dc211fe'
translation_status: draft
translated_at: '2026-12-22'
---
Esta página explica qué cambió en el manual, qué operaciones se ven afectadas y hasta dónde llega la verificación. Las fechas corresponden a la preparación del contenido; comprueba la versión del sitio que visitas para conocer el estado real de publicación. Para cambios de capacidades del producto, consulta las fuentes oficiales citadas en cada tutorial.

<span id="twelve-topics"></span>

## 2026-11-30: cómo leer las 12 novedades

No hace falta leerlo todo. Si empiezas, mira las tres primeras; si ya tienes archivos que tratar, elige por tarea. Los seis nuevos paquetes de ejercicios están en sus páginas, sin iniciar sesión ni subir material propio.

| Tipo | Tu problema | Lo que te llevas |
|---|---|---|
| Diagrama | [Al cerrar el chat, ¿qué queda?](/es/guide/foundations/threads-tasks-and-projects/#state-after-close) | Una imagen que distingue historial, directorio de trabajo, commits de Git y resultados en la nube |
| Guía de decisión | [¿Se lo doy a Codex, escribo un script o lo hago yo?](/es/guide/start-here/what-is-codex/#choose-human-script-or-codex) | Separar el paso a delegar según consecuencias, verificabilidad y repetición |
| Referencia de versiones | [Antes lo hacía así: ¿hay que cambiar?](/es/guide/updates/#migration-quick-reference) | Fórmula antigua, clientes afectados y cómo confirmarlo sin lanzar tareas reales |
| Desarrollo | [Arreglar un bug del carrito en Windows](/es/cases/use-cases/software-development/fix-a-bug-with-verification/#powershell-cart) | Comprobar rojo y verde en una copia de trabajo con PowerShell |
| Documentación | [¿Traducción caducada, enlace roto o sentido cambiado?](/es/cases/use-cases/content-creation/refactor-docs-with-review/#translation-drift) | Un registro que separa controles automáticos y juicio humano |
| Lectura | [Dos PDF: ¿qué cláusulas cambiaron de verdad?](/es/guide/files-and-artifacts/pdf-and-documents/#pdf-change-review) | Cambios reales, simples cambios de página y falta de pruebas, por separado |
| Migración | [Pasar de Claude Code o Cursor a Codex](/es/guide/choose-your-client/#agent-import) | Migrar un elemento y comprobar que actúa en el nuevo cliente |
| Archivos | [Ordenar archivos: ¿y si se repiten nombres?](/es/guide/context/file-and-folder-context/#organize-files) | Un plan con vista previa que no sobrescribe, y pasos de recuperación |
| Colaboración | [Convertir lo dicho en la reunión en tareas](/es/cases/workflows/artifact-first-work/#meeting-actions) | Distinguir compromisos, sugerencias y asuntos abiertos sin comprometer a otros |
| Investigación | [¿Quién dijo los 20 comentarios?](/es/cases/use-cases/research-and-learning/#feedback-evidence) | Deduplicar por usuario; conservar causas distintas y opiniones minoritarias |
| Web | [Validar una página de evento sin ratón](/es/cases/build-a-website/#keyboard-event) | Un recorrido de teclado repetible y el registro del foco antes y después |
| Juicio de entrega | [¿Entregarías este resultado tal cual?](/es/guide/quality/definition-of-done/#delivery-verdict) | Decidir primero y luego cotejar los campos clave con las palabras originales |

<span id="migration-quick-reference"></span>

## Antes lo hacía así: ¿hay que cambiar?

Mira primero si el cambio viene de una **versión del producto** o de una **corrección del manual**. La tabla se cotejó a 2026-11-30; no significa que todo saliera ese día. En la CLI, ejecuta `codex --version` y compara con la ayuda de tu cliente. Para consultar un uso no necesitas enviar tareas ni cambiar permisos.

<figure class="workshop-illustration">
  <img src="/illustrations/en/migration-quick-reference.webp" srcset="/illustrations/en/migration-quick-reference-560.webp 560w, /illustrations/en/migration-quick-reference.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Dos planos mecánicos de versiones distintas, uno junto a otro, con un calibre para cotejar el nuevo." loading="lazy" decoding="async">
  <figcaption>Coteja versiones como quien revisa planos: separa la frase antigua, el uso nuevo y tu propio entorno.</figcaption>
</figure>

| Uso o frase antigua | Qué hacer ahora | Entradas afectadas | Cómo confirmarlo |
|---|---|---|---|
| Scripts antiguos usan `codex exec --full-auto` | La CLI 0.147.0 eliminó el parámetro. Si necesitas escribir en el espacio de trabajo, usa `--sandbox workspace-write` según las notas; revisa aparte la política de aprobación y no pases a omitirlas. | Scripts CLI no interactivos; la app de escritorio no tiene línea de comandos que copiar. | Mira las opciones de sandbox en `codex exec --help` en el entorno real del script, sin pasar tarea. Ver las [notas de 0.147.0](https://github.com/openai/codex/releases/tag/rust-v0.147.0). |
| Cambiar de herramienta obliga a mover toda la configuración a mano | Las versiones con importación permiten elegir solo lo necesario; prueba antes una regla sin información sensible. | El Import de escritorio y `/import` de la CLI no son la misma interfaz. | Revisa orígenes y tipos en la vista previa de importación; sin esa entrada, conserva la configuración original. Ver la [actualización del 11 de agosto](https://learn.chatgpt.com/docs/changelog) y los [pasos de migración](/es/guide/choose-your-client/#agent-import). |
| «Renombrar un chat con `/title`», «ver la cola con `codex queue`» | El primero fija el título del terminal; el chat se renombra con `/rename`. El segundo envía un mensaje a una sesión existente; no es una consulta de solo lectura. | Comandos interactivos de la CLI y subcomandos de terminal; no son botones web. **Corrección del manual.** | Teclea `/` en el cuadro de entrada y lee las descripciones; en la terminal solo lee `--thread` y `--message` en `codex queue --help`, sin envíos de prueba. Ver la [lista oficial](https://learn.chatgpt.com/docs/developer-commands?surface=cli). |
| Esperar una ventana de aprobación como prueba de escritura | El espacio de trabajo y los permisos deciden si hace falta aprobación. Mira el archivo o el diff real, no la ventana. | CLI local / app de escritorio; en entornos gestionados rige además la política de la organización. **También es corrección del manual.** | Revisa modo y directorio; tras la tarea, mira el archivo en solo lectura. Ver la [documentación oficial](https://learn.chatgpt.com/docs/agent-approvals-security) y tu [primera tarea](/es/guide/getting-started/run-your-first-task/). |

## 2026-11-30 · Aprobaciones, carpetas de ejercicios y comparativa de funcionalidades

- En la [primera tarea](/es/guide/getting-started/run-your-first-task/), comprueba la carpeta y el archivo antes de enviar la solicitud y revisa las diferencias después. No todas las escrituras muestran una solicitud de aprobación. Consulta los [modos de aprobación y el entorno aislado](/es/guide/cli/approvals-and-sandbox/).
- El [caso del carrito](/es/cases/use-cases/software-development/fix-a-bug-with-verification/) y la [ruta de desarrollo](/es/guide/learning-paths/developer/) parten de la raíz del ejercicio: copia `starter/` a `work/` y ejecuta `work/cart.test.js` antes y después de corregir el fallo. Si ya hiciste la versión anterior, conserva tus cambios y empieza con una copia limpia sin sobrescribir la anterior.
- El [directorio de casos](/es/cases/) explica cómo prepararse; la [ruta inicial](/es/guide/learning-paths/beginner/) enumera solo el material incluido en la descarga. La [comparación de prompts](/es/prompts/comparison-lab/) distingue las 12 ejecuciones observadas de las conclusiones generales de rendimiento.
- La [comparativa de funcionalidades](/es/cases/use-cases/research-and-learning/competitive-feature-matrix/) incluye fuentes sin conexión, una tabla vacía y una respuesta de referencia. De las seis celdas, una tiene pruebas contradictorias y en otra falta información: explica qué permitiría resolver cada duda.
- La [referencia de la CLI](/es/guide/reference/commands/) distingue enviar un mensaje de consultar una cola; los [comandos de barra](/es/guide/reference/slash-commands/) distinguen el título del terminal del nombre del chat. La [revisión de PR](/es/cases/review-a-pr/) usa el nombre declarado en el paquete: `$scoped-review`.

## 2026-09-18: materiales prácticos y límites de verificación

| Cambio | Qué supone para quien lee | Registro de verificación |
|---|---|---|
| El [informe semanal de ventas](/es/cases/analyze-a-spreadsheet/) añade entradas y resultados completos | Descarga 46 filas de datos sintéticos para practicar reembolsos, duplicados y variaciones entre periodos | [Comprobación independiente de cálculos](/downloads/sales-weekly-report/record.md) |
| El [artículo con fuentes](/es/cases/write-an-article/) añade mapa de hechos y materiales contradictorios | Practica mantener lo desconocido sin presentar una entrevista sintética como testimonio real | [Comprobación de fuentes y estructura](/downloads/source-backed-article/validation/record.md) |
| La [presentación](/es/cases/create-a-slide-deck/) ofrece PPTX, PDF y vista previa de ocho páginas | Comprueba el texto editable y el aspecto de las diapositivas; no se garantiza compatibilidad con todo el software | [Registro de software y renderizado](/downloads/article-to-slides/validation/record.md) |
| El [itinerario creador](/es/guide/learning-paths/creator/) y el [itinerario desarrollador](/es/guide/learning-paths/developer/) siguen ahora los resultados | Cada paso tiene materiales, criterios de aceptación y siguiente paso; los desarrolladores pueden anotar pruebas rojas y verdes | [Registro de repetición del itinerario](/downloads/developer-path/run-record.json) |
| [Cuatro tipos de Skill](/es/skills/examples/) ofrecen paquetes descargables completos | Revisión, escritura, investigación y automatización tienen referencias y controles; las muestras de activación no son mediciones de enrutamiento | «Entorno y evidencias de verificación» en cada página detallada |
| La [clasificación de Issues](/es/cases/use-cases/team-automation/issue-triage-suggestions/) corrige esquema y umbral de puesta en marcha | «Tres muestras y 80 % de acuerdo» ya no justifica el lanzamiento; se recomienda revisión humana | [Registro de simulación](/downloads/issue-triage/validation/record.md) |
| La [comprobación de enlaces](/es/cases/use-cases/team-automation/scheduled-link-check/) y la [recuperación de fallos](/es/guide/reference/troubleshooting/failure-recovery-lab/) añaden material ejecutado | Reproduce errores locales y recuperación; enlaces externos, programación real y fallos de inicio de sesión siguen sin probarse | [Registro de recuperación](/downloads/failure-recovery/validation/record.md) |

## 2026-09-18: filtro de casos y navegación por itinerarios

El [directorio de casos](/es/cases/) permite filtrar por tipo de tarea y palabra clave, con URL filtradas que se pueden compartir. Las tarjetas toman resultados y estado de verificación de los metadatos de cada caso. En las versiones de chino simplificado y tradicional, la barra lateral de itinerarios muestra solo el itinerario actual, sus pasos y ayuda relacionada; la vista general para principiantes aparece arriba y los cinco pasos están numerados. Los filtros sin resultados se pueden restablecer. Sin scripts todavía se pueden leer todos los casos.

## 2026-09-18: doce ejecuciones de comparación de prompts

Las [tres comparaciones de prompts](/es/prompts/comparison-lab/) incluyen ahora dos ejecuciones reales de A y B para un informe de ventas, un artículo con fuentes y una corrección de bug, con resultados, duración y puntuaciones por criterio. El [paquete de resultados](/downloads/prompt-comparison-results/prompt-comparison-results-1.0.0.zip) conserva errores de herramientas, campos ausentes en los registros y hashes de rutas anonimizadas. El Agent principal evaluó sin cegamiento, se desconocen las etiquetas reales del modelo y los datos no establecen una tasa general de éxito ni ahorro de tiempo.

## 2026-09-18: ejercicio completo de sitio web

El [caso de construir un sitio web](/es/cases/build-a-website/) incluye requisitos fijos, página HTML inicial, resultado de referencia, plantilla de aceptación y un fallo en el ancla de un botón. La página de referencia se comprobó en escritorio y con 375 px de ancho; se guardaron las correcciones reales y los registros de enlaces. No se afirma que se haya desplegado, conseguido inscripciones ni medido un efecto del modelo.

## 2026-09-18: acceso chino más centrado

La portada agrupa tareas, itinerarios por rol, búsqueda de ayuda y materiales reutilizables, eliminando explicaciones repetidas sobre enfoque y capacidades. La navegación principal en chino simplificado y tradicional destaca tareas, itinerarios y referencias. La hoja de ruta pasa al menú de recursos y la versión móvil usa los mismos accesos.

## 2026-09-18: materiales fijos para principiantes y recuperación

El [itinerario de cinco pasos para principiantes](/es/guide/learning-paths/beginner/) usa un mismo conjunto de materiales sintéticos de un evento, anuncio de referencia, cuatro ejemplos de error y plantillas de revisión y entrega. La práctica avanza de la lectura y edición de un archivo a la restauración real de una copia. El registro del script del autor solo demuestra las operaciones con archivos; no hay evaluación independiente del modelo ni evidencia de que lectores hayan completado el itinerario.

## 2026-09-18: fechas de la hoja de ruta y accesos prácticos

La [hoja de ruta de aplicaciones de IA](/es/ai-roadmap/) distingue ahora artículos académicos, lanzamientos de productos, artículos de ingeniería y temas de proyecto no ordenados por primera publicación. Cada tema ofrece fuentes concretas y un ejercicio. La fecha de un artículo ya no representa la adopción general del sector, ni un control de estructura de un paquete Skill se presenta como prueba de activación en el cliente. Se conservan las URL anteriores; los años y meses históricos no son fechas de eventos actuales. Cada página temática incluye en el texto enlaces a las fuentes y límites de aplicación.

## 2026-09-18: aclaraciones contra malentendidos

- El acceso a precios se llama ahora «Referencia de precios». Las capturas con fuentes en su moneda original se separan de lo desconocido; las estimaciones ya no se usan para ordenar precios globales. Comprueba el precio real del vendedor antes de comprar.
- Las páginas correspondientes explican ahora en el propio texto sus fuentes, límites de aplicación y alcance de las ejecuciones reales. «Ejecutado» solo cubre los scripts y entornos indicados; no es una tasa de fiabilidad de la salida del modelo.
- La [prioridad de instrucciones](/es/guide/context/context-priority/) distingue roles de mensaje, descubrimiento de instrucciones del proyecto y permisos de ejecución. No afirma de forma general que las instrucciones más nuevas o estrictas siempre prevalezcan.
- [SDK](/es/guide/developer-platform/sdk-overview/) y [Webhook](/es/guide/developer-platform/webhooks/overview/) distinguen ejecución local, servicios propios y diseño de callbacks; no presentan interfaces propuestas como contratos oficiales.
- Los [niveles de tarea](/es/prompts/ask-for-a-plan/) distinguen ejecución directa, planificación previa y aprobación de acciones, sin detener cada paso por defecto.

Las páginas correspondientes describen sus fuentes y límites en el texto. Este resumen no es una referencia completa de interfaces.

## Si encuentras un problema en una página

Todas las páginas del manual tienen en el pie un enlace localizado «Comunicar un problema de esta página (borrador en GitHub)». Solo incluye el título y la ruta del sitio, y abre un borrador de Issue público que aún no se ha enviado. Revísalo antes de enviarlo; se necesita una cuenta de GitHub.

Indica la sección, el contenido esperado y actual, el entorno necesario y las pruebas públicas. Elimina claves API, datos de cuentas, rutas privadas, datos de clientes y registros sin anonimizar. El borrador no recopila datos de tareas ni incluye la cadena de consulta de la página.

Si no tienes cuenta de GitHub, copia la ruta y la descripción del problema en una nota local y pide a un colaborador con acceso que lo envíe. No se promete un plazo de respuesta ni se envían mensajes automáticamente.

## Cómo actúan quienes mantienen el manual

Tras reproducir el problema o comprobar las fuentes, registra por qué se aceptó, corrigió o no pudo confirmarse todavía. Si cambia un hecho del producto, actualiza el texto y sus pruebas sin marcar como actualizadas páginas no relacionadas. Si cambia una práctica, sincroniza los materiales fuente, el paquete descargable y el artículo. Si una conclusión anterior deja de ser válida, explica el efecto del método viejo y los pasos de migración en vez de limitarte a decir «contenido mejorado».

Al actualizar esta página, enlaza las páginas afectadas y las fuentes públicas, e indica lo que aún no se ha probado. Es el registro de cambios de un manual comunitario, no las notas oficiales de producto de OpenAI.

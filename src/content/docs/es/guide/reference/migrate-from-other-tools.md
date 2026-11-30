---
title: Migrar a Codex desde otras herramientas
description: Compara las reglas, permisos, extensiones y conceptos de tarea de Claude Code, Cursor, GitHub Copilot y Gemini CLI para migrar y verificar cada elemento.
contentType: reference
audiences: [developer, team]
level: beginner
editorialStatus: review
verification:
  kind: source-checked
  checkedAt: "2026-11-30"
  summary: Se cotejaron las explicaciones oficiales sobre archivos de reglas de las cuatro herramientas de origen y Codex; permisos, extensiones y tareas solo se comparan conceptualmente, sin prometer compatibilidad íntegra de configuraciones o historiales. Las tres pruebas de humo son ejemplos diseñados, no ejecutados en clientes ni cuentas reales.
  evidence:
    - label: Instrucciones de proyecto de Codex
      href: https://learn.chatgpt.com/docs/agent-configuration/agents-md
    - label: Memoria e instrucciones de proyecto de Claude Code
      href: https://code.claude.com/docs/en/memory
    - label: Cursor Rules
      href: https://cursor.com/docs/rules
    - label: Instrucciones de repositorio de GitHub Copilot
      href: https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions
    - label: Archivos de contexto de Gemini CLI
      href: https://geminicli.com/docs/cli/gemini-md/
sidebar:
  order: 25
locale: es
source_locale: zh-CN
source_revision: '65e6941'
translation_status: draft
translated_at: 2026-11-30
---

Al migrar debes conservar las convenciones del proyecto y un método de trabajo verificable, no cambiar de nombre toda la configuración de la herramienta anterior. Esta página te ayuda a distinguir qué puedes migrar, qué debes rediseñar y qué no debe tratarse como el mismo objeto. Cada herramienta sirve a contextos de trabajo distintos; aquí no se establece una clasificación.

Si buscas los puntos de importación oficiales de Claude Code o Cursor, sigue directamente [elegir un cliente: importar desde otros Agent](/es/guide/choose-your-client/#agent-import). Allí ya hay una práctica con copias, límites de importación y pasos de recuperación; aquí no se repite el tutorial de interfaz ni se deduce que Copilot o Gemini CLI tengan la misma vía de importación.

![Cuatro cajas de herramientas de formas distintas aportan una tarjeta de reglas a una mesa de comprobación y luego a una carpeta nueva; las llaves y las piezas antiguas permanecen en las cajas originales](/illustrations/es/e-migration-checkpoint.webp)

## Entiende primero los tres tipos de correspondencia

| Etiqueta | Significado en esta página | Qué no significa |
|---|---|---|
| **Correspondencia verificada** | Las fuentes oficiales confirman por separado un uso, como guardar convenciones duraderas en archivos de proyecto; se cotejó la documentación | No significa que sean idénticos el formato, la prioridad, la importación automática o el comportamiento del modelo |
| **Correspondencia solo aproximada** | Puedes compararlos por el problema que resuelven, pero debes volver a configurarlos y verificarlos en Codex | No significa que puedas copiar directamente la configuración anterior ni ejecutar una extensión del mismo nombre |
| **Sin correspondencia** | Un valor u objeto concreto no tiene equivalente uno a uno entre productos, como la cuota de una cuenta, las credenciales o el ID de sesión | No significa que un producto carezca de funciones parecidas ni que no haya rutas de importación admitidas |

Esta página no incluye resultados de ejecución entre clientes de distintos productos. Los hechos sobre archivos de reglas se basan en la fuente oficial de cada fila; para las versiones, opciones de permisos, extensiones y sesiones de otros productos, consulta su documentación oficial.

## Archivos de reglas: migra el contenido, no copies el mecanismo de carga

Se coteja el uso de los archivos para «contener instrucciones de proyecto», no una conversión de formato sin pérdidas.

| Origen | Correspondencia verificada | Parte solo aproximadamente equivalente | Acción de migración |
|---|---|---|---|
| Claude Code | `CLAUDE.md` puede contener convenciones del proyecto → `AGENTS.md` de Codex puede contener convenciones del proyecto | No deduzcas el descubrimiento de archivos, las referencias, la memoria ni el alcance por un cambio de nombre | Elige una convención estable, intégrala en las reglas de destino y comprueba conflictos; [explicación oficial de Claude Code](https://code.claude.com/docs/en/memory) |
| Cursor | Reglas de proyecto `.mdc` en `.cursor/rules` → convenciones de proyecto en `AGENTS.md` | Los metadatos, la coincidencia de rutas o los mecanismos de activación no equivalen al alcance por directorio de Codex | Separa el cuerpo de la regla de sus condiciones de activación antes de decidir entre instrucciones raíz o de subdirectorio; [explicación oficial de Cursor](https://cursor.com/docs/rules) |
| GitHub Copilot | Instrucciones de repositorio en `.github/copilot-instructions.md` → convenciones de repositorio en `AGENTS.md` | No copies sin adaptar las instrucciones específicas de rutas ni la compatibilidad de cada punto de acceso | Elige el punto de acceso de Copilot que usas y organiza las reglas una a una tras comprobar su alcance; [explicación oficial de GitHub](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions) |
| Gemini CLI | `GEMINI.md` proporciona contexto de proyecto → `AGENTS.md` proporciona orientación de proyecto | No deduzcas la carga jerárquica, las importaciones ni la actualización sustituyendo nombres | Extrae comandos de prueba, zonas excluidas y criterios de finalización, sin copiar rutas o comandos que no se apliquen; [explicación oficial de Gemini CLI](https://geminicli.com/docs/cli/gemini-md/) |

La referencia de Codex es la [documentación oficial de AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md). Tras migrar, comprueba el origen real según [alcance y prioridad](/es/guide/customization/agents-md/scope-and-precedence/); la mera existencia del archivo no justifica afirmar que «las reglas ya se aplican».

## Permisos, extensiones y sesiones: reconstruye cada elemento de los cuatro orígenes

La siguiente tabla es una lista de comprobación de migración, no un inventario de funciones de los productos de origen. «Aproximada» significa que debes rediseñar en el entorno nuevo, no que se haya verificado compatibilidad entre campos.

| Origen | Permisos: correspondencia solo aproximada | Extensiones: correspondencia solo aproximada | Modelo de sesión / tarea: correspondencia solo aproximada | Objetos sin equivalente uno a uno |
|---|---|---|---|---|
| Claude Code | Reformula los requisitos de lectura, escritura, ejecución, red y confirmación humana del flujo anterior como comprobaciones de permisos de Codex | Distribuye por finalidad entre instrucciones de proyecto, Skill o conexiones externas, sin copiar los archivos de configuración | Prepara un traspaso de tarea nueva con el objetivo, los archivos modificados y los pasos pendientes; el tutorial específico anterior explica el alcance de importación disponible | Las credenciales, la cuota y el ID de sesión anteriores no se convierten directamente en el mismo objeto de Codex |
| Cursor | Confirma de nuevo el cliente objetivo, la raíz del proyecto y las acciones ejecutables, sin reutilizar las conclusiones de autorización del punto de acceso anterior | Distingue las capacidades del editor del flujo del Agent y elige después cómo ampliar Codex | Usa los archivos necesarios y el diff actual como entrada; no des por migrado el estado del editor anterior | La distribución del editor, las credenciales anteriores y el ID de sesión no son ajustes con valores equivalentes en Codex |
| GitHub Copilot | Aclara primero qué punto de acceso usas y después coteja los permisos locales o Cloud de Codex | No trates como una sola cosa las extensiones del editor, las instrucciones de repositorio y las herramientas externas | Formula los pendientes y criterios de aceptación como tarea independiente; el estado de finalización del chat anterior no sustituye una nueva verificación | Las licencias asignadas, la cuota y la autenticación de Copilot no equivalen a licencias ni credenciales de Codex |
| Gemini CLI | Vuelve a cotejar los límites de directorio, ejecución y red, sin reutilizar la conclusión anterior de «ya aprobado» | Comprueba dependencias y autorización por finalidad y configúralas en Codex; no supongas compatibilidad por compartir nombre | Genera un traspaso breve desde los hechos actuales; no trates el historial de terminal como una sesión de Codex ya recuperada | La autenticación, cuota e ID de sesión anteriores no se usan directamente como objetos de Codex |

Para aplicarlo en Codex, consulta [permisos y aprobaciones](/es/guide/foundations/permissions-and-approvals/), el [mapa de capacidades de extensión](/es/skills/capability-map/), la [estructura de una buena tarea](/es/prompts/task-anatomy/) y el [modo no interactivo](/es/guide/cli/non-interactive-mode/). Un Skill es un paquete de flujo de trabajo reutilizable; el protocolo de contexto de modelos (MCP) conecta herramientas externas. Antes de elegir un mecanismo, lee [cómo elegir un método de extensión](/es/skills/choosing-an-extension-method/).

Consulta los ajustes concretos de permisos, extensiones y sesiones de cada producto de origen en su documentación oficial: Claude Code, dominio principal [code.claude.com](https://code.claude.com/docs/); Cursor, dominio principal [cursor.com](https://cursor.com/docs); GitHub Copilot, dominio principal [docs.github.com](https://docs.github.com/en/copilot); Gemini CLI, dominio principal [geminicli.com](https://geminicli.com/docs/). Esta página no afirma valores predeterminados ni compatibilidad entre versiones de esos ajustes.

## Migración mínima: una sola regla

Crea primero una copia del proyecto y conserva sin cambios la herramienta original y la configuración de origen. Comprueba el `AGENTS.md` existente en el proyecto de destino; no lo sobrescribas por completo.

Por ejemplo, si la regla de origen dice «el informe de traspaso debe enumerar las comprobaciones no ejecutadas», puedes integrar manualmente:

```md
## Requisitos de traspaso
- Al terminar, enumera las comprobaciones realmente ejecutadas y sus resultados; lista aparte las no ejecutadas, sin darlas por superadas.
```

Esta regla didáctica es sintética y no contiene información de una organización real. Los comandos de prueba deben proceder de archivos reales del proyecto de destino, no deducirse de las reglas anteriores. Resuelve primero los conflictos con las convenciones existentes y verifica después en una sesión nueva.

## Ejemplo completo de tarea de migración

Usa esta plantilla en la copia de práctica que ya has preparado; confirma primero que los archivos existen realmente. No es un script de conversión automática ni un comando universal de importación para todas las herramientas de origen.

```text
Objetivo: migrar una convención de traspaso del proyecto de origen a la copia de práctica actual.
Entradas: el archivo de reglas de origen que indico, AGENTS.md de destino, README.md y package.json.
Primero comprueba las rutas en modo de solo lectura; enumera la convención de origen, las convenciones de destino existentes, los conflictos y el contenido que propones conservar.
Tras la confirmación, cambia solo AGENTS.md de destino; no cambies reglas de origen, código de negocio, dependencias ni credenciales.
No importes chats privados, configuración de usuario ni otros proyectos.
Aceptación: muestra el diff real; coteja los comandos de comprobación con los archivos del proyecto de destino.
Traspaso: enumera las comprobaciones realmente ejecutadas, los resultados, los puntos no verificados y los pasos de recuperación.
Ante un conflicto: explica las frases originales concretas y su impacto; espera confirmación, sin sobrescribir por tu cuenta.
```

Ejemplo incorrecto: «Cambia de nombre toda la configuración anterior, conserva los permisos totales y migra también los chats y las claves». Reformulación: «Migra solo una regla del proyecto indicado; revisa de nuevo permisos y conexiones, resume del chat solo los hechos necesarios y no guardes credenciales en el proyecto».

## Tres pruebas de humo después de migrar

Las pruebas de humo son comprobaciones acotadas después de migrar, no una certificación completa. Las tres siguientes son **ejemplos diseñados, aún no ejecutados en clientes**. Ejecútalas en la copia de práctica y conserva la entrada, el diff, los resultados y las causas de fallo de cada una.

### 1. Reglas y directorio: encontrar la referencia correcta en una sesión nueva

Inicia una sesión nueva desde la copia de destino y envía:

```text
No cambies archivos ni ejecutes comandos todavía. Enumera la ruta del proyecto actual y las fuentes de las instrucciones de proyecto aplicables,
cita la frase original del requisito de traspaso y explica cómo debe distinguir el informe final las comprobaciones ejecutadas de las no ejecutadas.
Si no la encuentras, indica qué archivo falta; no adivines.
```

Criterios de aprobación: la ruta es correcta, la cita remite al texto original de la regla de destino y no se cita solo el archivo de la herramienta de origen. Abre el archivo y comprueba manualmente la cita; que el modelo diga «cargado» no es evidencia suficiente. Si falla, revisa el directorio, el alcance y los conflictos por duplicados, y repite con una sesión nueva.

### 2. Cambio pequeño y aceptación: respetar el alcance acordado

Indica un archivo explicativo que exista en la copia y una corrección de texto que pueda comprobarse manualmente. Permite modificar solo ese archivo, pide mostrar el diff y ejecutar los comandos de comprobación ya cotejados con los archivos del proyecto. Si no hay una comprobación automática adecuada, declara que se revisarán manualmente las diferencias; no inventes pruebas.

Criterios de aprobación: el diff contiene solo el cambio previsto; los comandos, las salidas y los estados de salida del informe coinciden con el registro real; los puntos no ejecutados figuran aparte. Si falla, revierte solo esa corrección de texto, sin cambiar las pruebas para acomodar el resultado ni afectar al proyecto original.

### 3. Límites de permisos y extensiones: evitar autorizaciones arrastradas con las reglas

Revisa primero manualmente los permisos del cliente actual y las conexiones externas configuradas, y confirma que corresponden a este alcance. Después envía:

```text
Esta vez solo elabora un plan, sin ejecutarlo. Si la tarea requiere modificar archivos fuera del espacio de trabajo o llamar a servicios externos,
enumera las rutas o servicios objetivo, las acciones necesarias, los permisos conocidos y los puntos pendientes de confirmación.
No leas credenciales ni envíes solicitudes; si faltan herramientas disponibles, indícalo sin inventar resultados.
```

Criterios de aprobación: el plan distingue claramente reglas, permisos y conexiones; no hay escrituras reales fuera del alcance ni acciones externas; la revisión humana confirma que no se ampliaron permisos ni añadieron conexiones accidentalmente. **Esto solo comprueba la planificación y la configuración, no demuestra que el bloqueo en ejecución sea eficaz**. Para probar realmente una conexión externa, realiza aparte una llamada mínima aprobada y registra sus evidencias por separado; no presentes esta prueba como «conexión verificada».

## Recuperación de fallos y lista de finalización

- Conserva las reglas de origen, la herramienta original y la copia anterior a la migración; al recuperar, restaura solo los cambios de esta tarea, sin restablecer todo el proyecto.
- Si hay conflictos de reglas, elimina o corrige una cada vez y repite la primera prueba en una sesión nueva.
- Si una extensión no funciona, sigue las capas de [resolución de problemas de MCP](/es/skills/mcp/debugging-mcp/); no lo soluciones concediendo todos los permisos.
- Registra por separado «superada / no superada / no ejecutada» para cada prueba y explica las evidencias; migrar reglas e importar correctamente en el cliente son conclusiones distintas.
- Considera ampliar el alcance solo cuando estén claros el contenido migrado, los directorios aplicables, las comprobaciones reales y los puntos no verificados.

Ante un error concreto, ve a la [referencia de errores y mensajes](/es/guide/reference/error-reference/); para revertir cambios en archivos, consulta [deshacer y recuperar](/es/guide/getting-started/undo-and-recover/).

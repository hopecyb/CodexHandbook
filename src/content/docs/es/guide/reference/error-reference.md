---
title: Referencia de errores y mensajes
description: Clasifica los fallos habituales con reproducciones mínimas, criterios de diagnóstico y correcciones de una sola variable, sin mantener una tabla de códigos de error sin confirmar.
contentType: reference
editorialStatus: review
verification:
  kind: source-checked
  checkedAt: "2026-11-30"
  summary: Se leyeron los temas de resolución de problemas del sitio y se ejecutaron localmente codex --help, codex exec --help y codex --version (0.162.1); no se reprodujeron incidentes de autenticación, red, Cloud ni MCP, ni se tratan las categorías de síntomas como textos de error fijos.
  evidence:
    - label: Resolución de problemas de CLI
      href: /guide/cli/troubleshooting/
    - label: Modo no interactivo
      href: /guide/cli/non-interactive-mode/
    - label: Resolución de problemas de MCP
      href: /skills/mcp/debugging-mcp/
sidebar:
  order: 100
locale: es
source_locale: zh-CN
source_revision: 'a2ed8d4'
translation_status: draft
translated_at: 2026-11-30
---

Esta página te ayuda a elegir la siguiente comprobación a partir de un registro de fallo. Salvo los mensajes de terminal identificados expresamente, las tablas contienen **categorías de síntomas, no textos de error cuya aparición esté garantizada**; no deduzcas de ellas códigos de salida fijos ni significados de errores del servidor.

## Conserva primero una reproducción mínima

Registra el cliente, la versión, el sistema, el directorio de trabajo, la entrada, el error literal y el resultado esperado. Conserva solo la tarea mínima que desencadena el problema; elimina de los registros las credenciales y el contenido privado.

Puedes empezar con comprobaciones de ayuda locales que no llaman al modelo:

```sh
codex --version
codex --help
codex exec --help
```

Durante esta edición se ejecutaron realmente las tres órdenes: la versión mostró `codex-cli 0.162.1`, ambas ayudas mostraron su uso y las tres terminaron con código de salida 0. El Sandbox también mostró una advertencia porque no pudo crear PATH aliases; que la ayuda funcione no demuestra que la instalación, el inicio de sesión o las tareas del modelo funcionen por completo. Las reproducciones de fallos siguientes son **comprobaciones sugeridas; no se provocaron incidentes en cuentas reales**.

## Instalación, directorios, parámetros y configuración

| Mensaje o síntoma | Reproducción mínima / entrada de comprobación | Criterio de diagnóstico | Corrección y nueva comprobación |
|---|---|---|---|
| `command not found: codex` | Abre una terminal nueva y ejecuta `codex --help` | El shell aún no encuentra el comando; no es un fallo de una tarea del modelo | Coteja el método de instalación y `PATH` según [instalar CLI](/es/guide/getting-started/install-cli/) y vuelve a ejecutar la misma ayuda |
| La ayuda funciona, pero no encuentra archivos o modifica otro proyecto | Comprueba en una copia de práctica el directorio actual y la ruta relativa de un archivo conocido | Si el directorio de inicio es realmente el proyecto objetivo y si el archivo existe | Entra en el directorio correcto; la ayuda local confirma que `-C` / `--cd <DIR>` permite indicar la raíz de trabajo. Consulta [resolución de problemas de CLI](/es/guide/cli/troubleshooting/) |
| No reconoce un parámetro | Compara el comando original con `codex --help` y `codex exec --help` | A qué punto de acceso pertenece el parámetro y si la versión local lo enumera | Conserva solo los parámetros de la ayuda local; no copies los de otras herramientas o versiones. Consulta [modo no interactivo](/es/guide/cli/non-interactive-mode/) |
| Inicio o carga anómalos tras cambiar la configuración | Conserva una copia previa y compara solo el último cambio de configuración | Si coinciden la jerarquía del archivo, la sintaxis y las opciones admitidas en la versión actual | Revierte ese único cambio y añade las opciones una a una según los [fundamentos de configuración](/es/guide/customization/configuration/config-basics/); no borres todo el directorio de configuración |

Esta es la estructura mínima de comando confirmada por la ayuda local; **solo se comprobaron los parámetros, no se ejecutó la siguiente tarea del modelo**. Úsala tras confirmar que el directorio actual es una copia de práctica:

```sh
codex exec --cd . --sandbox read-only "Lee README.md, resume su finalidad y cita frases originales; no modifiques archivos ni accedas a la red."
```

«No modificar» en lenguaje natural es una restricción de la tarea; `--sandbox read-only` es un límite de ejecución. Ninguno equivale a cortar toda comunicación con el servicio del modelo. Para los límites de red, consulta [Sandbox y red](/es/guide/foundations/sandbox-and-network/).

## Autenticación, uso y permisos

| Mensaje o síntoma | Reproducción mínima / entrada de comprobación | Criterio de diagnóstico | Corrección y nueva comprobación |
|---|---|---|---|
| Falla el inicio de sesión o la autenticación | Comprueba `codex login status` según la página de autenticación del sitio y registra el mensaje sin datos sensibles | Si el comando está instalado y si la identidad actual corresponde al punto de acceso previsto | Sigue [inicio de sesión y autenticación](/es/guide/getting-started/sign-in-and-authentication/); no incluyas Token en los registros |
| Tras iniciar sesión sigue sin haber acceso o aparece un límite de uso | Consulta la cuenta, el espacio de trabajo, el plan y los avisos de uso actuales | Si se trata de acceso o cuota y no de instalación | Rigen la página de la cuenta y la política del administrador; consulta [cuentas y acceso](/es/guide/getting-started/account-plans-and-access/), sin reinstalar repetidamente |
| Se deniega una escritura o llamada a herramienta | Conserva en una copia el paso denegado, la ruta objetivo y la descripción actual de permisos, sin ampliar la prueba | Si se debe a un límite de archivos, una aprobación denegada o una política de la organización | Limita la tarea a rutas permitidas o detén la acción; consulta [permisos y aprobaciones](/es/guide/foundations/permissions-and-approvals/) y [aprobaciones y Sandbox en CLI](/es/guide/cli/approvals-and-sandbox/) |
| Falla el acceso a la red | Registra el dominio que requiere la acción fallida y su fase, sin probar sitios ajenos | Poder escribir archivos no implica permiso de red; distingue también entre ejecución local, Cloud y servicios externos | Consulta [Sandbox y red](/es/guide/foundations/sandbox-and-network/) o [acceso a Internet en Cloud](/es/guide/web-and-cloud/internet-access/), sin eliminar directamente todos los límites |

La referencia para `codex login status` es la página de autenticación del sitio; no se ejecutó en esta edición ni se leyeron credenciales. Coteja los códigos de estado del servicio junto con el cuerpo de la respuesta y la documentación oficial; esta página no atribuye a un número una única causa.

## Cloud, extensiones y resultados de tareas

| Mensaje o síntoma | Reproducción mínima / entrada de comprobación | Criterio de diagnóstico | Corrección y nueva comprobación |
|---|---|---|---|
| Cloud no accede al repositorio | Elige un objetivo al que deberías tener acceso y registra, sin datos sensibles, la fase de autorización del repositorio | Si falla la conexión al repositorio o la preparación del entorno | Coteja la autorización según [conectar GitHub](/es/guide/web-and-cloud/connect-github/) y consulta después [resolución de problemas de Cloud](/es/guide/web-and-cloud/troubleshooting/) |
| Faltan variables o dependencias en Cloud | Compara los nombres de variables requeridos, la fase de configuración y los registros, sin imprimir valores | Si hay discrepancias de nombre, alcance o preparación del entorno | Corrige un elemento según [Secrets y variables](/es/guide/web-and-cloud/secrets-and-variables/) y reintenta la misma tarea |
| Falla crear un PR o hacer push | Conserva la rama objetivo y el rechazo original, sin repetir el push | Puede afectar a permisos del repositorio, protección de ramas o requisitos del proceso | Coteja [crear Pull Requests](/es/guide/web-and-cloud/create-pull-requests/); no cambies las protecciones para eliminar el error |
| MCP no arranca, faltan herramientas o hay un tiempo de espera agotado | Mantén solo un servidor en estudio cada vez y registra la ruta del comando, el registro de inicio y la fase de conexión | Distingue las capas de configuración, transporte, autenticación y ejecución de herramientas | Valida cada capa según [resolución de problemas de MCP](/es/skills/mcp/debugging-mcp/); una dependencia ausente y un tiempo de espera agotado no son el mismo fallo |
| Contexto confuso o restricciones omitidas | Abre una tarea nueva con una entrada y un objetivo claro | Si la nueva tarea también falla y si el contexto anterior contiene conflictos | Prepara un traspaso breve; consulta [mantener el foco](/es/guide/context/keep-context-focused/) y [compactación](/es/guide/context/compaction/) |
| exec termina con estado distinto de cero, o la respuesta anuncia éxito pero el resultado no cumple | Guarda el comando, el estado de salida, los registros y los entregables reales; realiza una comprobación independiente | Distingue el fallo del proceso del incumplimiento de criterios del contenido; no mires solo la respuesta final | Consulta [modo no interactivo](/es/guide/cli/non-interactive-mode/) y [verificación y revisión humana](/es/guide/foundations/verification-and-human-review/); corrige solo el elemento localizado mediante evidencias |

## Ejemplo de registro completo y reformulación de errores

Esta es una plantilla de informe sintética, no el registro de un incidente real de esta edición:

```text
Punto de acceso y versión: CLI; anota la salida real de codex --version
Sistema y directorio: anota el sistema; el directorio actual es una copia de práctica
Entrada mínima: README.md; solo resumir su finalidad, sin escribir archivos
Comando: pega el comando realmente ejecutado, sin credenciales
Esperado: citar frases originales de README.md
Real: pega el error literal, el estado de salida y la fase; si no arrancó, indícalo
Cambio reciente: solo se cambió el directorio de inicio
Nueva comprobación: vuelve a la copia correcta y reintenta; registra el resultado, no «debería pasar»
```

Ejemplo incorrecto: «Si falla un permiso, cambia al modo de permisos totales, cambia el modelo, reinstala y borra la configuración». Reformulación: «Conserva el error y confirma primero el objetivo rechazado y la política vigente; ajusta solo el alcance de la tarea y reintenta la misma entrada mínima».

## Aceptación y recuperación tras la corrección

1. Reintenta la entrada mínima original en las mismas condiciones y comprueba el resultado esperado, no solo que desaparezca el error.
2. Registra el único cambio, el comando, el estado de salida, los entregables y los puntos no verificados. Marca como «no ejecutadas» las comprobaciones que no ejecutaste.
3. Si no funciona, restaura la configuración recién cambiada o la copia de práctica, sin sobrescribir el trabajo previo del usuario; para recuperar archivos, consulta [deshacer y recuperar](/es/guide/getting-started/undo-and-recover/).
4. Si aún no localizas la causa, lleva el registro sin datos sensibles a los [recursos oficiales](/es/guide/reference/official-resources/) o vuelve a la [clasificación por síntomas](/es/guide/reference/troubleshooting/).

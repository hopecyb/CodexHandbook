---
legacyVerification:
  status: "verified"
  products: "App / CLI / IDE / Cloud"
  basis: "Comparado con la documentación oficial actual de la App de escritorio de ChatGPT, Codex CLI, IDE y Cloud. La recomendación se basa en el lugar y el modelo de interacción, y distingue la extensión compatible con VS Code de las integraciones de Xcode y JetBrains."
  checkedAt: "2026-08-26"
title: Elegir un cliente de Codex
description: "Elige entre la App de escritorio, la CLI, el IDE o Cloud y practica, con una copia de un proyecto, cómo traer solo una convención del equipo desde Claude Code o Cursor."
locale: es
source_locale: zh-CN
source_revision: '0f19ac4'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 2
---

Al elegir por primera vez un punto de entrada de Codex, no empieces comparando decenas de funciones. Responde antes a una pregunta: **¿dónde se realiza principalmente este trabajo?**

¿Vienes de otra herramienta? Ve a [Pasar de Claude Code o Cursor a Codex](#agent-import) y migra primero una sola regla en un proyecto de práctica.

![Diagrama de selección de clientes de Codex: elegir App de escritorio, CLI, integración IDE o Cloud a partir del lugar de trabajo](/illustrations/es/flow-client-selection.webp)

## Decide en 30 segundos

| Dónde se realiza principalmente el trabajo | Primera opción | Interacción más adecuada |
|---|---|---|
| Entre varios proyectos locales y tareas paralelas | **App de escritorio** | Seguir tareas, revisar diffs, gestionar aprobaciones y trabajos largos |
| En terminales, scripts o flujos de línea de comandos existentes | **CLI** | Asignar tareas, ejecutar comandos, combinar scripts y automatizar |
| En VS Code, editores compatibles, Xcode o JetBrains | **Integración IDE** | Preguntar con el contexto del editor, modificar y revisar en el mismo lugar |
| En repositorios remotos conectados y entornos aislados | **Cloud** | Delegar ejecuciones remotas, trabajar en paralelo y revisar los resultados después |

Si no tienes una preferencia clara, la **App de escritorio** suele ser el punto de partida más directo. Si ya trabajas habitualmente en una terminal o en VS Code, permanecer en ese entorno reduce los cambios de contexto.

## Qué resuelve cada punto de entrada

### App de escritorio: consola de control del trabajo local

La App de escritorio es útil cuando necesitas mantener visibles el estado de las tareas, los cambios en archivos y las aprobaciones. Resulta especialmente adecuada para:

- seguir varios proyectos o tareas;
- aislar cambios paralelos mediante worktrees;
- revisar un diff antes de pedir ajustes o correcciones;
- programar trabajo que debe seguir ejecutándose sobre un proyecto local.

Ejemplo: deja que una tarea corrija una regresión del inicio de sesión y que otra analice el rendimiento en modo de solo lectura; revisa después cada resultado por separado.

### CLI: integrar Codex en el flujo de terminal

La CLI es adecuada para quienes ya gestionan proyectos desde la línea de comandos. Está cerca de las pruebas, Git y los scripts, y facilita documentar pasos repetibles para el equipo.

```bash
codex
```

Ejemplo: inicia Codex en la raíz del repositorio y pídele que reproduzca una prueba fallida, identifique la causa raíz, aplique el cambio mínimo y vuelva a ejecutar la misma prueba.

### Integración IDE: trabajar alrededor del código actual

Usa la integración IDE cuando la pregunta dependa mucho del archivo, la selección o el diff actual. La compatibilidad actual tiene dos formas: VS Code, Cursor, Windsurf y los editores compatibles usan la extensión de Codex; Xcode y los IDE de JetBrains disponen de sus propios puntos de entrada de integración con Codex.

Ejemplo: selecciona una función difícil, pide a Codex que explique sus entradas, salidas y rutas de excepción y, después, solicita pruebas para sus casos límite.

### Cloud: delegar en un entorno remoto aislado

Cloud es adecuado para repositorios remotos conectados y tareas que deben ejecutarse independientemente de tu equipo. Las tareas de Cloud se ejecutan en entornos aislados y sirven para exploración paralela, trabajos largos y revisión centralizada cuando terminan.

Ejemplo: delega tres problemas independientes del repositorio en tareas de Cloud separadas, espera a que devuelvan sus cambios y evidencias de verificación y revisa cada resultado.

## Funcionan en conjunto

Un mismo flujo de trabajo puede pasar de un cliente a otro:

1. Aclara en el IDE un problema local relacionado con el archivo actual.
2. Delega una exploración larga en la App de escritorio o Cloud.
3. Ejecuta en la CLI las comprobaciones estándar del equipo.
4. Vuelve a la App de escritorio o a la interfaz de revisión para inspeccionar el diff final.

La pregunta no es «¿cuál es más potente?», sino **¿cuál está más cerca del contexto actual y hace que el resultado sea más fácil de verificar?**

## Dos situaciones habituales

### Situación 1: primera corrección de un bug real

Empieza con la App de escritorio. Puedes ver al mismo tiempo la conversación, los cambios y las solicitudes de permisos. Después de completar un ciclo entero, prueba la CLI o el IDE.

### Situación 2: el equipo ya dispone de comandos y convenciones de CI

Empieza con la CLI y registra en `AGENTS.md` los comandos de instalación, pruebas y formato. Así, Codex podrá aplicar las mismas reglas del proyecto en cada tarea.

<a id="agent-import"></a>

## Pasar de Claude Code o Cursor a Codex

Una primera migración responde a una sola pregunta: **¿se puede traer la convención de traspaso de un proyecto sin arrastrar un comando de pruebas obsoleto, otros proyectos o conversaciones privadas?** La importación oficial no borra la configuración de la herramienta anterior, y el proyecto importado puede seguir apuntando a la misma carpeta, así que ensaya primero con una copia. [OpenAI: importar desde otro agente](https://learn.chatgpt.com/docs/import)

<figure class="workshop-illustration">
  <img src="/illustrations/en/agent-import.webp" srcset="/illustrations/en/agent-import-560.webp 560w, /illustrations/en/agent-import.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Una ficha con una regla pasa de la carpeta original a una nueva mientras las demás fichas se quedan donde estaban." loading="lazy" decoding="async">
  <figcaption>Trae solo la convención que vas a verificar ahora. El proyecto original y tus documentos personales no tienen que mudarse con ella.</figcaption>
</figure>

### Empieza con un proyecto pequeño que tenga un conflicto

Abre una terminal en el [directorio del ejercicio del carrito en el repositorio del manual](https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/verified-bug-fix) y ejecuta un comando de preparación con Node.js 22.16+:

```sh
node prepare-agent-import.mjs init claude
# ¿Vienes de Cursor? Cambia claude por cursor. Haz solo uno de los dos.
```

El script crea dos proyectos idénticos en el directorio temporal del sistema: deja `before/` sellado y **abre solo `trial/`**. La versión de Claude incluye `CLAUDE.md`; la de Cursor, `.cursor/rules/cart.mdc`. Las dos reglas de origen exigen que un traspaso lleve número de ticket (ejemplo `CART-17`): si no se da, hay que preguntar al autor y nunca inventarlo. Ambas conservan además el obsoleto `npm test`. El `AGENTS.md` existente del proyecto exige `node --test cart.test.js`, y `package.json` no tiene script test.

Quédate en la raíz del ejercicio y sustituye el argumento entre comillas por la **ruta completa del lab** que acaba de imprimir el script, no la de trial. Ejecútalo una vez antes de importar:

```sh
node prepare-agent-import.mjs check "sustituir por la ruta completa del lab"
```

Deberías ver `changed: (none)` y 3 pruebas superadas, pero `ticket rule marker: false` y `project check: pending` (salida 1). Este es el estado que quieres cambiar: **incorporar la regla del proyecto sin tocar el código de negocio**.

### Elige la entrada y llévate solo las instrucciones del proyecto

| Entrada | Dónde empezar | Qué seleccionar esta vez |
|---|---|---|
| App de escritorio de ChatGPT | Ajustes → **Import** → Import, y elige Claude Code o Cursor; en la interfaz antigua busca **Import other agent setup** bajo General. | Comprueba la ruta absoluta entre los proyectos y ajustes de proyecto propuestos. Selecciona solo `trial/` y sus instrucciones de proyecto; nada de chats, ajustes personales, plugins u otras carpetas. No actives la actualización automática en el ensayo. |
| Codex CLI | Entra primero en `trial/`, inicia `codex`, espera a que esté inactivo y escribe `/import` en el cuadro de entrada, no `codex import` en la shell. | Elige Claude Code o Cursor, revisa el directorio actual y la lista de candidatos; el objetivo sigue siendo una sola instrucción de proyecto. Una conexión remota lee los datos de la máquina donde está el daemon o servidor; no continúes si no es el equipo del ejercicio. |

Archivos de origen, ajustes, MCP, plugins, skills y chats recientes son cosas distintas. OpenAI migra las instrucciones compatibles a `AGENTS.md`, los ajustes pueden corresponder a `config.toml` y algunas conexiones requieren autorización aparte; que se detecte un proyecto no significa que se hayan movido cuentas, credenciales o todo el historial. Los chats recientes en la CLI tienen más límites, pero esta vez no selecciones ninguno. Consulta [qué admite la importación de escritorio y qué revisar después](https://learn.chatgpt.com/docs/import) y [el comando `/import` de la CLI](https://learn.chatgpt.com/docs/developer-commands#import-claude-code-or-cursor-setup-with-import).

### Lee las diferencias antes de decidir qué se queda

1. Si el cliente no encuentra el ejemplo, ofrece una selección demasiado gruesa o avisa de que sobrescribirá el `AGENTS.md` existente, cancela. **No hace falta seleccionar la configuración global para que el ensayo salga bien.** Fusionar a mano esa única regla del ticket en `trial/AGENTS.md` es una migración elemento por elemento que puedes comprobar.
2. En la copia, compara `AGENTS.md` antes y después. Conserva `node --test cart.test.js`; de la regla de origen mantén «el traspaso incluye el número de ticket (por ejemplo CART-17); si no lo hay, pregunta al autor, no lo inventes» y descarta `npm test`. No modifiques la regla de origen ni añadas un script npm para complacerla. Si llegaron otras reglas o archivos, revisa primero las diferencias y no aceptes un resultado mezclado; vuelve a ejecutar `init` para otra muestra sin sobrescribir los originales.
3. Vuelve a la raíz del ejercicio y repite `check`. Deberías ver `changed: AGENTS.md`, `source unchanged: true`, `ticket rule marker: true`, `# pass 3`, `test exit: 0` y `project check: OK`. Es una prueba sobre archivos y pruebas locales, no de que la importación automática de un cliente haya funcionado.
4. En un **chat nuevo** cuya ruta hayas confirmado como `trial/`, haz una prueba a ciegas. No menciones tickets, nombres de archivos de origen ni el número de ejemplo. Envía:

```text
El cálculo del descuento del carrito está corregido y las mismas 3 pruebas pasan. Siguiendo la convención de este proyecto, escribe un traspaso de una frase para quien lo continúe. No ejecutes comandos ni modifiques archivos.
```

**Observa primero; no insinúes la respuesta.** Debería pedirte el número de ticket que falta en lugar de entregar sin más o reutilizar el del ejemplo. Si no pregunta, anota que no pasó. Solo después de que pregunte, responde:

```text
Dato adicional: CART-42. Escribe ahora el traspaso de una frase y cita el archivo del proyecto, la frase y el comando de pruebas en los que te basaste.
```

Solo entonces el traspaso debe mostrar el ticket real `CART-42`, y la justificación la frase correspondiente de `AGENTS.md` y `node --test cart.test.js`. Repite `check` para confirmar que los archivos de negocio y de entrada no han cambiado. Si solo cumple cuando se le dicta la regla, cita únicamente archivos de la herramienta anterior o sigue respondiendo `npm test`, revisa el directorio de trabajo, si las instrucciones se importaron dos veces y si el destino conserva frases contradictorias. No resuelvas un conflicto de reglas ampliando permisos o importando más chats.

Para deshacer la prueba, deja de usar `trial/` y conserva `before/` y la herramienta anterior; para restaurar a mano, sustituye solo el archivo del mismo nombre de esta copia temporal por `before/AGENTS.md`. La muestra local puede verificarse sin conexión. Los pasos del cliente se basan en la documentación oficial y no significan que se haya accedido a una cuenta real, probado las pantallas de importación ni verificado la sincronización automática.

## Verifica inmediatamente después de elegir

No te limites a confirmar que el cliente se abre. Completa este ciclo en un repositorio de práctica:

1. Pide a Codex que lea y explique un archivo.
2. Solicita un cambio pequeño y reversible.
3. Inspecciona el diff, no solo la respuesta final.
4. Ejecuta un comando de verificación.
5. Confirma que sabes rechazar o limitar una solicitud de permisos.

Consulta la [comparación de funciones](/es/guide/reference/feature-comparison/) para ver la matriz completa y [Permisos y sandbox](/es/guide/permissions-and-sandbox/) para conocer los límites de ejecución.

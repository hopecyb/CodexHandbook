---
legacyVerification:
  status: verified
  products: CLI
  basis: La documentación de introducción a la CLI de OpenAI Help Center sigue distinguiendo lectura/escritura, ejecución de comandos y límites de sandbox/red según approval modes; esta página se centra en los conceptos de aprobación y sandbox, la interacción y las diferencias de riesgo en escenarios sin supervisión, sin fijar como hechos textos de botones o nombres de modo concretos.
  checkedAt: '2026-11-19'
title: Aprobaciones y sandbox
description: Estrategia de aprobación para shell, escritura en disco y red en la CLI, y cómo el sandbox limita el comportamiento del Agent.
locale: es
source_locale: zh-CN
source_revision: 'c5fe36a'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 60
---

En la CLI el Agent puede **leer archivos, escribir archivos, ejecutar shell y posiblemente conectar a la red**: aprobación y sandbox son la válvula de seguridad entre tú y la automatización. Una mala configuración provoca ventanas frecuentes en modo interactivo, o riesgo descontrolado en CI sin supervisión.

## Contenido de esta página

- Qué pregunta el diálogo de aprobación y cómo elegir
- Cómo el nivel de sandbox afecta a archivos y red
- Cómo alinear la estrategia del equipo entre CLI y `AGENTS.md`

## Qué controlan aprobación y sandbox por separado

Puedes recordarlo así:

- **aprobación** te pregunta: «¿sigo con este paso?»
- **sandbox** lo limita: «aunque siga, ¿hasta dónde puede llegar?»

Juntos influyen en si el uso de la CLI es más conservador o si los límites se abren demasiado.

Base conceptual: [permisos y aprobaciones](/es/guide/foundations/permissions-and-approvals/) · [sandbox y red](/es/guide/foundations/sandbox-and-network/)

## Cómo entender la combinación predeterminada actual

La combinación Auto habitual es `workspace-write + on-request`: la lectura y escritura corrientes y los comandos locales dentro del workspace pueden ejecutarse automáticamente; solo al salir del workspace, acceder a la red o activar otras capacidades restringidas se pide aprobación según la política. Las políticas gestionadas por la organización, los proyectos no confiables y los modos que elijas explícitamente pueden ser más estrictos.

| preset / combinación | Lectura/escritura y comandos corrientes dentro del workspace | Acciones restringidas (fuera del workspace, red, etc.) |
|---|---|---|
| Auto (habitualmente `workspace-write + on-request`) | Normalmente se ejecutan solas | Se pide aprobación o se rechazan según la política |
| Read-only | Se pueden ejecutar acciones de solo lectura; la escritura queda bloqueada | Se piden permisos más amplios o se rechazan |
| Full access | Los límites de archivos, comandos y red se amplían enormemente | Normalmente ya no se depende de aprobaciones paso a paso; úsalo solo en entornos de confianza |
| Configuración gestionada por la organización | Manda la configuración del administrador, que puede ser más estricta que las anteriores | El usuario no puede saltarse los mínimos de la organización |

Las opciones del diálogo de aprobación y su alcance cambian según la versión, las reglas y la política de la organización. **No elijas permitir a largo plazo un comando que no entiendas ni un prefijo demasiado amplio.** Las acciones ya permitidas dentro del sandbox actual normalmente no muestran otra ventana, así que «no apareció ninguna ventana» no equivale a «no hay efectos secundarios».

## Niveles de sandbox (concepto)

| Intención del nivel | Encaja con |
|---|---|
| `read-only` | Revisar código no confiable, comprobaciones de solo lectura |
| `workspace-write` | Repositorio de desarrollo diario; limita la escritura al workspace |
| Full access / danger-full-access | Solo entornos de confianza y tareas que lo necesiten claramente, y conforme a la política de la empresa |

El sandbox puede limitar:

- El alcance de directorios escribibles
- Si puede acceder a otros proyectos de `$HOME`
- Capacidades de subproceso y red

Entrada de configuración: [Configuración de la CLI](/es/guide/cli/configuration/) · Matriz: [Matriz de permisos](/es/guide/reference/permission-matrix/)

## Interactivo frente a no interactivo

| Modo | Característica de aprobación |
|---|---|
| Interactivo `codex` | Estás presente; puedes juzgar uno a uno |
| No interactivo `exec` | No estás; hay que restringir previamente el sandbox y fijar el prompt |

Lectura obligatoria en CI: [Modo no interactivo](/es/guide/cli/non-interactive-mode/) · [Patrones de aprobación humana](/es/cases/workflows/human-approval-patterns/)

Principios recomendados en CI:

- Solo lectura o rutas de escritura limitadas
- Prohibir `curl` arbitrario que suba contenido del repo
- Fallo = salida distinta de cero; conservar logs

## Relación con reglas allow/deny

Las Rules experimentales permiten controlar en [Reglas de permitir y denegar](/es/guide/customization/rules/allow-and-deny-patterns/) si un comando que sale del sandbox es allow, prompt o forbidden. Las Rules no se encargan de todos los permisos de rutas, red o MCP, ni sustituyen al sandbox.

## Errores frecuentes

- En la máquina local, «aprobar automáticamente todo shell» y luego trabajar en el repo del cliente
- Aprobar por error comandos tipo `sudo`, borrar la base de datos o tocar `~/.ssh`
- Usar en CI la misma configuración relajada que en el portátil de desarrollo
- Creer que el sandbox sustituye la revisión de código — evita operaciones erróneas, no la inyección de prompts maliciosos

## Malentendidos frecuentes

### Muchas ventanas no significan que la configuración esté mal

Si estás aprendiendo la CLI, más solicitudes de aprobación suelen ser más seguras: te obliga a entender qué hace cada paso.

Lo que de verdad hay que vigilar es empezar a pulsar «sí» sin leer el contenido, no que pregunte demasiado.

### Relajar una vez no significa que luego sea siempre seguro

Algunos, por comodidad la primera vez, dejan las reglas muy amplias y luego las reutilizan en otros repos y otras tareas.

El problema: el límite de seguridad debe seguir el riesgo de la tarea; no debe darse por bueno esta vez solo porque la anterior fue cómoda.

## Lista de verificación

- [ ] Puedes explicar qué hacía la última solicitud de aprobación
- [ ] Sabes dónde cambiar el nivel de sandbox y reiniciar la sesión
- [ ] La documentación del equipo indica qué comandos están prohibidos y cuáles pueden pasar automáticamente de forma previsible

Al principio, dejar aprobación y sandbox de la CLI un poco conservadores suele ser más estable. Cuando sepas de verdad qué estás abriendo, puedes flexibilizarlos poco a poco.

## Fuentes de referencia
- [OpenAI: Sandboxing](https://learn.chatgpt.com/docs/sandboxing)
- [OpenAI: Agent approvals & security](https://learn.chatgpt.com/docs/agent-approvals-security)

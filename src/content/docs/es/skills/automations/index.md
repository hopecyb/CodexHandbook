---
legacyVerification:
  status: "verified"
  products: "ChatGPT Web / App móvil / App de escritorio; CLI e IDE solo sirven para preparar y probar, sin interfaz de gestión"
  checkedAt: "2026-11-19"
title: Automations y Scheduled tasks
description: Ejecuta en ChatGPT, según un horario o eventos de App compatibles, tareas que ya se han verificado.
locale: es
source_locale: zh-CN
source_revision: 'f31f352'
translation_status: draft
translated_at: '2026-12-22'
---

Las Automations pueden ejecutarse según un horario y, en las cuentas elegibles, también activarse con eventos de App compatibles. Son adecuadas para informes periódicos, seguimientos continuos y flujos de eventos acotados; siguen sin equivaler a un webhook cualquiera ni a una automatización de CI genérica.

![Ilustración: una cinta en bucle bajo un gran reloj y un calendario: una tarea verificada se ejecuta según lo programado y genera un informe que un revisor humano aprueba y puede pausar en cualquier momento](/illustrations/es/automations-schedule.webp)

## Decide primero si es adecuada

| Adecuada | No adecuada |
|---|---|
| Fuentes de entrada estables y resultados revisables | El problema debe redefinirse en cada ejecución |
| Activada por una hora o un intervalo, o por eventos de App compatibles | Webhooks personalizados cualesquiera o eventos del repositorio no compatibles |
| Comprobaciones de solo lectura, resúmenes y borradores | Fusiones desatendidas en la rama principal o eliminaciones masivas |
| Condiciones explícitas para «sin cambios» y para detenerse | Reintentos infinitos después de un fallo |

## Dónde gestionar ahora

- Crea y gestiona en la entrada disponible actualmente en ChatGPT Web, el móvil o la App de escritorio; la entrada concreta depende de la cuenta, el plan y el despliegue.
- Codex CLI y la extensión del IDE no tienen interfaz de gestión de Scheduled; sirven para probar primero prompts, Skills o scripts.
- La App de escritorio permite que la tarea use un proyecto local o un worktree aislado, pero el equipo debe estar encendido, la App en ejecución y el proyecto seguir en el disco.
- Las tareas programadas de Web pueden usar contexto cargado, herramientas conectadas, Skills y Plugins, pero no pueden acceder directamente a carpetas locales.

## Tres límites de activación

| Tipo | Ejemplo | Entrada adecuada |
|---|---|---|
| Activación por hora | Generar un informe cada lunes | Scheduled task |
| Evento de App compatible | PR review, comment, commit update o merge de GitHub; eventos ya admitidos de Gmail, Slack, etc. | Automation / Team Task, según el menú actual del conector |
| Cualquier evento del repositorio o del sistema | Webhooks personalizados, cualquier pipeline de push | CI, GitHub Actions, webhook o SDK |

## En esta sección

- [Guía completa de Scheduled tasks](/es/skills/automations/scheduled-tasks/): elige el modo de ejecución, redacta un prompt duradero y define permisos y aceptación

## Fuentes oficiales

- [OpenAI: Scheduled tasks](https://learn.chatgpt.com/docs/automations)
- [OpenAI: What’s new](https://learn.chatgpt.com/docs/whats-new)

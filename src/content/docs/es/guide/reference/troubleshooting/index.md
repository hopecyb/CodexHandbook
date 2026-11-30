---
title: Índice de resolución de problemas
description: Elige una ruta de diagnóstico según los síntomas, la fase del fallo y las evidencias observables.
contentType: reference
editorialStatus: review
verification:
  kind: source-checked
  checkedAt: "2026-11-30"
  summary: Se contrastaron las páginas del sitio sobre problemas de CLI, autenticación, permisos, Cloud y MCP; esta página orienta por síntomas y no afirma haber reproducido fallos de cuentas o clientes.
  evidence:
    - label: Resolución de problemas de CLI
      href: /guide/cli/troubleshooting/
    - label: Inicio de sesión y autenticación
      href: /guide/getting-started/sign-in-and-authentication/
    - label: Resolución de problemas de Cloud
      href: /guide/web-and-cloud/troubleshooting/
    - label: Resolución de problemas de MCP
      href: /skills/mcp/debugging-mcp/
sidebar:
  order: 110
locale: es
source_locale: zh-CN
source_revision: '2532231'
translation_status: draft
translated_at: 2026-11-30
---

Si tienes un problema y no sabes si investigarlo en App, CLI, IDE o Cloud, usa esta tabla para elegir la siguiente página. Identifica primero **la primera fase que falla**: instalación, inicio de sesión, arranque, ejecución o aceptación. No reinstales, cambies la configuración y sustituyas el modelo a la vez.

## Síntoma → página que consultar

| Síntoma | Evidencias que confirmar primero | Página que consultar | Qué evitar por ahora |
|---|---|---|---|
| No se instala o no se encuentra el comando | Cliente, sistema y método de instalación usados; si CLI muestra la ayuda | [Instalar CLI](/es/guide/getting-started/install-cli/) · [Problemas de escritorio](/es/guide/desktop-app/troubleshooting/) · [Problemas de IDE](/es/guide/ide/troubleshooting/) | Reinstalar todos los clientes a la vez |
| No se inicia sesión o falla la autenticación | Identidad actual, espacio de trabajo, error sin datos sensibles y fase en la que ocurre | [Inicio de sesión y autenticación](/es/guide/getting-started/sign-in-and-authentication/) | Pegar archivos de inicio de sesión o claves |
| Se inició sesión, pero un modelo o función no está disponible | Acceso de la cuenta, plan, rol, uso y políticas del administrador | [Cuentas y acceso](/es/guide/getting-started/account-plans-and-access/) · [Selección de modelos](/es/guide/reference/model-selection/) | Confundir límites de acceso con fallos de instalación |
| Inicio o configuración de CLI anómalos | Versión, salida de ayuda y último cambio individual de configuración | [Problemas de CLI](/es/guide/cli/troubleshooting/) · [Fundamentos de configuración](/es/guide/customization/configuration/config-basics/) | Borrar toda la configuración |
| No se encuentran archivos o se modifica otro directorio | Directorio de trabajo real y ruta relativa de la entrada | [Problemas de CLI](/es/guide/cli/troubleshooting/) | Pedir al Agent que reconstruya entradas ausentes |
| Se deniega escribir archivos u operar con herramientas | Objetivo, acción y configuración de permisos de la denegación | [Permisos y aprobaciones](/es/guide/foundations/permissions-and-approvals/) · [Aprobaciones y Sandbox en CLI](/es/guide/cli/approvals-and-sandbox/) | Conceder todos los permisos para eliminar el aviso |
| Se puede leer y escribir, pero falla la red | Dominio requerido, lugar de ejecución y fase del fallo | [Sandbox y red](/es/guide/foundations/sandbox-and-network/) · [Acceso a Internet en Cloud](/es/guide/web-and-cloud/internet-access/) | Deducir los permisos de red a partir de los de archivos |
| Falla la clonación o preparación del entorno Cloud | Autorización del repositorio y registros de preparación | [Conectar GitHub](/es/guide/web-and-cloud/connect-github/) · [Problemas de Cloud](/es/guide/web-and-cloud/troubleshooting/) | Cambiar directamente el código de negocio |
| Faltan variables en Cloud o falla el PR | Nombres y alcance de variables, rama objetivo y mensaje original | [Secrets y variables](/es/guide/web-and-cloud/secrets-and-variables/) · [Crear PR](/es/guide/web-and-cloud/create-pull-requests/) | Imprimir secrets o quitar la protección de ramas |
| MCP no arranca, no aparecen herramientas o se agota el tiempo de espera | En qué capa fallan la configuración, el inicio, la autenticación y la llamada | [Problemas de MCP](/es/skills/mcp/debugging-mcp/) | Actualizar todos los servidores a la vez |
| Una tarea larga olvida restricciones o tiene contexto confuso | Objetivo actual, archivos necesarios e instrucciones contradictorias o repetidas | [Mantener el foco](/es/guide/context/keep-context-focused/) · [Compactar el contexto](/es/guide/context/compaction/) | Seguir acumulando toda la conversación anterior |
| Termina con un resultado incorrecto o falla exec | Diff real, estado de salida, entregables y comprobación independiente | [Revisar el resultado](/es/guide/getting-started/review-the-result/) · [Modo no interactivo](/es/guide/cli/non-interactive-mode/) · [Depuración de prompts](/es/prompts/prompt-debugging/) | Aceptar el resultado solo porque diga «terminado» |
| Se dañaron archivos o se modificó algo fuera del alcance | Estado previo, trabajo existente y diff de esta tarea | [Deshacer y recuperar](/es/guide/getting-started/undo-and-recover/) | Restablecer todo el espacio de trabajo |
| Tras migrar, las reglas no funcionan o cambian los permisos | Reglas de origen y destino, alcance y diferencias de la migración | [Migrar desde otras herramientas](/es/guide/reference/migrate-from-other-tools/) | Suponer compatibilidad total con solo cambiar nombres |
| No sabes qué punto de acceso elegir ni cómo se factura | Lugar de trabajo y métodos de inicio de sesión y facturación | [Elegir un cliente](/es/guide/choose-your-client/) · [Preguntas frecuentes](/es/guide/reference/faq/) | Confundir la elección de herramienta con corregir un fallo |

## Del registro mínimo a la comprobación de una sola variable

Ejemplo mínimo: «CLI muestra la ayuda; al leer `README.md` desde la copia de práctica indica que no encuentra el archivo». Comprueba primero el directorio en lugar de volver a iniciar sesión de inmediato.

Puedes copiar esta plantilla para el registro completo; elimina antes los datos privados:

```text
Cliente y versión:
Sistema y directorio de trabajo:
Archivo de entrada y alcance permitido de cambios:
Comando real o secuencia mínima de acciones:
Resultado esperado:
Resultado real, estado de salida y registros sin datos sensibles:
Primera fase que falla:
Único cambio de este intento:
Resultado de la nueva comprobación y puntos no verificados:
```

Ejemplo incorrecto: «No funciona; ya cambié el modelo, la red y la configuración». Reformulación: «Conserva el error original; mantén fijos el modelo, la entrada y la red, corrige solo el directorio de inicio y vuelve a probar».

Compara los resultados antes y después con la misma entrada mínima. Si no funciona, revierte el único cambio de este intento y conserva las evidencias; no sobrescribas el trabajo previo. Para las acciones concretas, consulta la [referencia de errores y mensajes](/es/guide/reference/error-reference/); para respuestas breves, las [FAQ](/es/guide/reference/faq/).

## Practica con registros

Los [registros de recuperación de cinco fallos](/es/guide/reference/troubleshooting/failure-recovery-lab/) ofrecen entradas descargables y registros de comandos reales para practicar modificaciones indebidas de fuentes, numeración de citas, vinculación de entradas de recomendaciones, alcance de directorios y corrupción de estado. Cada caso incluye una corrección de una sola variable y un registro de recuperación; son ejercicios locales diseñados, no incidentes de inicio de sesión o red del cliente.

## Si aún no localizas la causa

Consulta los [recursos oficiales](/es/guide/reference/official-resources/) con el registro anterior sin datos sensibles. No presentes una causa desconocida como un defecto confirmado del producto ni describas pasos de recuperación no ejecutados como éxitos registrados.

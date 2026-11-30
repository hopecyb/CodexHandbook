---
title: Preguntas frecuentes
description: Encuentra el siguiente paso entre 30 respuestas breves sobre instalación, inicio de sesión, ejecución, resultados, permisos, costes y privacidad.
contentType: reference
editorialStatus: review
verification:
  kind: source-checked
  checkedAt: "2026-11-30"
  summary: Se contrastaron las páginas del sitio sobre instalación, autenticación, cuentas, permisos y verificación; esta página orienta sobre preguntas, sin fijar precios ni permisos predeterminados. No se probaron cuentas, instalaciones ni interfaces de clientes.
  evidence:
    - label: Instalar CLI
      href: /guide/getting-started/install-cli/
    - label: Inicio de sesión y autenticación
      href: /guide/getting-started/sign-in-and-authentication/
    - label: Cuentas, planes y acceso
      href: /guide/getting-started/account-plans-and-access/
    - label: Verificación y revisión humana
      href: /guide/foundations/verification-and-human-review/
sidebar:
  order: 20
locale: es
source_locale: zh-CN
source_revision: 'ad6a8ea'
translation_status: draft
translated_at: 2026-11-30
---

Esta página dirige las preguntas puntuales a sus páginas de referencia, sin sustituir las instrucciones completas. Busca primero el síntoma y sigue el enlace de la respuesta breve; si tienes el error completo, consulta directamente la [referencia de errores y mensajes](/es/guide/reference/error-reference/).

![Un haz de señales de fallo atraviesa un distribuidor hacia una caja de herramientas, una cerradura y una lupa; solo se ilumina el canal correspondiente](/illustrations/es/e-faq-routing.webp)

## No se instala

**1. ¿Qué cliente debería instalar la primera vez?**

Elige según dónde trabajes: gestión de tareas en el escritorio, comandos en la terminal, colaboración en el editor o tareas de repositorio en Cloud. Consulta [elegir un cliente](/es/guide/choose-your-client/); no necesitas instalar todos los puntos de acceso a la vez.

**2. La terminal muestra `command not found: codex`. ¿Debo iniciar sesión de nuevo?**

Comprueba primero la instalación y el `PATH` del shell actual; mientras no se encuentre el comando, la autenticación no es lo primero que debes revisar. Consulta [instalar CLI](/es/guide/getting-started/install-cli/).

**3. ¿Sirve para todos los sistemas un comando de instalación encontrado en Internet?**

No copies comandos entre sistemas. Elige el método de instalación oficial según tu sistema y gestor de paquetes, y comprueba la versión. Consulta [instalar CLI](/es/guide/getting-started/install-cli/).

**4. ¿Que no se abra la extensión de IDE equivale a un fallo de instalación de CLI?**

Revisa el editor, la extensión y el inicio de sesión del punto de acceso afectado; no hace falta reinstalar todos los clientes. Consulta [resolución de problemas de IDE](/es/guide/ide/troubleshooting/); para el escritorio, ve a [resolución de problemas de la aplicación de escritorio](/es/guide/desktop-app/troubleshooting/).

## No se inicia sesión

**5. ¿Son intercambiables el inicio de sesión con ChatGPT y con API key?**

Sus límites de facturación y administración son distintos. Confirma primero la identidad y el punto de acceso actuales, y consulta después la página de la cuenta. Ve a [inicio de sesión y autenticación](/es/guide/getting-started/sign-in-and-authentication/).

**6. ¿Por qué tener una cuenta no me da acceso a la función que quiero?**

Iniciar sesión no concede todos los permisos de acceso; revisa también el plan, el espacio de trabajo, la licencia asignada, el rol y las políticas del administrador. Consulta [cuentas, planes y acceso](/es/guide/getting-started/account-plans-and-access/).

**7. Inicié sesión, pero parece otra cuenta. ¿Qué compruebo primero?**

Comprueba la cuenta activa, el espacio de trabajo o la API organization. No confundas los espacios personal y de equipo asociados a un mismo correo. Consulta [inicio de sesión y autenticación](/es/guide/getting-started/sign-in-and-authentication/).

**8. Mi API key funciona localmente, pero no en Cloud. ¿Es un fallo?**

No necesariamente. La página de autenticación de este sitio explica que Cloud requiere iniciar sesión con ChatGPT; también hay que comprobar el plan y los permisos del espacio de trabajo. Para los requisitos actuales, rige la documentación oficial. Consulta [cuentas y acceso](/es/guide/getting-started/account-plans-and-access/).

## No se ejecuta

**9. Arranca, pero siempre dice que no encuentra archivos. ¿Cambio primero el prompt?**

Confirma primero el directorio de trabajo real, las rutas relativas y que existen los archivos de entrada; no dejes que el Agent adivine contenido ausente. Consulta [resolución de problemas de CLI](/es/guide/cli/troubleshooting/).

**10. ¿Qué hago si una tarea larga se ralentiza con la conversación y olvida condiciones anteriores?**

Prepara un traspaso breve con el objetivo, las conclusiones confirmadas y los pasos pendientes, y reduce la entrada del siguiente turno. Consulta [mantener el contexto enfocado](/es/guide/context/keep-context-focused/) y [compactar el contexto](/es/guide/context/compaction/).

**11. ¿Dónde investigo una tarea Cloud bloqueada al preparar el entorno?**

Mira primero los registros de preparación del entorno y distingue los problemas de dependencias, acceso al repositorio y ejecución. Consulta [resolución de problemas de Cloud](/es/guide/web-and-cloud/troubleshooting/); no lo atribuyas directamente a un fallo del modelo.

**12. Una opción de modelo no está disponible. ¿Debo cambiar de cliente?**

Comprueba primero el acceso de la cuenta actual, el punto de acceso y la documentación del modelo; no deduzcas compatibilidad por el nombre. Consulta [selección de modelos](/es/guide/reference/model-selection/); las opciones disponibles dependen de la documentación oficial y de la página de tu cuenta.

**13. ¿Puedo poner una tarea interactiva directamente en CI?**

Define por completo las entradas, el alcance permitido, las salidas y las condiciones de fallo antes de diseñar los permisos desatendidos. Consulta [modo no interactivo](/es/guide/cli/non-interactive-mode/); no pegues sin adaptar toda una conversación.

## El resultado es incorrecto

**14. Si Codex dice «terminado», ¿significa que las pruebas pasaron?**

No. Revisa los comandos reales, sus estados de salida, las salidas y el diff; las comprobaciones no ejecutadas deben figurar aparte. Consulta [verificación y revisión humana](/es/guide/foundations/verification-and-human-review/).

**15. ¿Cómo recupero archivos que no debía modificar?**

Deja de ampliar los cambios, conserva el diff y distingue el trabajo previo de los cambios de esta tarea antes de revertir selectivamente. Consulta [deshacer y recuperar](/es/guide/getting-started/undo-and-recover/); no vacíes directamente todo el espacio de trabajo.

**16. Mi prompt es demasiado amplio. ¿Hay una reformulación mínima?**

Cambia «arréglalo» por «lee los archivos indicados, cambia solo el alcance indicado, verifica con los comandos indicados e informa de los puntos no verificados». Consulta la [estructura de una buena tarea](/es/prompts/task-anatomy/) y la [depuración de prompts](/es/prompts/prompt-debugging/).

**17. `AGENTS.md` no surte efecto. ¿Sirve pegar todo su contenido repetidamente?**

Comprueba primero el directorio de inicio, los archivos aplicables, las reglas de sobrescritura y los conflictos; después de cambiar las instrucciones, verifica su origen en una sesión nueva. Consulta [alcance y prioridad](/es/guide/customization/agents-md/scope-and-precedence/).

**18. ¿Por qué cambió el resultado al trasladar reglas desde otra herramienta?**

Puedes migrar el contenido de las reglas, pero no debes dar por equivalentes la carga, los permisos ni el estado de sesión. Consulta [migrar desde otras herramientas](/es/guide/reference/migrate-from-other-tools/); migra primero una regla y realiza una prueba de humo.

## Los permisos bloquean la tarea

**19. ¿Son lo mismo la aprobación y el Sandbox?**

No. La aprobación determina cuándo preguntar; el Sandbox limita la ejecución. También influyen el entorno y las políticas de la organización. Consulta [permisos y aprobaciones](/es/guide/foundations/permissions-and-approvals/) y [Sandbox y red](/es/guide/foundations/sandbox-and-network/).

**20. Si escribo «permitir todas las operaciones», ¿dejará de bloquearme?**

Las instrucciones del proyecto no sustituyen la configuración real de permisos ni eliminan las restricciones del entorno administrado. Consulta [qué es AGENTS.md](/es/guide/customization/agents-md/what-is-agents-md/).

**21. Puedo escribir archivos, pero se deniega la red. ¿Es anómalo?**

El acceso a archivos y a la red tienen límites distintos. Identifica primero qué paso necesita red y el dominio objetivo. Consulta [Sandbox y red](/es/guide/foundations/sandbox-and-network/) y, para Cloud, [acceso a Internet](/es/guide/web-and-cloud/internet-access/).

**22. No aparecen las herramientas MCP. ¿Basta con conceder permisos totales?**

Investiga primero por separado las cuatro capas: configuración, inicio, autenticación y llamada a herramientas. Las conexiones del protocolo de contexto de modelos (MCP) también dependen de los permisos del servicio externo. Consulta [resolución de problemas de MCP](/es/skills/mcp/debugging-mcp/).

## Uso y costes

**23. ¿La suscripción de ChatGPT equivale a cuota de API?**

No trates ambas facturas como una misma bolsa de cuota; confirma primero el inicio de sesión y la facturación de esta ejecución. Los beneficios concretos son los de la página de tu cuenta. Consulta [cuentas, planes y acceso](/es/guide/getting-started/account-plans-and-access/).

**24. ¿Cuánto cuesta ahora al mes y cuántas veces puedo usarlo?**

Esta página no fija precios ni cuotas; consulta [elección de plan y fuentes de precios](/chatgpt-pricing/) y coteja la [página oficial de precios actuales](https://learn.chatgpt.com/docs/pricing) y la de tu cuenta.

**25. ¿Ayuda reinstalar cuando aparece un límite de uso?**

Comprueba primero la identidad actual, el uso y la ventana del límite; no trates una cuestión de cuota como un fallo de instalación. Consulta [cuentas y acceso](/es/guide/getting-started/account-plans-and-access/); el restablecimiento depende del aviso de la cuenta.

**26. ¿Cómo reduzco el consumo inútil?**

Reduce el alcance, confirma primero las entradas y los criterios de aceptación, y después elige el modelo según la tarea; no se promete un porcentaje fijo de ahorro. Consulta [uso, tiempo y selección de modelos](/es/guide/quality/usage-time-and-model-choice/).

## Datos y privacidad

**27. ¿Ejecutarlo localmente significa que todos los datos se quedan en mi equipo?**

El lugar de ejecución no permite deducir todo el flujo de datos; comprueba también el servicio del modelo, la red y las herramientas externas. Consulta [Sandbox y red](/es/guide/foundations/sandbox-and-network/) y [seguridad del equipo](/es/guide/team-enterprise/security/).

**28. ¿Puedo pegar archivos de inicio de sesión o una API key en una incidencia?**

No envíes ni pegues credenciales. Elimina primero los datos sensibles de los registros; basta con conservar el error y la fase. Consulta [seguridad de credenciales en inicio de sesión y autenticación](/es/guide/getting-started/sign-in-and-authentication/).

**29. ¿Se usan los datos del proyecto para entrenamiento y cuánto se conservan?**

No lo deduzcas del nombre del cliente; compruébalo según el método de inicio de sesión, la configuración de datos de la cuenta y la política de la organización. Rigen la documentación oficial y la página de la cuenta. Consulta el [acceso oficial a autenticación y políticas de datos](https://learn.chatgpt.com/docs/auth) y la [política de uso aceptable del equipo](/es/guide/team-enterprise/governance/acceptable-use/).

**30. Tras conectar un Plugin o MCP, ¿debo seguir comprobando adónde van los datos?**

Sí. Revisa el origen de cada conexión, el alcance de la autorización y las acciones externas; estar instalado no equivale a estar revisado. Consulta [riesgos de Plugin y MCP](/es/guide/team-enterprise/security/plugin-and-mcp-risk/).

## Cómo preguntar si el problema persiste

Ejemplo mínimo: «CLI muestra la ayuda, pero no encuentra el archivo de entrada. El directorio actual es una copia de práctica y la ruta relativa de entrada es `starter/input.md`». Para completar el registro, añade la versión del cliente, el sistema, el comando y los registros sin datos sensibles, el resultado esperado y el real, y el único cambio que has probado.

Ejemplo incorrecto: «Todo está roto, reinstálalo». Reformulación: «Conserva la configuración actual y determina primero si el fallo ocurre durante la instalación, la autenticación o la ejecución; cambia solo una variable cada vez y comprueba el resultado antes de continuar».

Al verificar, comprueba el resultado real según la página del tema; no juzgues por el tono de la respuesta. Tras un fallo, conserva las evidencias originales, revierte los intentos inútiles y vuelve al [índice de resolución de problemas](/es/guide/reference/troubleshooting/) para elegir la siguiente ruta.

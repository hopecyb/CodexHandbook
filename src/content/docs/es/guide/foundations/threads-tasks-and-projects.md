---
title: Hilos, Tareas y proyectos
description: Aclara la relación entre sesión, Tarea y espacio de trabajo del proyecto.
locale: es
source_locale: zh-CN
source_revision: '46569b4'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 60
legacyVerification:
  status: verified
  products: App / CLI / IDE / Cloud
  basis: "Se revisaron la ayuda local de la CLI para reanudar sesiones y la documentación oficial de Cloud; los archivos locales, los commits y los resultados remotos se aceptan por separado."
  checkedAt: '2026-11-30'
---

El vocabulario puede variar un poco entre productos; en este manual lo entendemos así:

- **Proyecto / espacio de trabajo**: la carpeta o la raíz del repositorio a la que Codex está vinculado
- **Hilo / sesión**: una conversación continua; el Contexto se acumula
- **Tarea**: un trabajo con objetivo claro (puede incluir varias llamadas a Herramientas)

Mucha gente mezcla estos términos, y entonces aparecen problemas típicos:

- por qué sigue recordando lo que dijiste antes
- por qué, aunque cambiaste de pregunta, sigue en la dirección antigua
- por qué, «en el mismo proyecto», aún conviene abrir un hilo nuevo

El proyecto decide dónde trabaja; el hilo, a lo largo de qué conversación sigue; la Tarea, qué quieres que haga esta vez. Separar estas tres capas aclara mucho los hábitos de uso.

![Ilustración: vista en corte de una gran caja de proyecto con varias carpetas de tareas, cada una con algunos hilos de conversación](/illustrations/es/threads-tasks-projects.webp)

## Separa primero las tres capas

- **Proyecto / espacio de trabajo**: a qué repositorio o carpeta lo llevas
- **Hilo / sesión**: la conversación continua actual contigo
- **Tarea**: uno de los objetivos concretos dentro de esa conversación

En un mismo proyecto puede haber muchos hilos.  
En un mismo hilo puede haber más de una Tarea.  
El problema suele estar aquí: la Tarea cambió, pero el hilo sigue cargando Contexto viejo.

<span id="state-after-close"></span>

## ¿Qué queda después de cerrar el chat?

Supón que editaste con Codex un aviso de un evento, cerraste la ventana y al día siguiente alguien del equipo dice «no me ha llegado». No pidas todavía a Codex que lo rehaga. **Cerrar la ventana no deshace lo escrito en disco, y guardar en tu equipo no envía nada a nadie.** Sigue lo que realmente hiciste ayer:

<figure class="state-map">
  <figcaption><strong>Un aviso, cuatro sitios donde buscar constancia</strong> · Cada flecha requiere su acción; no son cuatro copias que se sincronicen solas.</figcaption>
  <img src="/illustrations/en/state-after-close.webp" srcset="/illustrations/en/state-after-close-560.webp 560w, /illustrations/en/state-after-close.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Sobre un escritorio, un globo de diálogo, una carpeta y unas fichas encuadernadas, con una bandeja en forma de nube colgada aparte." loading="lazy" decoding="async">
  <ol>
    <li><strong>Se habló en una sesión</strong><span aria-hidden="true"> → </span>Historial del chat: permite recuperar lo que se pidió; un texto que dice «hecho» no es un archivo.</li>
    <li><strong>Se escribió en un archivo</strong><span aria-hidden="true"> → </span>Directorio de trabajo real: abre el aviso para comprobar lo que quedó en disco.</li>
    <li><strong>Se eligieron cambios y se hizo commit</strong><span aria-hidden="true"> → </span>Historial Git local: el commit registra los cambios elegidos, que quizá no incluyan este aviso.</li>
    <li><strong>Se delegó aparte en Cloud</strong><span aria-hidden="true"> → </span>Página de la tarea en la nube: revisa el diff remoto; verlo no actualiza tu directorio local.</li>
  </ol>
</figure>

| Al reabrir, ¿qué buscas? | Dónde mirar primero | ¿Cuándo se considera encontrado? |
|---|---|---|
| La fecha límite acordada ayer | La sesión original en el cliente original; en la CLI, `codex resume` permite elegir entre las sesiones guardadas | Encuentras esa frase. Abrir un chat en blanco no recupera el anterior. |
| El aviso editado ayer | La carpeta donde se ejecutó la tarea; si usaste un worktree aparte, mira allí y no solo el directorio principal | Abre el archivo real y revisa la fecha. En un repositorio Git, `git status --short` muestra lo no confirmado; que no salga nada no significa que el archivo no exista. |
| Una versión que puedas entregar | Para un `notice.md` en la raíz del repositorio: ejecuta `git show HEAD:notice.md` en la rama de destino para leer esa versión; para otros archivos usa su ruta relativa a la raíz | Texto y fecha son los esperados. Anota la versión con `git rev-parse --short HEAD`; si alguien la tomará del remoto, comprueba también el commit de la rama remota o del PR. |
| Trabajo en segundo plano iniciado en la web | La tarea de Cloud correspondiente: primero el estado, luego registros y diff | «Esperando respuesta», «completada» y «fusionada» son estados distintos. Para usar el resultado en local aún debes traerlo o aplicar los cambios según el flujo elegido. |

**Autoprueba de un minuto:** en un directorio de práctica recién creado, pide a Codex que escriba una sola línea de un aviso ficticio, sin commit. Anota la ruta, cierra la vista del chat y reabre el archivo con el explorador. Leer esa línea solo demuestra que se guardó; no que se haya confirmado o subido, ni que siga ejecutándose alguna tarea. El búfer sin guardar de un editor tampoco está en disco.

Para reanudar en la CLI, consulta antes `codex resume --help`; sobre dónde se ejecuta en la nube, [la documentación de Cloud de OpenAI](https://learn.chatgpt.com/docs/cloud). Para que otra persona continúe mañana, dale **la ubicación del archivo, la versión y lo siguiente sin verificar**, no un «mira el chat de ayer».

## Consejos prácticos

- Si cambia el tema, **abre un hilo nuevo** para evitar que el Contexto antiguo interfiera
- En Tareas largas, deja claras etapas y puntos de control; ver [Prompts para Tareas largas](/es/prompts/long-running-tasks/)
- Si necesitas continuar entre sesiones, haz un resumen de Traspaso; ver [Traspaso y reanudación](/es/guide/agent-work/handoff-and-resume/)

## Malentendidos frecuentes

### 1. ¿En el mismo repositorio hay que usar siempre el mismo hilo?

No necesariamente.  
Que el repositorio no cambie no significa que la Tarea no haya cambiado.  
Si el tema de la Tarea cambia, el hilo antiguo puede empezar a meter ruido.

### 2. ¿Abrir un hilo nuevo equivale a perder todo el Contexto?

No siempre es malo.  
Muchas veces necesitas precisamente «dejar ir el Contexto irrelevante» y quedarte solo con lo que importa a esta Tarea.

### 3. ¿Tarea e hilo son lo mismo?

No.  
El hilo es como un contenedor; la Tarea es un trabajo concreto dentro de ese contenedor.

El proyecto decide dónde trabaja; el hilo, qué historial recuerda; la Tarea, qué debe completar esta vez.

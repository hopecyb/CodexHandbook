---
title: Ejecuta tu primera Tarea
description: Completa un cambio pequeño con un Prompt claro.
locale: es
source_locale: zh-CN
source_revision: 'ab5f749'
translation_status: reviewed
translated_at: 2026-07-28
reviewed_at: "2026-11-30"
sidebar:
  order: 80
legacyVerification:
  status: verified
  products: App / CLI / IDE
  basis: Se cruzó con las secciones ya verificadas de bases del Prompt, revisión de resultados, deshacer/recuperar y proyecto de práctica; el contenido se limita al método estable de «primera vez solo con una Tarea pequeña, comprobable y reversible».
  checkedAt: '2026-07-26'
---

Los ejemplos siguientes asumen la **App de escritorio**; CLI/IDE pueden usar el mismo Prompt.

Muchas personas, en la primera vez con Codex, quieren pedirle «haz un sitio web completo» o «refactoriza todo el proyecto». Así es fácil perder el control de golpe.

Una primera Tarea pequeña es más segura. Cerrar el flujo completo importa más que empezar grande.

## Por qué la primera Tarea debe ser tan pequeña

La primera Tarea conviene que cumpla estas tres condiciones:

- Alcance de cambio reducido
- Resultado comprobable de un vistazo
- Fácil de deshacer aunque salga mal

Por eso aquí usamos un ejemplo de práctica muy pequeño.

## Tarea de ejemplo

Abre la carpeta de práctica y asegúrate de que `hello.md` es una copia que puedes modificar. Hazlo antes de enviar la siguiente tarea, sin esperar a que aparezca una solicitud de aprobación.

```text
Objetivo: al final de hello.md añade una sección «Práctica de hoy» con una lista de tres puntos.
Restricciones: modifica solo hello.md; no borres el contenido existente; no hagas peticiones de red.
Aceptación: al final del archivo aparecen ese título y exactamente tres elementos de lista.
Si falta información, pregúntame antes; no adivines.
```

## Qué hace cada parte del Prompt

Este Prompt separa con claridad varias cosas clave:

- **Objetivo**: qué debe hacer
- **Restricciones**: qué no debe tocar a la ligera
- **Aceptación**: cómo se sabe que está hecho
- **Si falta información, pregúntame**: evita que invente por su cuenta

No es una plantilla fija; solo deja claras las partes que más suelen quedar ambiguas.

## Malentendidos frecuentes

### 1. Cuanto más grande sea la primera Tarea, más aprendes de verdad

La primera vez importa más recorrer el ciclo completo que agrandar el trabajo de un golpe.

### 2. Con el Prompt escrito, ya puede improvisar

En la primera Tarea, vigila tres cosas:

- Si el alcance se desborda
- Si trabaja solo sobre el archivo que indicaste
- Si el resultado final cumple la aceptación

### 3. Si la primera vez sale mal, es que no sé usarlo

La primera Tarea incluye también:

- Descubrir qué no encaja
- Señalar el problema
- Saber cómo hacer que lo revierta

## Atención al ejecutar

Según los permisos y la política de la organización, las escrituras normales en el espacio de trabajo pueden ejecutarse sin confirmación. Si se solicita aprobación, autoriza solo acciones que correspondan a este ejercicio de un solo archivo. En cualquier caso, abre el archivo después y revisa las diferencias. Consulta [Aprobaciones y sandbox](/es/guide/cli/approvals-and-sandbox/) y [Revisa el resultado](/es/guide/getting-started/review-the-result/).

## Qué debes comprobar al terminar

Mira sobre todo estas tres cosas:

1. ¿Solo modificó `hello.md`?
2. ¿Al final del archivo aparece de verdad esa sección?
3. ¿Hay exactamente tres elementos de lista?

Si las tres se cumplen, habrás completado correctamente esta pequeña tarea.

## Si se equivoca

Equivocarse la primera vez es normal. Puedes continuar así:

```text
Cambiaste de más. Revierte los cambios en otros archivos y conserva solo la modificación de hello.md.
```

O:

```text
No sigas cambiando. Dime qué lugares acabas de modificar.
```

Fundamentos del Prompt: [bases del Prompt](/es/prompts/basics/).

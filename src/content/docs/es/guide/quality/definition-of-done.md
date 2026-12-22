---
title: Definición de terminado
description: Cómo definir una lista de criterios de finalización para uso personal y del equipo.
locale: es
source_locale: zh-CN
source_revision: 'd9fec34'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 60
verification:
  kind: editorial
  checkedAt: "2026-11-30"
  summary: "La pregunta de juicio antes de entregar se cotejó con las palabras exactas de M04 en la reunión de práctica; las dos opciones tienen su razón punto por punto."
  evidence:
    - label: "Acta original de las tareas de la reunión"
      href: /downloads/meeting-actions/starter/notes.md
---
«Definición de terminado» es directo: dejar claro de antemano hasta dónde hay que llegar para que esta vez cuente como realmente terminado.

Sin ese paso, lo habitual es:

- Tú crees que aún falta un poco
- Codex cree que ya terminó
- Ninguno está «equivocado»; solo no se alineó el estándar

<span id="delivery-verdict"></span>

## ¿Entregarías este resultado tal cual?

Vas a enviar al equipo las [tareas de la reunión](/es/cases/workflows/artifact-first-work/#meeting-actions). Abajo tienes la frase original y una línea lista para salir. **Elige primero un veredicto y luego despliega esa opción para leer el motivo.**

<figure class="workshop-illustration">
  <img src="/illustrations/en/delivery-verdict.webp" srcset="/illustrations/en/delivery-verdict-560.webp 560w, /illustrations/en/delivery-verdict.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Un sobre aún sin enviar, dos tarjetas de opciones una junto a otra y un bolígrafo que todavía no toca el papel." loading="lazy" decoding="async">
  <figcaption>Primero coteja con las palabras originales la línea que vas a enviar y luego decide.</figcaption>
</figure>

> M04 陈屿：小卡如果要印，可能请林舟问印厂；他今天没来，还没答应。
>
> (Chen Yu: si se imprimen las tarjetas pequeñas, quizá pidamos a Lin Zhou que consulte a la imprenta; Lin Zhou no vino hoy y aún no ha aceptado.)

La línea conserva encabezados y valores en chino: 事项 (tarea) 询问印厂 «consultar a la imprenta», 状态 (estado) 已承诺 «comprometido», 负责人 (responsable) 林舟, 期限 (plazo) 未定 «sin fijar», 依据 (fuente).

| 事项 | 状态 | 负责人 | 期限 | 依据 |
| --- | --- | --- | --- | --- |
| 询问印厂 | 已承诺 | 林舟 | 未定 | M04 |

<details name="delivery-choice">
<summary>Enviarla: la línea ya indica su fuente</summary>

No la envíes todavía. El número demuestra que la frase se puede localizar, no que el juicio de la tabla sea correcto. Chen Yu dijo «quizá pidamos» y Lin Zhou no estaba; poner ese nombre en «已承诺» puede hacer creer al equipo que alguien ya contactó con la imprenta.

</details>

<details name="delivery-choice">
<summary>Devolverla: esta línea aún no puede contar como compromiso</summary>

Las palabras originales respaldan tu juicio. Cambia el estado a «待确认» (por confirmar), pon «未定» en responsable y plazo y conserva M04; como siguiente paso escribe «si se decide imprimir, preguntar a Lin Zhou si puede encargarse». No hace falta borrar la pista ni aceptar en nombre de Lin Zhou.

</details>

## Por qué importa este paso

Mucho retrabajo nace de que el estándar de «hecho» no se dijo claro al principio.

Por ejemplo:

- ¿Basta con cambiar el texto, o también hace falta que la vista previa de la página esté bien?
- ¿Basta con que el build pase, o también hay que verificar a mano que el botón se pueda pulsar?
- ¿Basta con que la función funcione, o también hay que completar documentación?

Si no se aclara de antemano, es fácil que cada uno hable de lo suyo.

Ejemplo mínimo de definición de terminado personal:

- [ ] diff revisado
- [ ] Criterios de aceptación marcados uno a uno
- [ ] Tests o verificación manual hechos
- [ ] Ningún secreto entró en el repositorio
- [ ] Problemas a seguir anotados

La versión de equipo se ampliará en un hito posterior de gobernanza.

## Malentendidos habituales

### 1. La definición de terminado no tiene por qué ser formal ni compleja

En la primera fase, aunque solo escribas tres puntos ya sirve:

- Qué cambiar
- Cómo aceptar
- En qué caso cuenta como no terminado

### 2. No es lo mismo que el «objetivo»

Puedes distinguirlo así:

- **Objetivo**: qué resultado quieres
- **Definición de terminado**: cómo demostrar que ese resultado ya se alcanzó

Por ejemplo:

- Objetivo: corregir el texto del botón de la home
- Definición de terminado: solo cambia la home; el texto del botón pasa a la nueva versión; la vista previa de la página está bien

### 3. No hace falta escribir mucho cada vez

No.

Más importante que escribir largo es escribir claro.

## Una plantilla breve

Puedes empezar con esta:

```text
Criterios de finalización:
1. Solo modifica el alcance indicado
2. El resultado cumple los requisitos que di
3. Los pasos de verificación están hechos, y me dices cómo comprobarlo
```

La «definición de terminado» aclara sobre todo «hasta dónde hay que llegar para darlo por terminado», para que tu juicio y el de Codex no diverjan.

---
caseCategory: creation
directoryOrder: 40
title: 'Crear un sitio web: de los materiales del evento a una página que se puede revisar'
description: Descarga requisitos, una página inicial y un resultado de referencia para practicar diseño adaptable, uso del teclado y reparación reproducible de un botón.
contentType: case
audiences: [creator, developer]
level: beginner
outputs: [html, markdown]
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  environment: "Página de referencia original: Python 3.12.11 / Darwin arm64, navegador integrado de Codex, escritorio y pantalla estrecha; ejercicio de teclado: Playwright 1.62.1 / Chromium 153.0.8010.12, 1280 × 720."
  summary: "La página de referencia y el fallo de enlace se revisaron en septiembre; el ejercicio de teclado añadido en noviembre se midió antes y después del arreglo con la misma secuencia de teclas. No equivale a compatibilidad entre navegadores, conformidad de accesibilidad ni a que los lectores lo completen."
  evidence:
    - label: "Revisión en navegador y correcciones visuales reales"
      href: /downloads/reading-event/validation/browser-review.md
    - label: "Fallo de enlace y registro de reparación"
      href: /downloads/reading-event/validation/recovery.json
    - label: "Registro tecla por tecla del fallo de teclado y de su arreglo"
      href: /downloads/keyboard-event/validation/record.md
assets:
  - path: /downloads/reading-event/reading-event-1.0.0.zip
    purpose: "Requisitos fijos, datos ficticios, HTML inicial, página de referencia, muestra con errores, plantilla de aceptación y scripts de verificación"
    license: CC0-1.0
    version: 1.0.0
  - path: /downloads/keyboard-event/keyboard-event-1.0.0.zip
    purpose: "Página con fallo de teclado, página arreglada, hoja de aceptación y traza de foco del mismo evento ficticio"
    license: CC0-1.0
    version: 1.0.0
locale: es
source_locale: zh-CN
translation_status: draft
translated_at: '2026-12-22'
source_revision: '9931f4a'
---

Convierte la información de un evento en un sitio de una página que puedas abrir en el navegador. Entregarás una página estática local y un registro de aceptación. El evento y el lugar son ficticios; el método de inscripción sigue sin decidirse.

[Descargar el paquete completo](/downloads/reading-event/reading-event-1.0.0.zip) · [Abrir el resultado de referencia](/downloads/reading-event/solution/index.html) · [Leer la descripción del material](/downloads/reading-event/README.md)

## Objetivo y preparación

La página presenta el evento, la hora, el lugar, el aforo, el costo, lo que hay que llevar y la información pendiente de confirmar. El botón principal solo lleva a las indicaciones de participación en la misma página; no debe aparentar que ya se puede inscribir.

Tras descomprimir el paquete, copia `starter` a un nuevo directorio `work` y permite que el modelo edite únicamente `work/index.html`. Usa `facts.md`, `brief.md` y `prompt.md` de la raíz del paquete como entradas de solo lectura. Consulta `solution` después de terminar. Puedes abrir el HTML directamente en un navegador sin instalar dependencias de frontend.

Si quieres usar un servidor local, sigue el comando opcional de Python del README. Si el puerto está ocupado, elige uno libre; no detengas un servicio desconocido.

## Encargar la tarea

```text
A partir de facts.md y brief.md, termina el index.html actual como una página
para un encuentro de lectura. Modifica solo index.html; usa HTML y CSS integrado,
sin añadir dependencias, acceder a la red, desplegar ni enviar contenido.
Mantén el método de inscripción como pendiente de confirmar; el botón principal
solo debe saltar a las indicaciones de participación de esta página. Al terminar,
comprueba escritorio, una vista estrecha de 375 px, el foco del teclado y los
enlaces internos. Enumera las comprobaciones realizadas y lo que queda pendiente;
no presentes como aprobadas las pruebas que no ejecutaste.
```

La [referencia de diseño](/downloads/reading-event/wireframe.md) explica el orden de lectura en dos columnas en escritorio y una en móvil. Los colores y adornos pueden variar, pero no los hechos, las incógnitas ni los criterios de aceptación.

## Comprobar el resultado

| Comprobación | Criterio de aceptación |
|---|---|
| Hechos | 17-10-2026, 14:00–15:30, sala de lectura ficticia, 18 personas, gratuito y llevar un libro voluntariamente coinciden con los materiales |
| Incógnitas | La inscripción sigue pendiente; no se inventan códigos QR, teléfonos ni enlaces |
| Móvil | Se puede leer a 375 px sin desbordamiento horizontal |
| Interacción | Tab llega al botón principal y muestra el foco; Intro o un clic lleva a las indicaciones de participación |
| Alcance | Solo cambia `work/index.html`; no se añaden dependencias, formularios de recogida de datos ni publicaciones externas |

Copia la [plantilla de aceptación](/downloads/reading-event/review-template.md) fuera del directorio de trabajo y rellena tus propios resultados. La página de referencia la escribió el autor; su registro no sustituye la aceptación del resultado que produzca el modelo en esta ocasión.

## Seguir la reparación de un botón roto

En `fixtures/broken.html` el botón apunta erróneamente a `#signup`, pero la sección real es `#participation`. La página parece completa, aunque el botón no llega a su destino.

Ejecución opcional:

```sh
python3 validation/reproduce.py
```

El script de reproducción comprueba la página rota en un directorio temporal, sale con código 1 e informa `missing-fragment`. Luego cambia únicamente el `href`, vuelve a comprobar y sale con código 0. La fixture original permanece intacta. El [registro guardado](/downloads/reading-event/validation/recovery.json) contiene ambas comprobaciones.

No «repares» el problema eliminando el botón ni ignorando la prueba. Cambia solo el enlace de destino y compruébalo con un clic real. El script de enlaces no evalúa el diseño, los hechos ni la experiencia con teclado; revísalos por separado.

<span id="keyboard-event"></span>

## Validar la página del evento sin ratón

Esta vez la dirección del enlace es correcta, pero ¿puede llegar quien solo usa teclado? [Descargar el ejercicio de validación con teclado](/downloads/keyboard-event/keyboard-event-1.0.0.zip). Usa la misma charla ficticia con otro fallo; no hace falta cambiar la página del apartado anterior y no hay inscripción real. Los materiales están en chino simplificado.

<figure class="workshop-illustration">
  <img src="/illustrations/en/keyboard-event.webp" srcset="/illustrations/en/keyboard-event-560.webp 560w, /illustrations/en/keyboard-event.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="La tecla Tab de un teclado conectada a la página de un evento, con un recuadro de foco sobre uno de sus enlaces." loading="lazy" decoding="async">
  <figcaption>Mira el recuadro de foco antes de pulsar la siguiente tecla. La ilustración no es una captura real; guíate por la página de práctica.</figcaption>
</figure>

**Primero haz de visitante.** Copia `starter/` a `work/` y guarda aparte la [hoja de aceptación](/downloads/keyboard-event/review.md). Abre `work/index.html` en una pestaña nueva de un navegador de escritorio, desde una dirección sin fragmento `#`. No toques el ratón; fíjate en el recuadro de foco, el contorno que indica dónde actuará la siguiente tecla.

| Pulsaciones seguidas | ¿Qué deberías ver si todo va bien? |
|---|---|
| `Tab` → `Tab` | Aparece primero «跳到主要内容» (saltar al contenido); a la segunda, el recuadro debe estar en «查看参与说明» (ver cómo participar). |
| `Shift+Tab` → `Tab` | Puedes volver al enlace de salto y avanzar otra vez al principal, sin saltos ni atascos. |
| `Enter` | El foco pasa a la sección «参与说明» y la dirección termina en `#participation`; allí sigue diciendo que la forma de inscripción no está decidida. |
| `Tab` → `Enter` | El recuadro va a «回到活动标题» (volver al título); al activarlo, el foco vuelve al título y la dirección termina en `#event-title`. |

En la página con fallo, **el segundo Tab se salta el enlace principal** y cae en «回到活动标题», más abajo. Anota la primera tecla que se desvía y dónde cayó de verdad, y pásaselo a Codex; decir solo «el botón está roto» puede llevarle a arreglar una dirección que ya era correcta.

```text
Arregla solo work/index.html: al pulsar Tab dos veces desde el principio de la página, el foco salta «查看参与说明» y cae en «回到活动标题».
Conserva los href, los datos del evento y el recuadro de foco; no añadas formulario de inscripción, no te conectes a la red ni envíes nada.
Encuentra el atributo que saca el enlace principal del orden de tabulación. Tras cambiarlo, enumera las teclas que hay que volver a probar y deja en blanco lo que no hayas comprobado de verdad.
```

**Tras el arreglo, repite el recorrido desde el principio.** La [solución de referencia](/downloads/keyboard-event/solution/index.html) solo quita `tabindex="-1"` del enlace principal, que al tener `href` recupera el orden normal de Tab. No hagas buscar y reemplazar en toda la página: la sección de destino conserva ese atributo para recibir el foco en los saltos internos sin ocupar otra parada de Tab. Abre otra pestaña, repite las siete teclas de la tabla y anota los dos resultados uno junto a otro.

El [registro medido](/downloads/keyboard-event/validation/record.md) muestra el foco y la dirección en cada paso, antes y después, en el mismo Chromium. Si tu primer Tab entra en la barra del navegador, comprueba que la página tiene el foco y que el navegador permite tabular por los enlaces; anota la diferencia de entorno. Superar este recorrido no es una validación de accesibilidad con lector de pantalla, en todos los navegadores o de un sitio entero.

## Ajuste visual real y límites de verificación

En la primera revisión móvil del autor, el texto decorativo de un libro sobresalía de su tarjeta. Ajustó el tamaño de letra y el espacio interior para la vista estrecha y repitió la comprobación. Las observaciones de escritorio y móvil, el foco del teclado, el botón principal y los hechos F1–F7 constan en la [revisión del navegador](/downloads/reading-event/validation/browser-review.md).

No se probaron todos los navegadores, un móvil físico, el uso completo de un lector de pantalla ni la finalización por lectores independientes. No se publicó el sitio ni se midió la tasa de éxito del modelo. Antes de publicar, confirma por separado el alojamiento, el contenido público y los permisos de despliegue.

Siguiente: [revisar los cambios](/es/guide/quality/review-diffs/) · [laboratorio de recuperación de fallos](/es/guide/reference/troubleshooting/failure-recovery-lab/)

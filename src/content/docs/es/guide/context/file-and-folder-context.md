---
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  environment: "macOS arm64 / Python 3.12.11; muestra local incluida."
  summary: "La vista previa no escribe nada; una copia temporal ensaya los movimientos, la reversión elemento a elemento y el rechazo ante conflictos."
  evidence:
    - label: "Muestra, criterios de aceptación y cómo repetirlo"
      href: /downloads/file-organizer/README.md
assets:
  - path: /downloads/file-organizer/file-organizer-1.0.0.zip
    purpose: "Vista previa de 6 archivos, 3 movimientos aprobados y reversión en una copia"
    license: CC0-1.0
    version: 1.0.0
title: Contexto de archivos y carpetas
description: Señalar archivos relevantes y evitar ruido irrelevante.
locale: es
source_locale: zh-CN
source_revision: '102caf2'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 20
---

No digas solo «ayúdame a cambiarlo»: dile también a Codex qué archivos mirar y cuáles no.

Puede que ya sepas que el problema está en cierto directorio, pero si el alcance no está claro, Codex puede arrastrar también archivos irrelevantes.

<span id="organize-files"></span>

## Ordenar archivos revueltos: primero, una lista previa

En el escritorio hay dos recibos con el mismo nombre, uno de 36 yuanes y otro de 30. Quieres clasificar el material, no que Codex adivine cuál conservar. [Descargar el ejercicio de organización (ZIP)](/downloads/file-organizer/file-organizer-1.0.0.zip), descomprímelo y abre la carpeta que contiene. Practica con sus 6 archivos, no con tu carpeta de descargas. Los nombres y contenidos están en chino simplificado.

<figure class="workshop-illustration">
  <img src="/illustrations/en/organize-files.webp" srcset="/illustrations/en/organize-files-560.webp 560w, /illustrations/en/organize-files.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Dos recibos con el mismo sello redondo están en sitios distintos, en la mesa y en un archivador, junto a una lista de orden ajustable." loading="lazy" decoding="async">
  <figcaption>Tener el mismo nombre no justifica sobrescribir. Anota primero en la vista previa dónde está cada uno y luego decide qué mover.</figcaption>
</figure>

El paquete tiene dos reglas de nombres: `纪要-*.md` (actas) va a `会议` y `票据-*.csv` (recibos) a `账单`. Coincide con los nombres originales sin convertir caracteres.

**Primero solo lectura; envía esto a Codex:**

```text
Lee primero las reglas de clasificación de README.md y después solo lee starter/inbox y enumera para cada archivo su ubicación actual, el destino propuesto y el motivo. Las dos reglas de prefijo solo se aplican al directorio raíz; usa los nombres de carpeta de destino tal como figuran en el paquete; no toques los archivos que ya están en subcarpetas. Si hay nombres repetidos o uso dudoso, déjalo en su sitio e indica qué debes preguntarme. Pon la vista previa en la conversación y detente: no muevas, crees ni borres nada.
```

**Tú apruebas:** compara con `solution/preview.csv` del paquete: se pueden mover 3; los recibos homónimos, el recibo ya archivado y la nota de uso dudoso se quedan donde están. Si alguno de los recibos homónimos aparece como «sobrescribir» o «deduplicar», devuelve la lista y no ejecutes.

Cuando esté comprobado, envía: **«Apruebo estos 3. Ejecuta `python3 scripts/organize.py rehearse --approve` en la raíz del paquete y enséñame los movimientos reales y el resultado de la reversión».** El script solo ordena una copia temporal recién creada. Comprueba dos cosas: que se movieron exactamente los 3 de la lista y que tras la reversión todas las rutas, carpetas y contenidos coinciden con el punto de partida.

## Por qué importa el alcance

Cuando el alcance es demasiado grande, suelen aparecer a la vez:

- Lee muchos archivos no relacionados
- El contexto se llena de información irrelevante
- Toma por objetivo otro archivo parecido
- El alcance del cambio supera lo que esperabas

Así que el contexto de archivos y carpetas sirve para dibujarle límites.

## Por qué hay que acotar el alcance de archivos

Puedes pensarlo como llevar a alguien a la oficina a buscar material:

- Si dices solo «búscala», puede revolver media planta
- Si dices «solo mira la carpeta azul del tercer armario», la eficiencia sube mucho

Con Codex pasa igual. Cuanto más claro sea el alcance que das, menos tiene que completar a base de conjeturas.

## Un ejemplo sencillo

Indica rutas relevantes:

```text
Lee solo src/components/Button.tsx y su archivo de tests; no escanees todo el repositorio.
```

Esa frase deja claro a la vez:

- Dónde mirar
- Dónde no mirar
- Que no amplíe el alcance por su cuenta

## Malentendidos frecuentes

### 1. ¿Cuantos más archivos relevantes, mejor?

Demasiado pocos le hacen adivinar; demasiados diluyen el foco.
Lo más adecuado: **dar solo la parte que de verdad hace falta para completar la tarea actual.**

### 2. Si no sé dónde están los archivos relevantes, ¿qué hago?

Puedes pedirle primero que estreche el alcance, pero con el objetivo claro, por ejemplo:

```text
Primero ayúdame a encontrar los archivos relacionados con el estilo del botón de login; todavía no modifiques nada.
```

Primero localizar, luego ejecutar, suele ser más estable que «buscar en todo el repo y de paso cambiar».

### 3. ¿Da igual no indicar alcance, total ya buscará solo?

Puede buscar, pero el coste suele ser:

- Lee más
- Va más lento
- Es más fácil arrastrar también archivos parecidos
- Es más probable que cambie sitios que no esperabas

### 4. ¿Hay que decir directorio y archivo?

No necesariamente, pero cuanto más concreto, mejor.

- Ya sabes qué archivo: nómbralo
- Solo sabes la zona aproximada: indica primero el directorio
- No tienes ni idea: pídele primero solo localizar y explicar

## Tres cosas que conviene añadir al prompt

Si te preocupa que cambie de más, puedes añadir en el prompt estas tres:

1. Qué archivos o directorios debe consultar únicamente
2. Qué ubicaciones no debe explorar
3. Antes de modificar, explicar qué archivos afectará

En el IDE, comprueba que la raíz del workspace actual sea la correcta.

## Redacción lista para usar

Puedes usar directamente algo así:

```text
Primero mira solo `src/pages/home/` y `src/components/Hero.tsx`.
No escanees `backend/` ni `scripts/`.
Si necesitas otros archivos, dime primero por qué y luego continúa.
```

Señalar a Codex el alcance de archivos es reducir conjeturas, ruido y cambios erróneos.

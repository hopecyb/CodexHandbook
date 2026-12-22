---
contentType: case
directoryOrder: 75
caseCategory: development
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  environment: "Darwin arm64, biblioteca estándar de Python 3.12.11."
  summary: "Solo se ejecutó el ejercicio de desfase de traducciones. El caso erróneo sale con 1 y, tras revisar página por página, con 0; pasan tres pruebas de regresión. Los pasos de compilación del sitio son ejemplos; no hubo revisión de traducción independiente ni prueba en cliente."
  evidence:
    - label: "Comandos de comprobación sin conexión, fallos esperados y resultados reales"
      href: /downloads/translation-drift/validation/run.md
assets:
  - path: /downloads/translation-drift/translation-drift-1.0.0.zip
    purpose: "Una página en chino, dos traducciones con errores intencionados, un verificador sin conexión y referencias de revisión página por página"
    license: CC0-1.0
    version: 1.0.0
title: Refactorizar un sitio de docs con revisión
description: "Refactoriza por pasos un sitio de documentación Astro/Starlight; con una página en chino y dos traducciones, practica marcarlas como obsoletas, corregir el texto y verificar una descarga compartida."
locale: es
source_locale: zh-CN
source_revision: '6873734'
translation_status: draft
translated_at: '2026-12-22'
---

Este caso ilustra tareas de **ingeniería de contenido**: Markdown multiarchivo, configuración de sidebar y verificación por build. La tecnología utilizada se parece al de este manual, pero el escenario se puede migrar a cualquier sitio estático.

¿Solo quieres practicar la actualización de traducciones? Ve al [ejercicio sin conexión con una página y dos traducciones](#translation-drift); no hace falta montar antes un sitio.

## Metadatos

| Ítem | Valor |
|---|---|
| Dominio | Creación de contenido / ingeniería de docs |
| Entrada | CLI o IDE |
| Riesgo | Medio (muchos enlaces y navegación) |
| Duración | 1–3 horas (según escala) |

Sobre la plantilla: [Plantilla de caso](/es/cases/use-cases/case-study-template/)

## Contexto

Tras añadir un capítulo al sitio de docs, hace falta:

1. Actualizar el slug del sidebar en `astro.config`
2. Corregir enlaces relativos en el texto
3. `npm run build` sin errores

Es fácil olvidar un slug a mano; conviene que el Agent **siga una lista de comprobación y valide el resultado mediante la compilación**.

## Preparación

- [ ] Rama git limpia
- [ ] `npm run build` funciona en local
- [ ] Lista de rutas de páginas nuevas y posición objetivo en el sidebar

## Prompt de tarea (ejemplo)

```text
Objetivo: Añadir environment-variables.md a 12-reference e integrarlo en el sidebar y los enlaces del index.
Restricciones: Solo modificar src/content/docs y astro.config.mjs; no actualizar dependencias.
Aceptación: npm run build correcto; sin enlaces rotos.
Pasos: primero config, luego el md, por último actualizar 12-reference/index.md.
```

## Puntos clave de ejecución

- **Config primero, contenido después:** evita errores de build por missing slug
- Haz un commit por cada lote de 3–5 archivos para facilitar la revisión
- Usa [Explorar—planificar—ejecutar—verificar](/es/cases/workflows/explore-plan-execute-verify/)

## Comprobación

- [ ] Cada ítem del sidebar tiene un archivo correspondiente al slug
- [ ] Los enlaces internos siguen la convención de rutas relativas
- [ ] El log de build no tiene avisos de Starlight (si el equipo exige cero avisos)

<a id="translation-drift"></a>

## Cambió el original en chino: ¿cómo evitar que otros idiomas sigan enseñando lo antiguo?

Un apunte en chino sobre el carrito acaba de cambiar «edita el original» por «copia primero y edita solo la copia», y la lista descargable pasó a la v2. Quien lea en inglés seguirá estropeando el original y quien lea en japonés pulsará en el último paso una lista que no existe. Las dos páginas compilan; que una traducción diga `reviewed` solo significa que alguien la miró la vez anterior.

<figure class="workshop-illustration">
  <img src="/illustrations/en/translation-drift.webp" srcset="/illustrations/en/translation-drift-560.webp 560w, /illustrations/en/translation-drift.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Tres tarjetas con marcas distintas, unidas a una carpeta de origen y a una bandeja de descargas; una lupa revisa las conexiones." loading="lazy" decoding="async">
  <figcaption>La marca de versión avisa de que hay que mirar; qué archivo editar y dónde descargar se comprueba en el texto.</figcaption>
</figure>

[Descargar el ejercicio sin conexión con una página y dos traducciones (ZIP, v1.0.0)](/downloads/translation-drift/translation-drift-1.0.0.zip). Descomprímelo y abre una terminal en el directorio con `drift.py`; solo necesitas Python 3.10+ y unos 20–30 minutos. Ejecuta los comandos de uno en uno; en Windows puedes cambiar `python3` por `py -3`. Las páginas del ejercicio están en chino, inglés y japonés.

```sh
python3 drift.py init
python3 drift.py check
python3 drift.py mark-stale
```

El primero solo crea un `work/` nuevo y conserva los originales. El segundo debe salir con **1**: el inglés informa `EDIT_TARGET`, el japonés `DOWNLOAD` y ambos `REVIEW`. Compara `input/zh-before.md.txt` con `work/zh.md` y distingue «cambió el archivo que se edita» de «cambió la lista». El tercero marca las dos traducciones como `stale` y **conserva el `source_revision` antiguo**; cambiar una etiqueta no es cambiar la traducción.

| Qué página | Cambia solo esto en la copia | Cómo revisar |
|---|---|---|
| `work/en.md` | En el paso 2, `starter/cart.js` → `work/cart.js` | Lee la traducción: ¿primero se copia y luego se edita solo la copia? No omitas «solo» ni pongas el original como archivo a modificar. |
| `work/ja.md` | Destino de descarga `/ja/downloads/cart-check-v2.txt` → `/downloads/cart-check-v2.txt` | Los archivos compartidos no llevan prefijo de idioma. Abre `work/public/downloads/cart-check-v2.txt` y confirma que es la lista nueva. |

Corrige primero el inglés y ejecuta `python3 drift.py check`: desaparece el error de destino, pero `stale` debe seguir. Tras cotejar frase por frase, confirma un idioma cada vez; pon la fecha real de revisión:

```sh
python3 drift.py review en --date 2026-11-30
python3 drift.py check
# Ahora sí corrige el japonés y abre la lista para revisarlo.
python3 drift.py review ja --date 2026-11-30
python3 drift.py check
```

A mitad debe verse `en: OK` con el japonés aún en rojo, salida **1**; solo al final `en: OK` y `ja: OK`, salida **0**. Cada revisión actualiza `source_revision`, `translation_status` y `reviewed_at`. Guarda las salidas roja y verde y las dos diferencias del texto. `review` falla si no has corregido, y tampoco hay que «quitar el rojo» refrescando versiones en bloque.

**No dejes que una luz verde lea la traducción por ti.** Si el «only» inglés pasara a «never», las rutas no cambiarían y el verificador podría aprobar. Solo comprueba rutas, enlaces y registros de revisión de este ejercicio. `reference/` trae dos resultados de referencia; `python3 test_drift.py` lo repite en un directorio temporal sin tocar tu copia. A tu sitio llévate «listar las páginas afectadas → marcarlas obsoletas → corregir y revisar a mano → confirmar idioma por idioma», no el script del ejercicio como sello para todo el sitio.

## Recuperación ante fallos

| Problema | Tratamiento |
|---|---|
| Error de slug del sidebar | Ajusta el slug según docs de Astro o añade el md |
| Enlace roto | `grep` la ruta objetivo; corrige el enlace o añade la página |
| OOM en el build | Cambia por lotes; aumenta memoria de Node en local |

## Retrospectiva

- La tercera vez que hagas «capítulo nuevo + sidebar» debería capturarse como Skill
- Marca ítems del ROADMAP al completarlos para que docs y plan no se desalineen

## Fuentes de referencia
- Flujo real de iteración M2 de docs de este repo

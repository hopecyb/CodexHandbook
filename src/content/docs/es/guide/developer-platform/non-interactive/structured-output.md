---
legacyVerification:
  status: verified
  products: CLI / API
  basis: Contrastado con la documentación actual de Non-interactive mode y CLI reference para el uso de `--output-schema`, `-o/--output-last-message` y el flujo de eventos JSONL de `--json`.
  checkedAt: '2026-11-19'
title: Salida estructurada
description: Hacer que exec produzca resultados parseables por máquina — para pasos posteriores, paneles y controles de calidad.
locale: es
source_locale: zh-CN
source_revision: '68a69d7'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 30
---

La primera vez que se automatiza, mucha gente deja que Codex escriba un párrafo «que suena razonable». Sirve para leerlo una persona; no tanto para un script.

La salida estructurada resuelve algo directo: que Codex devuelva el resultado en el formato que tú defines.

Si una tarea no interactiva solo produce texto libre, al siguiente paso le cuesta decidir automáticamente «¿pasó o falló?», «¿cuántos hallazgos?», «¿qué gravedad?». La salida estructurada hace el resultado más apto para que una máquina lo siga procesando.

## Contenido de esta página

- Cuándo pedir JSON / tabla Markdown / campos fijos
- Cómo vincular un JSON Schema con `--output-schema`
- Estrategia de degradación si falla el parseo

## Malentendidos frecuentes

### La salida estructurada existe para que el siguiente paso pueda engancharse

Mucha gente oye JSON y schema y lo toma por manía de ingeniería.

La razón práctica: si el siguiente paso es un script que juzga éxito/fallo, un bot que comenta o un panel que muestra resultados, necesitas un formato estable, no que el programa adivine cada vez qué estás diciendo.

### Formato estable no significa conclusión fiable

La salida estructurada solo garantiza que «se parece a lo que pediste»; no garantiza que la tarea se entendiera bien.

Resuelve la interfaz de salida; no sustituye la definición de la tarea ni la verificación del resultado.

## Una distinción directa

- Texto libre: para personas
- Salida estructurada: para programas

Si el siguiente paso es `jq`, un script, un panel, un control de calidad o un bot de comentarios, no deberías depender solo de lenguaje natural libre.

## Práctica mínima usable

Primero guarda la interfaz de salida como un JSON Schema versionado, por ejemplo `schemas/review-output.json`:

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "type": "object",
  "additionalProperties": false,
  "required": ["pass", "findings"],
  "properties": {
    "pass": { "type": "boolean" },
    "findings": {
      "type": "array",
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": ["severity", "file", "message"],
        "properties": {
          "severity": { "enum": ["P0", "P1", "P2"] },
          "file": { "type": "string" },
          "message": { "type": "string" }
        }
      }
    }
  }
}
```

Haz que la CLI valide el mensaje final y lo escriba en un archivo, y que luego el paso siguiente compruebe la condición de negocio:

```bash
mkdir -p artifacts
tmp=$(mktemp artifacts/.review.XXXXXX)
if codex exec --cd . \
    --output-schema schemas/review-output.json \
    --output-last-message "$tmp" \
    "$(cat prompts/structured-review.md)" \
  && jq -e '.pass == true' "$tmp" >/dev/null; then
  mv "$tmp" artifacts/review.json || {
    status=$?
    rm -f "$tmp"
    exit "$status"
  }
else
  status=$?
  rm -f "$tmp"
  exit "$status"
fi
```

El archivo temporal está en el mismo directorio que el artifact definitivo, y la sustitución atómica solo ocurre si pasan el comando, el schema y la condición de negocio. Si falla, se conserva el código de salida distinto de cero y no se toma el artifact antiguo por el resultado de esta ejecución. El prompt debe seguir describiendo el significado de los campos, pero la restricción de formato la fija el schema.

## Distingue tres tipos de salida

| Entrada | Qué obtienes | Adecuado para |
|---|---|---|
| stdout predeterminado | El mensaje final legible por personas | Verlo en la terminal, pipelines sencillos |
| `-o` / `--output-last-message` | Escribe solo el mensaje final en el archivo indicado | Artifacts, combinado con `--output-schema` |
| `--json` | Flujo de eventos JSONL del proceso de ejecución | Consumir progreso, llamadas a herramientas y telemetría; no es un único objeto JSON de negocio |

## Trampas frecuentes

### 1. Limitarse a decir «salida JSON» en el prompt

El resultado puede traer explicaciones mezcladas o campos que varían. Con la CLI actual, da preferencia a `--output-schema`; el enfoque solo de prompt queda como solución de compatibilidad para versiones antiguas.

### 2. Un nombre de campo hoy, otro mañana

Si el script depende de un campo, trata el schema como interfaz, no lo cambies a la ligera.

### 3. Querer que la salida estructurada resuelva toda la vaguedad

Resuelve «formato estable». Si la tarea en sí está mal definida, el JSON solo emitirá de forma estable un resultado confuso.

## Flujo de trabajo recomendado

```text
Definir schema (versión v1)
    → El prompt referencia el archivo de schema @schemas/review-output.json
    → Ejecutar exec
    → Validar con jq / validador propio
    → Si no pasa, exit 1
```

Con salidas grandes puedes pedir un campo de ruta de archivo; el Agent escribe en `artifacts/` y CI sube el artifact.

## Cómo juzgar

Si el resultado lo consume «el siguiente programa», estructura.  
Si es sobre todo para leer y discutir, el texto libre suele ser más natural.

Mientras el resultado deba seguir procesándolo un programa, haz que Codex lo devuelva con campos acordados y estables.

## Comparación con el SDK

| | CLI + output schema | SDK |
|---|---|---|
| Coste de integración | Bajo | Medio |
| Seguridad de tipos | Por convención + validación | Tipos del SDK disponibles |
| Adecuado | Scripts de CI | Servicios multi-tenant |

Véase [Resumen del SDK](/es/guide/developer-platform/sdk-overview/).

## Errores frecuentes

- Restringir el JSON solo con el prompt: el modelo mezcla explicaciones y el parseo falla
- Cambio de schema sin subir versión; CI antigua parsea mal
- Meter secretos en campos JSON que vuelven a los logs
- No diseñar un comportamiento de salida claro para el fallo de parseo

## Lista de aceptación

- [ ] Hay archivo de schema o campos documentados
- [ ] CI falla de forma explícita si el parseo falla
- [ ] Salidas de ejemplo en `fixtures/` para regresión
- [ ] Alineado con la estrategia de [códigos de salida](/es/guide/developer-platform/non-interactive/exit-codes-and-retries/)

## Fuentes de referencia
- [OpenAI: Non-interactive mode](https://learn.chatgpt.com/docs/non-interactive-mode)
- [OpenAI: CLI reference](https://learn.chatgpt.com/docs/cli/reference)

---
title: Reglas de permitir y denegar
description: Controla con la regla experimental prefix_rule qué comandos pueden ejecutarse fuera del sandbox, cuáles necesitan aprobación y cuáles están prohibidos.
locale: es
source_locale: zh-CN
source_revision: '4d26d48'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 10
legacyVerification:
  status: verified
  products: CLI / App
  basis: Contrastado con la documentación actual de las Rules experimentales para `.rules`, `prefix_rule`, los tres tipos de decision, las capas de configuración activas y `codex execpolicy check`; las rutas y la red ya no se describen erróneamente como capacidades de Rules.
  checkedAt: '2026-11-19'
---

Las **Rules (reglas)** son la política experimental actual para los comandos que salen del sandbox. Los archivos `.rules` usan `prefix_rule` para decidir si un comando que pide ejecutarse fuera del sandbox debe ser `allow`, `prompt` o `forbidden`. No son un sistema allow/deny general para rutas, red ni herramientas cualesquiera.

## Contenido

- Cómo funcionan `allow` / `prompt` / `forbidden`
- Relación con sandbox, ventanas de aprobación y `AGENTS.md`
- Ejemplos de reglas de equipo

## Qué hacen realmente las reglas

Puedes entender las reglas así: cuando Codex quiere que un comando salga del sandbox actual, se decide de antemano si se permite directamente, se pregunta cada vez o se bloquea.

Su valor es sobre todo de dos tipos:

- Reducir las confirmaciones repetidas de operaciones cotidianas de bajo riesgo
- Bloquear de antemano operaciones de alto riesgo que no deberían ocurrir de forma automática

## Tipos de reglas (concepto)

| decision | Comportamiento |
|---|---|
| `allow` | El comando que coincide puede ejecutarse fuera del sandbox sin volver a preguntar |
| `prompt` | Cada coincidencia pide aprobación |
| `forbidden` | Se bloquea directamente, sin ventana de aprobación |

Las reglas solo comparan prefijos de argumentos de comando. El alcance de lectura y escritura de rutas lo controla el sandbox; la red la controlan el sandbox, las aprobaciones o la política de la organización; MCP y otras herramientas tienen sus propios permisos. Al contrastar con la [matriz de permisos](/es/guide/reference/permission-matrix/), no fusiones estas capas en un solo mecanismo.

## Capas recomendadas

```text
Política gestionada de la organización (no anulable)
    ↓
rules de la capa de configuración activa + AGENTS.md (responsabilidades distintas)
    ↓
rules de la capa de usuario (por ejemplo ~/.codex/rules/default.rules)
    ↓
Restricciones del prompt de una sola tarea
```

## Malentendidos habituales

### Las reglas no son solo para ver menos ventanas

La primera vez que oyen allowlist, mucha gente cree que el objetivo es menos ventanas y menos interrupciones.

Menos ventanas es solo una parte; lo más importante es dejar pasar lo de bajo riesgo y bloquear lo de alto riesgo.

### Las reglas no son el sandbox

El sandbox limita «hasta dónde puede llegar como máximo»; las Rules solo deciden si un comando que coincide puede salir del sandbox. Los límites de rutas y red deben seguir en el sandbox, los permissions y la managed config.

Conviene usar ambos juntos, no elegir uno para sustituir al otro.

### La línea roja del equipo no puede vivir solo en la máquina de alguien

Si solo las reglas de tu máquina saben «prohibido push» o «no tocar `.env`», los demás pueden seguir cayendo.

La línea roja del equipo debe estar en la configuración gestionada o en la configuración de un proyecto de confianza, y someterse a review. El `<repo>/.codex/rules/` del proyecto solo se carga cuando se confía en la capa de configuración de ese proyecto.

## Ejemplo de equipo (ilustrativo, no copiar tal cual)

**Permitir:**

- Instalar dependencias **dentro del proyecto** con el gestor de paquetes
- Ejecutar scripts de test documentados

**Denegar:**

- `git push`, `git reset --hard`
- Lectura/escritura de `.env*` (salvo tarea explícita)
- POST a internet público con contenido del repositorio

Las reglas deben escribirse en archivos que el equipo pueda revisar, no solo en acuerdos orales; para la sintaxis real, consulta [Reglas de comandos](/es/guide/customization/rules/command-rules/).

## Errores habituales

- Allowlist demasiado ancha (hacer coincidir directamente un shell wrapper puede amplificar el riesgo)
- Solo deny sin allow: siguen saliendo demasiadas aprobaciones
- Reglas en contradicción con `AGENTS.md`
- Usar Rules en lugar de la configuración de permisos de rutas, red o MCP

## Sugerencia para empezar

Al organizar reglas por primera vez, no hace falta una política completa de golpe. Con estos dos pasos ya basta:

1. Lista 3 a 5 comandos de bajo riesgo que se ejecutan cada día
2. Lista unas cuantas acciones de alto riesgo que no quieres que se ejecuten solas

Primero haz funcionar el límite mínimo; luego refina.

## Límites de seguridad

- Las reglas **no** sustituyen code review ni protección de ramas
- Rules sigue siendo una función experimental; vuelve a ejecutar las pruebas de reglas después de actualizar
- Un prompt malicioso puede inducir al Agent a intentar saltarse las reglas — mantén el sandbox estricto por defecto
- Cambia las reglas por PR, como si cambiaras CI

Una buena regla allow/deny deja claro de antemano qué acciones son razonables y cuáles no deberían ocurrir.

## Fuentes oficiales

- [OpenAI: Rules](https://learn.chatgpt.com/docs/agent-configuration/rules)

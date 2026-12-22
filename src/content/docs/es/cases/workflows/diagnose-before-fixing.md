---
title: Diagnosticar antes de corregir
description: Problemas de producción y bugs persistentes — construye primero una cadena de evidencia, después aplica la corrección.
locale: es
source_locale: zh-CN
source_revision: '884f0ca'
translation_status: draft
translated_at: '2026-12-22'
legacyVerification:
  status: verified
  products: App / CLI / IDE / Cloud
  basis: Contrastado con los capítulos ya verificados de planificación, calidad y recuperación ante fallos. Esta página solo confirma el método estable «cadena de evidencia primero, corrección mínima después», sin depender de una implementación concreta de producto.
  checkedAt: '2026-07-26'
---
Modificar un bug cuando aún no se ha confirmado la causa raíz suele introducir a la vez cambios ajenos y deja los juicios posteriores sin punto de comparación. Aquí adoptamos una recomendación editorial: **síntoma → hipótesis → evidencia → corrección mínima**. Este sitio no tiene estadísticas de «tasa de retrabajo»; este orden sirve para que el trabajo sea más fácil de revisar, no garantiza ningún resultado.

## Cuándo usarlo

- La causa del fallo de tests no está clara
- Alertas de producción o reportes de usuario «intermitentes»
- Tras una corrección previa el problema sigue

## Pasos

### 1. Congelar cambios

```text
No cambies el código de negocio todavía. Lista: pasos de reproducción, logs relevantes, commits recientes relacionados.
```

### 2. Reducir el alcance

- Bisección: ¿qué commit lo introdujo?
- Aislamiento: repo o caso de test de reproducción mínima

### 3. Formular hipótesis

Pide a Codex:

```text
Hipótesis A: … Forma de verificar: …
Hipótesis B: … Forma de verificar: …
```

### 4. Verificar hipótesis (solo lectura primero)

Ejecuta tests concretos, añade logs temporales (en una rama desechable), lee monitorización.

### 5. Corrección mínima

Corrige una sola causa raíz por vez; evita «refactorizar de paso».

### 6. Verificación de regresión

Caso que fallaba + escenarios vecinos + tests que eviten que el fallo se repita.

## Plantilla de prompt

```text
Sigue «diagnosticar antes de corregir»:
1. Lee @path/to/failing-test y la implementación; explica la causa del fallo (cita números de línea del stack)
2. Da 2 hipótesis y cómo verificarlas en solo lectura
3. Cuando yo confirme la hipótesis, escribe la corrección; después solo ejecuta los tests relacionados
```

## Relación con EPXV

El diagnóstico es una versión más profunda de la fase **explorar**; en la fase de plan hay que dejar claro «cómo revertir los cambios si la hipótesis es incorrecta».

## Errores frecuentes

- Cambiar código sin haber reproducido
- Un solo patch que arregla tres problemas a la vez → imposible de revisar
- Borrar logs temporales sin añadir un test permanente

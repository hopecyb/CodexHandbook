---
legacyVerification:
  status: "verified"
  products: "Cloud"
  checkedAt: "2026-11-19"
title: Secrets y variables de entorno
description: Distingue las variables de entorno directas y el network secret de Cloud y entiende la visibilidad del valor original, la sustitución por el proxy y el límite de red.
sidebar:
  order: 30
locale: es
source_locale: zh-CN
source_revision: 'dbcba7c'
translation_status: draft
translated_at: '2026-12-22'
---

Cloud distingue actualmente la environment variable directa y el network secret. La clave ya no es «se elimina todo después del setup», sino si los programas de la tarea pueden leer el valor original, cuándo lo sustituye el proxy y a dónde se permite enviar las solicitudes.

| Tipo | Qué ve el Agent o el programa | Fases | Contenido adecuado |
|---|---|---|---|
| Environment variable | Los programas del entorno pueden leer el valor original | setup y fase de la tarea, según la configuración del entorno | Configuración no sensible; o credenciales temporales de muy pocos permisos cuyo valor original de verdad haya que leer |
| Network secret | El Agent ve un placeholder; el proxy de red sustituye el valor real en las solicitudes que coinciden | Se puede usar en setup y en la fase de la tarea | Solicitudes HTTPS autenticadas hacia dominios permitidos expresamente |

Un network secret no «deja de existir en la fase de la tarea», ni es una variable que cualquier programa pueda leer en claro. El proxy sustituye el placeholder solo en solicitudes HTTPS a destinos permitidos; aun así, reduce al mínimo los dominios, puertos, métodos y permisos de la credencial.

## Ejemplo: acceder a un registro de paquetes privado

Valora primero un network secret: permite solo el dominio del registry privado y deja que el proxy sustituya el placeholder cuando el gestor de paquetes envíe solicitudes a ese destino HTTPS. No imprimas la variable en los logs ni abras dominios que no vengan al caso.

Solo si la herramienta necesita leer el valor original del token dentro del proceso y no puede hacerlo a través del proxy de red, considera una direct environment variable, con una credencial de solo lectura, de corta duración y de alcance mínimo. En ese caso debe quedar claro que los programas y subprocesos de la tarea pueden acceder al valor original; no lo describas como algo que desaparece automáticamente antes del Agent.

## Ejemplo incorrecto

```text
Configura la API_KEY de producción como una variable de entorno normal
y pide al Agent que use curl contra una API externa para validar pedidos reales.
```

Así los programas de la tarea pueden leer el valor sensible y, con la red abierta, hay riesgo de filtración o de operaciones accidentales. Usa en su lugar fixtures de prueba, mocks o credenciales temporales con permisos mínimos; si solo hay que autenticarse ante un servicio HTTPS fijo, prefiere un network secret con restricción de dominio.

## Comprobar la configuración

1. Enumera los valores que de verdad necesitan el setup y la fase de la tarea.
2. Si solo hay que autenticarse ante un destino HTTPS fijo, prefiere un network secret.
3. Usa una direct environment variable solo cuando el programa deba leer el valor original, y reduce los permisos de la credencial.
4. No escribas valores en prompts, issues, PR, el repositorio ni `AGENTS.md`.
5. Ejecuta un secret scanner y revisa los logs del setup.
6. Rota periódicamente las credenciales y elimina las que ya no se utilicen.

El setup se ejecuta en una sesión Bash independiente y un `export` temporal del script no se convierte automáticamente en configuración del entorno. Los valores que se necesiten después deben declararse en la configuración del entorno; no dependas del estado temporal de una shell de setup.

## Relación con CI

Los Secrets de GitHub Actions y los de Codex Cloud pertenecen a sistemas de almacenamiento distintos y no se sincronizan automáticamente. Puedes unificar los **nombres** para documentarlos mejor, pero no copies un mismo token de producción con más permisos de los necesarios para la tarea.

## Qué hacer tras una filtración

Revoca o rota las credenciales de inmediato. Después, elimina el valor expuesto de logs, chats, issues y el historial de Git. Borrar solo el archivo actual no invalida un Secret que ya se ha propagado.

## Fuentes oficiales

- [Cloud environments: variables and secrets](https://learn.chatgpt.com/docs/environments/cloud-environments)

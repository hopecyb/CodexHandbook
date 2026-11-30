---
legacyVerification:
  status: "verified"
  products: "Edición para organizaciones / funciones de equipo (según el plan)"
  basis: "El centro de ayuda actual de OpenAI y la documentación de plugins/aplicaciones siguen destacando que adoptar Codex/ChatGPT en equipo exige capacidades de gobernanza: acceso por roles, activación de plugins, aprobación de acciones, límites de datos y responsabilidad de auditoría. Esta página solo sirve de navegación para el capítulo de equipos y empresas; se centra en el modelo de gobernanza y el orden de lectura, sin depender de rutas concretas del panel de administración."
  checkedAt: "2026-07-26"
title: Equipos y empresas
description: Adopción, estándares, administración y gobernanza de seguridad para ampliar el uso de Codex sin perder el control.
sidebar:
  order: 70
locale: es
source_locale: zh-CN
source_revision: '62b8606'
translation_status: draft
translated_at: 2026-11-30
---

El capítulo **Equipos y empresas** se dirige a responsables de ingeniería y equipos de plataforma y seguridad. Su objetivo es pasar del uso individual de Codex a un uso en equipo que se pueda gestionar, auditar y evaluar retrospectivamente. Junto con la [ruta de aprendizaje para equipos](/es/guide/learning-paths/team/), este capítulo profundiza en la gobernanza y la implantación.

Si todavía usas Codex individualmente o estás aprendiendo los fundamentos, puedes dejar este capítulo para más adelante. Aquí se explica sobre todo cómo aclarar límites, procesos y responsabilidades cuando muchas personas lo usan conjuntamente.

Estas son las preguntas principales:

- Quién puede usarlo
- Dentro de qué límites puede actuar
- Cómo rastrear los problemas
- Cómo aprobar extensiones de alto riesgo

![Ilustración: un equipo y varios Agent colaboran en torno a reglas compartidas, rodeados de barreras de protección; una persona firma la aprobación en la mesa de revisión](/illustrations/es/team-guardrails.webp)

## Contenido del capítulo

- [Mantenimiento de instrucciones compartidas y Skill](/es/guide/team-enterprise/shared-instructions-maintenance/): revisión, versiones, retirada y comprobación trimestral.
- [Límites de coste y uso](/es/guide/team-enterprise/cost-and-usage-guardrails/): presupuestos por tarea, condiciones de parada e informes semanales de equipo.

- El camino del piloto en un equipo pequeño a la adopción en toda la organización
- Seguridad, cumplimiento y riesgos de las extensiones (Plugin/MCP)
- Referencias cruzadas a otros capítulos de este manual

## A quién se dirige

| Rol | Lecturas iniciales recomendadas |
|---|---|
| EM / responsable | [Modelo de amenazas](/es/guide/team-enterprise/security/threat-model/) · [Uso aceptable](/es/guide/team-enterprise/governance/acceptable-use/) |
| Ingeniería de plataforma | [Reglas de equipo](/es/guide/customization/rules/team-rules/) · [Hooks](/es/skills/hooks/hooks-overview/) |
| Seguridad | [Riesgos de Plugin y MCP](/es/guide/team-enterprise/security/plugin-and-mcp-risk/) · [Inyección de prompts](/es/guide/team-enterprise/security/prompt-injection/) |

## Modelo de gobernanza (conceptual)

```text
Políticas (gestionadas por la organización, AUP)
    ↓
Estándares (AGENTS.md, lista de extensiones aprobadas)
    ↓
Ejecución (reglas, Sandbox, Hooks, CI)
    ↓
Observación (auditoría, métricas, retrospectivas)
```

## Navegación del capítulo (primeros pasos)

| Tema | Página |
|---|---|
| Seguridad | [Modelo de amenazas](/es/guide/team-enterprise/security/threat-model/) · [Riesgos de Plugin/MCP](/es/guide/team-enterprise/security/plugin-and-mcp-risk/) · [Inyección de prompts](/es/guide/team-enterprise/security/prompt-injection/) |
| Gobernanza | [Política de uso aceptable](/es/guide/team-enterprise/governance/acceptable-use/) |

La hoja de ruta incorporará apartados como adoption, administration y deployment-patterns. Consulta [chapter-outline](https://github.com/hopecyb/CodexHandbook/blob/main/docs/planning/chapter-outline.md) (documento de planificación del repositorio).

## Relación con la configuración personalizada

- La capa gestionada por la organización en [prioridad de AGENTS.md](/es/guide/customization/agents-md/scope-and-precedence/)
- [Política de reglas de equipo](/es/guide/customization/rules/team-rules/)

## Errores habituales

- Comprar puestos sin establecer formación ni estándares
- Convertir una relajación del Sandbox individual en el valor predeterminado de la organización
- Aprobar todos los Plugin comunitarios sin mantener una lista

## Lista de aceptación

- [ ] Existe una AUP por escrito o una política equivalente
- [ ] Las extensiones de alto riesgo tienen un proceso de aprobación
- [ ] Los contactos para incidentes están definidos (seguridad/plataforma)

## Malentendidos habituales

### 1. Si lo uso por mi cuenta, ¿necesito leer este capítulo?

No hace falta profundizar ahora.  
Pero conviene saber que, cuando Codex pasa de herramienta personal a sistema de equipo, las cuestiones por resolver van más allá de cómo redactar prompts.

### 2. ¿Por qué se habla tanto de auditoría, gobernanza y políticas?

En un entorno de equipo, el mayor riesgo es que los límites se vuelvan cada vez más difusos cuando muchas personas lo usan juntas durante mucho tiempo.

### 3. Si solo quiero entender los conceptos, ¿por dónde empiezo?

Puedes empezar por:

- [Riesgos de Plugin y MCP](/es/guide/team-enterprise/security/plugin-and-mcp-risk/)
- [Política de uso aceptable](/es/guide/team-enterprise/governance/acceptable-use/)

Si ahora te interesa sobre todo empezar a usarlo individualmente, deja este capítulo para más adelante; vuelve cuando comiences a impulsar la adopción en equipo, gestionar permisos o controlar riesgos.

---
title: Lista de seguridad para principiantes
description: Comprobaciones de seguridad obligatorias antes del primer uso.
locale: es
source_locale: zh-CN
source_revision: '86dc9e7'
translation_status: reviewed
translated_at: 2026-07-28
reviewed_at: "2026-11-30"
sidebar:
  order: 120
legacyVerification:
  status: verified
  products: App / CLI / IDE
  basis: Se cruzó con las secciones ya verificadas de Aprobación, Sandbox y red, revisión de resultados y deshacer/recuperar; esta página solo indica las premisas de seguridad y las prácticas de bajo riesgo que conviene confirmar antes del primer uso, sin depender de detalles de interfaz del producto.
  checkedAt: '2026-07-26'
---

Antes del primer uso, pregúntate: «Si se equivoca, ¿pagaré un precio demasiado alto?»

Esta lista existe para bajar el riesgo del primer uso.

Marca antes de empezar:

- [ ] Uso un directorio de práctica descartable, no un repositorio de producción
- [ ] En el directorio no hay claves reales, contraseñas ni datos privados de clientes
- [ ] He comprobado el directorio de trabajo y qué archivos se pueden modificar. No confío en que aparezca una solicitud de aprobación para evitar un error.
- [ ] No aprobaré comandos o peticiones de red que no entienda
- [ ] Revisaré el Diff antes de aceptar el resultado
- [ ] Sé cómo [deshacer](/es/guide/getting-started/undo-and-recover/)

Conceptos de apoyo: [Permisos y Aprobaciones](/es/guide/foundations/permissions-and-approvals/) · [Sandbox y red](/es/guide/foundations/sandbox-and-network/).

## Malentendidos frecuentes

### 1. La lista de seguridad solo es para gente especialmente cautelosa

Está pensada para quien empieza: la primera vez es fácil sobreestimar que «debería entenderlo todo».

### 2. Si no pulso comandos peligrosos, ya es suficiente

Los problemas más frecuentes la primera vez son:

- Usar el proyecto equivocado
- Incluir archivos sensibles
- No revisar el Diff
- No haber pensado cómo deshacer

### 3. Puedo aprender sobre la marcha sin confirmar esto antes

Puedes aprender usándolo, pero pasar por estos puntos antes de empezar es más seguro.

La primera vez con Codex, baja primero el coste de equivocarte; después todo será más fácil.

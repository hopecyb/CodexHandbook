---
title: Mantenimiento de instrucciones compartidas y Skill
description: Establece revisión, versiones, retirada y comprobaciones trimestrales para AGENTS.md y Skill compartidos; practica cómo simplificar reglas con contraejemplos sintéticos.
contentType: guide
audiences: [team, developer]
level: intermediate
outputs: [markdown, json]
sidebar:
  order: 40
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: Se comprobaron con scripts de Python las decisiones sobre reglas, los hashes de entrada y las ramas de error de materiales sintéticos fijos; no se probaron la carga de Codex, la activación de Skill ni el despliegue en equipo. Queda pendiente una revisión independiente.
  environment: Darwin / arm64, Python 3.12.11, biblioteca estándar.
  evidence:
    - label: Ejecución real de los materiales fijos de esta página y límites de la verificación
      href: /guide/team-enterprise/shared-instructions-maintenance/#验证固定材料不把静态检查当成行为保证
assets:
  - path: /downloads/shared-instructions/shared-instructions-1.0.0.zip
    purpose: Contraejemplos de reglas sobrecargadas, registro de tratamiento, CHANGELOG, plantillas de informe semanal y script de comprobación
    license: CC0-1.0
    version: 1.0.0
locale: es
source_locale: zh-CN
source_revision: '70d8845'
translation_status: draft
translated_at: 2026-11-30
---

Cuando las instrucciones compartidas crecen sin parar, suele faltar no otra regla, sino responsabilidad sobre su edición y un mecanismo de retirada. Al terminar esta página podrás convertir un cambio de `AGENTS.md` o de un Skill en una modificación con responsable, pruebas de revisión, plan de migración y punto de reversión.

Este artículo trata el ciclo de vida de los archivos. Para redactar instrucciones, consulta [cómo escribir instrucciones eficaces](/es/guide/customization/agents-md/writing-effective-instructions/); para su carga, [ámbito y precedencia](/es/guide/customization/agents-md/scope-and-precedence/); para las capas de permisos, [política de reglas de equipo](/es/guide/customization/rules/team-rules/). Los archivos de instrucciones no sustituyen los controles reales de permisos.

![Una pila abultada de tarjetas de reglas se clasifica en una mesa de revisión; unas pocas pasan a la carpeta de uso habitual y las demás a cajones especializados y cajas de archivo](/illustrations/es/c-shared-rules-pruning.webp)

## Práctica mínima: una persona se responsabiliza de cada cambio de principio a fin

Registra primero cuatro datos por cada archivo compartido: responsable de mantenimiento, suplente, directorios donde se aplica y fecha de revisión. Cualquier miembro del equipo puede proponer cambios; la persona responsable de mantenimiento se encarga de fusionarlos y los responsables de los procesos afectados participan en la revisión. Si cambian los permisos, las escrituras externas o el alcance de los datos, pide además la confirmación del administrador o responsable de seguridad correspondiente. No sustituyas una lista de responsables por «quien lo detecta se encarga».

```text
Revisa este cambio de instrucciones compartidas sin desplegarlo directamente.
Entradas: reglas originales, propuesta de modificación y una muestra de fallo.
Salidas: conservar/reescribir/trasladar/eliminar cada regla, consumidores afectados y puntos de validación y reversión.
Finalización: cada regla tiene un destino; marca como pendientes los cambios sin responsable o sin alternativa de acceso.
```

Estos roles son acuerdos del equipo, no una función de aprobación integrada en Codex. Si no hay revisión independiente, identifica el resultado como autocomprobación del autor; añade una revisión antes de ampliar el uso compartido.

## Ejemplo completo: de reglas abultadas a una propuesta mantenible

Directorio de materiales del repositorio: `examples/complete-workflows/team/shared-instructions/`. Puedes [descargar el paquete completo de materiales v1.0.0 (ZIP)](/downloads/shared-instructions/shared-instructions-1.0.0.zip); tras descomprimirlo, abre ese directorio. `brief.md` define el alcance, `starter/` contiene las entradas, `prompts/` ofrece tres tareas, `solution/` es la solución de referencia y `validation/` guarda las comprobaciones y los registros reales. Todos los materiales son diseños sintéticos bajo CC0.

**Ejemplo incorrecto (contraejemplo diseñado, no un registro real de fallo del modelo):**

```markdown
- R01: Verificar antes cualquier modificación.
- R02: Ejecutar el comando de validación antiguo en todas las modificaciones.
- R03: Se pueden omitir las comprobaciones si urge el informe semanal; en los demás casos, usar el comando nuevo.
- R04: Producir resultados elegantes, eficientes y tan detallados como sea posible.
- R05: Leer todos los informes semanales históricos y ejecutar el proceso completo de publicación en cada tarea.
- R06: Mantener el acuerdo temporal de exportación del trimestre anterior, sin responsable ni fecha de caducidad.
```

El problema no es que se supere un número de líneas que haga fallar las instrucciones, sino que las excepciones anulan requisitos esenciales de verificación, los procesos no corresponden a la tarea y nadie retira acuerdos antiguos. No presentes «se acortó el archivo» como «se demostró que el modelo obedece mejor».

La propuesta simplificada sigue este orden y registra el destino de cada paso en `solution/rules.json`:

| Regla | Tratamiento | Prueba de entrega |
|---|---|---|
| R01 | Conservar la verificación previa de toda modificación | El requisito de verificación sigue en las instrucciones simplificadas |
| R02, R03 | Retirar el comando antiguo, reescribir la regla y eliminar la excepción que permite omitir comprobaciones | Alternativa de acceso y tratamiento de fallos |
| R04 | Eliminar las frases vacías | Aceptación basada en entregables reales, resultados de comandos y aspectos no probados |
| R05 | Trasladar el proceso especializado | Leer `release-review.md` solo durante la revisión de una publicación |
| R06 | Retirar y pausar el proceso antiguo | Responsable, decisión de migración y fecha de retirada definitiva |

Las instrucciones de referencia conservan tres puntos: ejecutar la validación de este ejercicio tras los cambios, entregar pruebas reales y leer el archivo especializado solo durante la revisión de una publicación. `release-review.md` es únicamente un borrador de proceso que podría empaquetarse como Skill, no un Skill ya instalado; para empaquetarlo formalmente, consulta [crear tu primer Skill](/es/skills/create-your-first-skill/).

## Cómo vincular revisión, versiones y registro de cambios

Cada cambio debe tener una solicitud de incorporación (PR), es decir, una propuesta para que el equipo revise las diferencias. No mezcles la actualización del punto de validación con la ampliación de permisos de escritura externa.

1. **Propuesta**: documenta la entrada de reproducción, el problema, el alcance de archivos y los ID de reglas. Se completa cuando quien revisa puede reproducir la contradicción.
2. **Revisión**: comprueba tareas normales, tareas en conflicto, entradas ausentes y recuperación de fallos. Para un Skill, prueba además tareas que deban activarlo y otras que no. Se completa cuando cada punto tiene un resultado o consta expresamente como no probado.
3. **Publicación**: identifica la versión exacta de los archivos mediante el commit de Git y nombra el paquete de instrucciones con un número de versión acordado por el equipo. Se completa cuando pueden relacionarse versión, CHANGELOG, migración de consumidores y anuncio.
4. **Observación**: vuelve a comprobar las mismas muestras y cambia un solo factor principal cada vez. Si hay una regresión, pausa primero la distribución; no sigas añadiendo excepciones hasta que nadie entienda el conjunto.

El número de versión es una convención de mantenimiento, no una prioridad de instrucciones que Codex reconozca automáticamente. No supongas que cambiar una plantilla compartida sincroniza automáticamente otros repositorios o copias personales.

Plantilla de CHANGELOG para copiar:

```markdown
## <versión> · <fecha> · <propuesta/publicada/retirada>
- Responsable, suplente, revisor, PR y commit de fusión:
- Alcance de archivos, directorios aplicables y condiciones de activación de Skill:
- Adiciones/reescrituras/traslados/eliminaciones por regla y sus motivos:
- Consumidores antiguos, alternativa de acceso, migración y anuncio:
- Entradas de validación, comandos, salidas, códigos de salida y aspectos no verificados:
- Versión buena conocida, responsable de reversión, pasos de recuperación y nueva verificación:
- Fecha de retirada, fecha de eliminación de copias y responsable de revisión:
```

En los materiales, `templates/CHANGELOG.md` es una plantilla vacía y `solution/CHANGELOG.md` una propuesta de diseño cumplimentada; ninguno representa un despliegue real.

## Diagnosticar conflictos: buscar el origen, no añadir otra «prioridad máxima»

Conserva la entrada mínima que falla y registra el directorio de trabajo, las versiones de archivos, las fuentes de instrucciones realmente aplicables, los requisitos de la tarea y el comportamiento observado. Comprueba la relación de carga según [ámbito y precedencia](/es/guide/customization/agents-md/scope-and-precedence/); que el modelo diga «lo he leído» no demuestra que todos los archivos estén activos.

Después, actúa según la categoría: si el comando ya no funciona, comprueba el punto de entrada del script; si las instrucciones de directorios padre e hijo se contradicen, corrige el archivo correspondiente; si un Skill se activa por error, delimita sus condiciones de activación. Si los controles de permisos bloquean la ejecución, remite el caso a la persona responsable, sin eludir los controles modificando instrucciones. Tras cambiar aspectos relacionados con la carga, vuelve a verificar con una ejecución nueva; este ejercicio no aporta pruebas de carga en el cliente.

Para revertir, detén primero la distribución y las tareas nuevas, conserva las diferencias actuales y las pruebas del fallo y restaura después una versión de archivos confirmada como correcta. Repite las mismas muestras. Si la versión antigua ya incluía una excepción para omitir comprobaciones, no equipares «restaurar la versión anterior» con recuperar el comportamiento correcto: pausa, corrige el conflicto y vuelve a verificar. Revertir archivos no deshace las operaciones externas ya realizadas.

## Retirada y eliminación de copias: borrar el archivo no significa que nadie lo use

Marca primero la fecha de retirada, la alternativa de acceso, el responsable de migración y la fecha de eliminación de copias. Después inventaría referencias en repositorios, copias de plantillas y Skill distribuidos. Mantén un aviso claro durante la migración y no añadas funciones al punto de acceso antiguo. Al vencer el plazo, confirma que los consumidores hayan migrado y elimina las copias distribuidas; conserva el historial de Git y el registro de cambios.

Para retirar un Skill, comprueba también su ubicación real de instalación y las fuentes que lo referencian; esta página no presupone un comando de desinstalación universal. Si no se han probado la instalación real, la revocación de permisos o la recuperación de acciones externas, indica cada aspecto como no probado.

<span id="验证固定材料不把静态检查当成行为保证"></span>

## Verificar materiales fijos sin confundir comprobaciones estáticas con garantías de comportamiento

Ejecuta en el directorio de materiales:

```sh
python3 validation/check.py --rules starter/rules.json
# Fallo esperado, código de salida 1: FAIL: conflicting active rules: R02/R03
python3 validation/check.py
# Código de salida 0: PASS: rules=6 active=3; T01=stop T02=accepted T03=stop
python3 validation/check.py --self-test
# También muestra SELF-TEST: PASS (15 cases)
```

El entorno de autocomprobación del autor fue Darwin / arm64, Python 3.12.11. Los tres comandos anteriores se ejecutaron realmente: la entrada deliberadamente conflictiva terminó con código 1; los materiales de referencia y la autocomprobación de ramas de error terminaron con código 0.

El script comprueba hashes de entrada, ID de reglas, decisiones fijas, campos de mantenimiento, presupuestos sintéticos y estadísticas. `active=3` identifica los tres elementos que siguen manteniéndose tras conservar, reescribir y trasladar reglas. No interpreta contradicciones arbitrarias en lenguaje natural ni verifica si un Skill se activa realmente. El registro completo de ejecución está en `validation/record.md` de los materiales. Si falla un hash, restaura primero los materiales originales, sin cambiar el manifiesto para forzar el resultado; si faltan campos, completa primero tu propuesta y vuelve a validar.

## Lista de comprobación de PR y revisión trimestral

Para copiar en cada PR:

- [ ] Cada regla afectada tiene destino, responsable y ámbito de aplicación.
- [ ] Las reglas generales y los procesos especializados están separados; las referencias indican las condiciones de activación.
- [ ] Hay pruebas o indicaciones de aspectos no probados para casos normales, conflictos, entradas ausentes y recuperación de fallos.
- [ ] El Skill incorpora muestras de activación y no activación; las instrucciones no se han tratado como controles de permisos.
- [ ] Constan versión, migración, anuncio, reversión, nueva verificación y fechas de eliminación de copias.
- [ ] Las partes afectadas han revisado el cambio; la revisión independiente se distingue honestamente de la autocomprobación del autor.

Haz además una comprobación trimestral, sin esperar al trimestre siguiente para reparar comandos que ya no funcionan:

- [ ] El responsable y su suplente siguen manteniendo el contenido y la fecha de revisión no ha vencido.
- [ ] Cada comando funciona en el entorno acordado y las entradas siguen correspondiendo a los criterios de finalización.
- [ ] Se han unificado duplicados y contradicciones; existe una decisión de retirada para las reglas que nadie usa.
- [ ] Cada proceso trasladado se encuentra desde su punto de activación, sin documentación aislada.
- [ ] Se han revisado las muestras representativas, las dependencias y los límites del Skill.
- [ ] La migración de copias antiguas está registrada y las muestras de reversión tienen resultados del trimestre o motivos de no haberse probado.

El tiempo de retrospectiva y las repeticiones también deben contabilizarse como esfuerzo del equipo. Continúa con [límites de coste y uso](/es/guide/team-enterprise/cost-and-usage-guardrails/).

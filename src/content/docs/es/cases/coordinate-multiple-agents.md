---
caseCategory: team
directoryOrder: 115
contentType: case
casePreparation: repository
audiences: [developer]
level: intermediate
estimatedMinutes: 40
outputs: [code, tests, markdown]
title: "Coordinar varios Agent:practicar la división y la integración con tres archivos"
description: "Practica límites de escritura por archivo, aceptación individual, comprobaciones de integración y recuperación de conflictos con un proyecto sintético de etiquetas."
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: "El autor ejecutó el ejemplo fijo:4 fallos iniciales, 4 pruebas aprobadas tras el cambio de referencia y 4 fallos tras restaurar con el parche inverso; se rechazó un conflicto de parches sobre el mismo archivo y, tras recuperarlo, pasaron las 4 pruebas. No se probó la asignación paralela a modelos."
  environment: "macOS, Node.js v22.16.0, Python 3.12.11 y Git 2.54.0; sin dependencias de terceros."
  evidence:
    - label: "Ver el código del ejercicio y el registro de ejecución"
      href: https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/multi-agent-split
assets:
  - path: /downloads/multi-agent-split/multi-agent-split-1.0.0.zip
    purpose: Proyecto sintético con límites de escritura en tres archivos, plantilla de división, ejemplos de conflicto y script de reversión
    license: CC0-1.0
    version: 1.0.0
locale: es
source_locale: zh-CN
source_revision: '65444d2'
translation_status: draft
translated_at: 2026-11-30
---

Que tres ejecutores digan «terminado» no significa que sus resultados funcionen juntos. Este proyecto sintético de etiquetas, formado por tres archivos, sirve para dividir una tarea en cambios sin solapamientos y reunirlos bajo un mismo acuerdo de aceptación.

Al terminar podrás redactar una tabla de reparto con límites por archivo y comandos de aceptación, y resolver el conflicto de dos Agent que modifican la misma línea. La estimación editorial es de 30–45 minutos; debes saber copiar archivos y ejecutar Node.js y Python. Puedes empezar simulando las tres funciones de forma secuencial, sin depender de la asignación automática de ningún cliente.

![Las piezas de tres carriles de trabajo independientes pasan sus comprobaciones antes de llegar a una misma mesa de montaje](/illustrations/es/a2-parallel-lanes.webp)

## Completa primero una tarea mínima

[Descargar el paquete completo del ejercicio v1.0.0 (ZIP)](/downloads/multi-agent-split/multi-agent-split-1.0.0.zip), u obtén los materiales completos del [directorio del ejercicio](https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/multi-agent-split) y ejecuta allí estos comandos Bash. Si ya existe `work/`, conserva el registro anterior y usa otra copia del ejercicio, sin sobrescribir resultados existentes.

```sh
test ! -e work && cp -R starter work
cp validation/*.test.mjs work/
node --test work/normalize.test.mjs
```

Al inicio, el último comando **debe fallar**. Encarga primero a un ejecutor que corrija solo `work/normalize.mjs`; cuando pase esa misma prueba, practica el reparto entre tres. No uses el resultado aprobado de la solución de referencia como prueba de que has terminado tu trabajo.

## Tarea completa:fija las interfaces antes de trabajar en paralelo

El proyecto limpia `[' B ', 'a', 'b', ' ']` para obtener `['b', 'a', 'b']`, cuenta y ordena las etiquetas y genera dos líneas:`a: 1` y `b: 2`. Deben conservarse los duplicados; de lo contrario, faltará una aparición en el recuento. La entrada se limita a letras ASCII y espacios; no se tratan datos de producción.

Los materiales incluyen `brief.md`, `starter/`, `prompts/`, `solution/`, `failures/` y `validation/`, todos bajo CC0. Leed primero el brief en común y fijad la interfaz «array → objeto de recuentos → cadena» antes de modificar nada.

| Responsable | Único archivo editable | Comando de aceptación independiente (raíz del ejercicio) | Resultado esperado |
|---|---|---|---|
| A | `work/normalize.mjs` | `node --test work/normalize.test.mjs` | Eliminar vacíos, convertir a minúsculas y conservar duplicados; 1 prueba aprobada |
| B | `work/summarize.mjs` | `node --test work/summarize.test.mjs` | Acumular apariciones; 1 prueba aprobada |
| C | `work/format.mjs` | `node --test work/format.test.mjs` | Ordenar y generar la salida; 1 prueba aprobada |
| Integrador | Recibir los entregables anteriores archivo por archivo | `node --test work/*.test.mjs` | Pasan las 3 pruebas de módulos y 1 de integración |

La plantilla está en `prompts/split-template.md`. En una tarea real, especifica la base común, las dependencias de solo lectura, las condiciones de bloqueo y la aceptación; evita límites vagos como «encargarse del backend». El integrador copia previamente las pruebas; ninguno de los tres ejecutores las edita.

### Subtarea A:limpieza

```text
Lee brief.md y validation/normalize.test.mjs sin consultar solution.
Modifica solo work/normalize.mjs: quita espacios de los extremos, convierte a minúsculas,
elimina entradas vacías y conserva duplicados.
Mantén la interfaz; los demás archivos son de solo lectura. No cambies pruebas,
añadas dependencias, hagas commits ni pushes.
Ejecuta node --test work/normalize.test.mjs.
Entrega el diff de este archivo, la salida real, el código de salida y lo no verificado;
si hay un conflicto de límites, detente e informa.
```

### Subtarea B:recuento

```text
Lee brief.md y validation/summarize.test.mjs sin consultar solution.
Modifica solo work/summarize.mjs: acumula etiquetas repetidas y devuelve un objeto vacío
para un array vacío.
Mantén la interfaz; los demás archivos son de solo lectura. No cambies pruebas,
añadas dependencias, hagas commits ni pushes.
Ejecuta node --test work/summarize.test.mjs.
Entrega el diff de este archivo, la salida real, el código de salida y lo no verificado;
si hay un conflicto de interfaz, detente e informa.
```

### Subtarea C:formato

```text
Lee brief.md y validation/format.test.mjs sin consultar solution.
Modifica solo work/format.mjs: genera tag: count en orden ASCII ascendente de etiquetas,
uniendo las líneas con saltos de línea.
Un objeto vacío produce una cadena vacía. Mantén la interfaz; los demás archivos son
 de solo lectura. No cambies pruebas, añadas dependencias, hagas commits ni pushes.
Ejecuta node --test work/format.test.mjs.
Entrega el diff de este archivo, la salida real, el código de salida y lo no verificado;
si hay un conflicto de límites, detente e informa.
```

Los tres prompts del paquete se pueden copiar por separado. Si hace falta cambiar una interfaz, el integrador detiene las tareas afectadas, actualiza el acuerdo común y vuelve a asignarlas; no deja que cada persona adapte su propia interfaz.

## Lista de comprobación antes de integrar

- [ ] Cada entrega parte del mismo hash original y contiene solo su archivo.
- [ ] No cambian las interfaces de los tres módulos ni la semántica de los duplicados.
- [ ] Se incluyen los comandos, las salidas reales y los puntos no verificados de cada entrega.
- [ ] La copia de integración recibe los archivos uno a uno, sin sustituir directorios completos que sobrescriban trabajo ajeno.
- [ ] Se ejecutan las 4 pruebas en la copia de integración; no se deduce un resultado conjunto de tres aprobaciones aisladas.
- [ ] Una persona lee el diff y comprueba que no se han eliminado o modificado pruebas, añadido dependencias ni aplicado formato ajeno a la tarea.

## Ejemplo de fallo:dos Agent modifican el mismo archivo

**Contraejemplo diseñado, no una conversación real con un modelo.** `failures/agent-a.patch` conserva los duplicados; `agent-b.patch` añade eliminación de duplicados en la misma línea. Ambos creen haber terminado la «limpieza», pero B rompe el acuerdo de recuento.

El script del autor aplicó A en una copia temporal y después comprobó B con `git apply --check`, que terminó con código 1. B sí se aplica sobre la base original, lo que demuestra que el fallo procede del cambio de base de la entrega. Que un texto se pueda integrar tampoco garantiza que su semántica de negocio sea correcta.

Pasos de recuperación:

1. Detén las escrituras sobre el mismo archivo y guarda ambos parches y la salida del fallo.
2. Comprueba en el brief que deben conservarse los duplicados y asigna el archivo exclusivamente a A.
3. En una copia inicial nueva, recibe A y los resultados de recuento y formato originalmente asignados a B/C; rechaza el parche de eliminación de duplicados.
4. Ejecuta la prueba de integración, confirma que el recuento de `b` sigue siendo 2 y registra la decisión antes de continuar la integración.

El mal prompt «optimizad juntos este directorio; quien termine primero lo sobrescribe» puede sustituirse por «cada persona solo tiene un archivo editable; los conflictos de interfaz compartida los resuelve el integrador, sin sobrescribir por cuenta propia».

## Verificación y recuperación ante fallos

Ejecuta desde la raíz del ejercicio:

```sh
python3 validation/check.py
```

Resultado real:4 fallos iniciales → 4 pruebas aprobadas tras el cambio → 4 fallos tras revertir en otra copia; comprobación de conflicto con salida 1 → 4 pruebas aprobadas tras restaurar la semántica elegida. El propio script termina con código 0 y la última línea es `result: PASS; starter hashes unchanged; rollback restored baseline`.

El registro está en `VERIFICATION.txt` y `validation/run-output.json`; los hashes originales están en `validation/input-manifest.json`. Es una autocomprobación de un ejemplo fijo:no demuestra que tres modelos hayan trabajado realmente en paralelo ni comprueba tu `work/`. Debes ejecutar las pruebas de módulos e integración anteriores sobre tu entrega.

Si las pruebas unitarias pasan pero la integración falla, revisa las interfaces y la semántica de duplicados; si falla la comprobación del parche, revisa la base común y no fuerces su aplicación; si no se encuentran las pruebas, comprueba el directorio actual y las rutas de copia. Para recuperarte, conserva el trabajo existente y empieza de nuevo en otra copia, sin cambiar las pruebas para eliminar el fallo.

Consulta la [guía de Subagent](/es/guide/agent-work/subagents/) para conocer los puntos de asignación y los conceptos; para convertir este reparto en un proceso duradero, lee el [flujo de colaboración entre varios Agent](/es/cases/workflows/multi-agent-coordination/). Esta página se limita a la entrega y aceptación de este ejercicio.

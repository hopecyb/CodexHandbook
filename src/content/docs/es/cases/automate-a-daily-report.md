---
caseCategory: team
directoryOrder: 110
contentType: case
title: "Automatizar el informe diario:de una instantánea sin conexión a un informe verificable"
description: "Practica la automatización de informes diarios con instantáneas sintéticas de commits, CI y PR; incluye implementación de referencia, datos vacíos, marcas de tiempo corruptas, comprobación independiente y recuperación."
audiences: [team, developer]
task: daily-report
casePreparation: repository
level: beginner
estimatedMinutes: 75
outputs: [markdown, python]
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: "Se ejecutaron la implementación de referencia en Python y la comprobación independiente, con 19 casos CLI y hashes de entrada; solo se verificaron materiales sintéticos sin conexión, no integraciones con plataformas reales, ejecución programada ni uso por lectores comunes."
  environment: "Darwin / arm64, Python 3.12.11; solo biblioteca estándar, sin red ni dependencias de terceros."
  evidence:
    - label: "Ver el registro de ejecución de esta página"
      href: "#实际运行记录"
prev:
  link: /es/cases/
  label: "Elegir una tarea práctica"
next:
  link: /es/skills/examples/automation-skill/
  label: "Consolidar un Skill de automatización"
assets:
  - path: /downloads/daily-report/daily-report-1.0.0.zip
    purpose: Instantánea sin conexión, script de informe diario de referencia, script de comprobación y ejemplos de fallo
    license: CC0-1.0
    version: 1.0.0
locale: es
source_locale: zh-CN
source_revision: '93c71a3'
translation_status: draft
translated_at: 2026-11-30
---

Esta página aborda una tarea repetitiva:preparar cada día un informe a partir de commits, integración continua (CI, el proceso que ejecuta comprobaciones automáticamente) y solicitudes de incorporación de cambios (PR), sin convertir «no hay registros» en «todo funciona bien». Al terminar podrás entregar un informe Markdown con fuentes y criterios explícitos, y hacer que el mismo script se detenga claramente ante entradas incorrectas.

El ejercicio usa el repositorio ficticio `sample-lantern`; no lee el repositorio actual del manual ni exige una cuenta real en ninguna plataforma. Los 60–90 minutos son una estimación editorial, no cronometrada con lectores. Basta con saber ejecutar comandos de terminal; la implementación de referencia requiere Python 3.10+, sin instalar paquetes de terceros.

![Tres grupos de registros pasan por un embudo con compuerta para formar un informe; los registros anómalos quedan fuera pendientes de comprobación](/illustrations/es/a1-daily-report-gate.webp)

## Ejemplo mínimo

Observa primero la relación entre la entrada y la salida completas, sin apresurarte a programar una ejecución diaria. Abre `examples/complete-workflows/team/daily-report/` en el repositorio; todos los comandos siguientes se ejecutan allí:

```sh
python3 scripts/generate-daily.py starter/snapshot.json
```

El comando imprime Markdown en la salida estándar, es decir, donde la terminal muestra los resultados; no guarda automáticamente un archivo. Las líneas clave de la salida normal son:

```text
提交数：2
运行数：2；成功：1；失败：1；待定：0
开放数：2
```

Hay un fallo de CI, pero el generador termina con código `0`:ha informado correctamente del fallo, no ha indicado que todas las pruebas pasen. La entrada, la generación del informe y las comprobaciones del proyecto son tres niveles distintos; no los describas todos con un único «éxito».

El ejercicio todavía no incluye un recopilador en tiempo real. Una «instantánea del repositorio» es un archivo JSON con los commits, las ejecuciones de CI y el estado de los PR visibles en un momento fijo. Se genera sintéticamente con un script, no mediante `git log`; así se pueden repetir las mismas comprobaciones de casos límite con cualquier copia de la misma versión de los materiales.

## Materiales y acuerdo de entrega

[Ver el README de materiales](https://github.com/hopecyb/CodexHandbook/blob/main/examples/complete-workflows/team/daily-report/README.md). También puedes [descargar el paquete completo del ejercicio v1.0.0 (ZIP)](/downloads/daily-report/daily-report-1.0.0.zip). No confundas las rutas de repositorio siguientes con páginas internas del navegador.

```text
daily-report/
├── README.md、LICENSE.md、brief.md
├── starter/
│   ├── snapshot.json、data-dictionary.md
│   └── failures/empty.json、bad-timestamp.json
├── prompts/01-explore.md、02-implement.md、03-accept.md
├── scripts/make-fixtures.py、generate-daily.py
├── solution/daily.md、empty.md
└── validation/check.py、input-manifest.json、record.md
```

`brief.md` contiene el encargo; `starter/`, la entrada original; `prompts/` separa exploración, implementación y aceptación; `solution/` guarda salidas de referencia estáticas; y `validation/`, comprobaciones independientes y evidencia real. El directorio conserva además diffs anteriores y posteriores a la edición y materiales de autocomprobación de reversión, descritos en el README; no son dependencias de ejecución del informe.

Durante el ejercicio escribe tu implementación y tus informes solo en `my-output/`, sin cambiar los materiales de referencia. Todas las entradas de demostración son sintéticas; consulta la licencia en `LICENSE.md`. No hace falta copiar historial real de repositorios, registros de trabajo ni credenciales de plataformas.

## Ejercicio completo

### 1. Explora primero la entrada y confirma qué cuenta el «informe diario»

Entrega este prompt a Codex para que lea primero los materiales, sin escribir código directamente:

```text
Lee brief.md, starter/data-dictionary.md y starter/snapshot.json.
No consultes todavía scripts ni solution. Enumera rutas de entrada, campos, intervalo
e ID incluidas y excluidas.
Distingue el filtrado temporal de commits y CI del criterio de instantánea de los PR.
Explica cómo tratar arrays vacíos, archivos ausentes y marcas de tiempo incorrectas.
Propón secciones de salida y una tabla de códigos de salida; no adivines causas
de fallos de CI que no aparecen en la instantánea.
```

El intervalo de la instantánea va de `2026-11-29T09:00:00+08:00` a `2026-11-30T09:00:00+08:00`, hora de Pekín, e incluye el inicio pero excluye el final. Así, al enlazar dos periodos, un commit en el límite superior no se cuenta dos veces.

| Datos | Criterio de inclusión | Resultado del ejemplo fijo |
|---|---|---|
| Commits | Fecha del commit dentro del intervalo | `a100001` y `a100002`, 2 en total |
| CI | Fecha de ejecución dentro del intervalo; cada ejecución se cuenta por separado | `ci-101` correcto, `ci-102` fallido |
| PR | `state=open` en la instantánea, incluidos borradores | 21 pendiente de revisión y 22 borrador, 2 en total |

`a100003` precede al inicio en un segundo; `a100004` coincide exactamente con el final:ambos se excluyen. `ci-100` es anterior al intervalo y no se usa su éxito para ocultar el fallo dentro del periodo. El PR 20 está cerrado y no entra en la lista de abiertos.

Los PR no tienen fecha de creación, por lo que el informe solo puede decir «abiertos actualmente», no «dos nuevos PR hoy». Del mismo modo, la instantánea de CI no incluye registros, duración ni relación con commits:no permite afirmar «el fallo se debe a problemas de calidad del código» ni «este commit ya ha pasado las pruebas». Conserva las carencias de datos en lugar de rellenarlas con una narración fluida.

### 2. Convierte los criterios en un programa repetible

Tras confirmar los criterios, usa `prompts/02-implement.md`. Puedes copiar los requisitos centrales así:

```text
Implementa el generador diario en my-output/generate-daily.py usando solo
la biblioteca estándar de Python.
Interfaz: python3 my-output/generate-daily.py starter/snapshot.json.
Valida primero todos los campos, tipos, ID únicas y fechas con zona horaria;
después filtra incluyendo el inicio del intervalo y excluyendo el final.
Emite Markdown con secciones fijas por stdout y diagnósticos por stderr;
si el formato es incorrecto, no emitas un informe parcial.
Códigos de salida: 0, éxito, incluidos arrays vacíos; 1, entrada ausente o ilegible;
2, error de codificación/JSON/estructura/tiempo.
Usa orden estable y conserva CI failure, PR en borrador y explicación de fuentes.
No cambies entradas, respuestas de referencia ni validador; no ejecutes git,
accedas a la red ni envíes mensajes.
```

La implementación de referencia está en `scripts/generate-daily.py`. En vez de pedir al modelo que interprete los datos cada día, confía las reglas ya confirmadas a código determinista. Una entrada idéntica debe producir exactamente los mismos bytes, para facilitar la comparación y detectar cambios inesperados.

La validación precede al filtrado. Incluso si los caracteres corruptos aparecen en un registro fuera del intervalo, se devuelve un error de formato:no se puede descartarlo primero y fingir que los datos están completos. Las fechas deben incluir zona horaria, tener precisión de segundos y ser válidas. El programa acepta una representación UTC equivalente, pero no adivina «ayer a las nueve» sin zona horaria.

Los campos de texto deben ser no vacíos y de una sola línea; los caracteres especiales de Markdown se escapan para que los títulos no se conviertan accidentalmente en enlaces o tablas. Los campos de primer nivel y de cada fila deben coincidir estrictamente con el diccionario. Si evolucionan, hay que revisar primero la versión y las pruebas, no descartar nuevos campos en silencio.

### 3. Compara el informe de referencia, no solo un total

La respuesta `solution/daily.md` tiene cinco partes:fuente e intervalo, cambios, CI, PR abiertos y tareas pendientes. Las tareas solo piden revisar manualmente los registros de `ci-102` y aclaran que la instantánea no incluye la causa del fallo; no afirman haberla localizado ni corregido.

Guarda tu salida en un directorio independiente:

```sh
mkdir -p my-output
python3 my-output/generate-daily.py starter/snapshot.json > my-output/daily.md
```

Si quieres empezar reproduciendo la implementación de referencia, sustituye el programa del segundo comando por `scripts/generate-daily.py`. No sobrescribas `solution/daily.md`:mezclarías «mi resultado» y «respuesta de referencia» y perderías una base de comparación.

Atención:`>` crea o trunca el archivo de salida antes de ejecutar el programa. Aunque el generador no escriba un cuerpo parcial, un comando fallido puede dejar un archivo vacío. Esta redirección sirve para el directorio de práctica, pero no debe sobrescribir directamente un informe ya publicado. En un proceso real se revisan primero el resultado temporal y el código de salida, y después una persona confirma si sustituir la versión publicada.

## Contraejemplos y reformulación

### Contraejemplo 1:datos vacíos convertidos en «hoy han pasado todas las pruebas»

`starter/failures/empty.json` conserva el nombre del repositorio y un intervalo válido, pero tiene los tres arrays vacíos. Es un escenario de fallo diseñado para enseñar, no una conversación real con un modelo. La entrada es válida:el generador debe terminar con `0`, mostrar los tres recuentos a cero e indicar «no hay registros de CI; no se infiere que las pruebas pasen».

```sh
python3 scripts/generate-daily.py starter/failures/empty.json
```

Sería incorrecto salir con `1` o copiar commits y conclusiones de pruebas de ayer para llenar el informe. Lo primero confunde «sin actividad» con «entrada inexistente»; lo segundo inventa registros de trabajo.

Prompt de reorientación:

```text
Los arrays vacíos solo indican que la instantánea actual no tiene registros;
no demuestran que las pruebas pasen ni que el servicio funcione.
Conserva el intervalo y muestra recuentos cero y ausencia de registros;
no reutilices registros del periodo anterior.
Deja «integridad de la entrada» como comprobación humana pendiente y no añadas
avances sin confirmar.
```

Para recuperarte, comprueba primero si realmente no hubo actividad en la exportación. Si faltan datos de origen, la etapa de recopilación debe volver a proporcionar el archivo; el generador no inventa lo que falta. No sustituyas `empty.json` por una instantánea de otra fecha solo para llenar el informe.

### Contraejemplo 2:una marca de tiempo corrupta se interpreta como esta mañana

`starter/failures/bad-timestamp.json` cambia una fecha por `昨日九点�`. Se espera código de salida `2`, salida estándar vacía y error estándar `ERROR format: invalid snapshot`.

```sh
python3 scripts/generate-daily.py starter/failures/bad-timestamp.json
```

Sería incorrecto eliminar el registro corrupto y continuar, o adivinar la hora según la zona actual del ordenador. Eso podría hacer que un commit cruzase el límite del intervalo sin que el lector supiera que se repararon los datos silenciosamente.

Prompt de reorientación:

```text
No adivines ni elimines marcas de tiempo incorrectas: enumera el campo erróneo
y detén la generación.
Vuelve a la fuente y comprueba codificación, fecha original y zona horaria;
después proporciona una nueva instantánea.
Conserva el ejemplo de fallo y los materiales originales en el directorio de práctica;
no presentes el ejemplo modificado como entrada original.
```

Puedes retomar el ejercicio con el `starter/snapshot.json` válido. Para reproducir la generación de materiales, ejecuta `python3 scripts/make-fixtures.py --output my-output/regenerated` en un directorio temporal. Genera tres archivos sin llamar a Git; no uses la regeneración de ejemplos fallidos para ocultar errores reales de recopilación.

## Cómo verificar

Entrega `prompts/03-accept.md` a Codex y ejecuta realmente la comprobación independiente:

```sh
python3 validation/check.py
python3 validation/check.py --program my-output/generate-daily.py --report my-output/daily.md
```

El primer comando comprueba la implementación y los resultados de referencia; el segundo, los tuyos. Al pasar, muestra `result: PASS (19 CLI cases; fixture regeneration; input hashes unchanged)` y termina con `0`. Si falla, lee el diagnóstico y corrige solo tu implementación, sin adaptar las entradas o respuestas de referencia a la comprobación.

El validador no importa funciones de cálculo del generador:comprueba de forma independiente las inclusiones mediante la lista de ID de los fixtures fijos y compara Markdown completo, códigos de salida, error estándar y hashes de entrada. Los 19 casos CLI cubren entradas normales y vacías, archivos ausentes, caracteres corruptos, JSON o codificación incorrectos, ID duplicadas, estados CI incorrectos, tipos de borrador erróneos, intervalos no válidos, límite inferior UTC equivalente y escape de texto, entre otros.

Comprueba además manualmente tres hechos:se incluye el límite inferior `a100001`, se excluye el superior `a100004` y el PR 22 es un borrador abierto, no un PR integrado. Revisa después cada frase para detectar valoraciones de carga de trabajo, causas de fallo o responsables inventados. Pasar las pruebas fijas no significa que el generador sirva para cualquier formato de exportación empresarial.

## Recuperación ante fallos

| Síntoma | Comprobar primero | Recuperación |
|---|---|---|
| Salida `1` | ¿Estás en la raíz del ejercicio y se puede leer la entrada? | Localiza el original y corrige la ruta; no dejes que el modelo reconstruya datos «parecidos» |
| Salida `2` | JSON, codificación, tipos de campos y formato temporal | Conserva el archivo erróneo, localiza el problema en una copia y vuelve a exportar desde la fuente |
| Array vacío con salida `0` | ¿Realmente no hay registros y la recopilación está completa? | Conserva los ceros y la integridad pendiente de confirmar; no concluyas que todo está correcto |
| Un registro de más | ¿Se incluyó el límite superior? | Corrige el filtrado según el diccionario y repite los casos límite |
| PR marcado como nuevo de hoy | ¿Se ignoró el criterio de instantánea? | Cámbialo por «abierto en la instantánea», sin inventar un campo temporal |
| Informe ausente o incoherente en la validación | ¿Un comando fallido dejó un archivo vacío? | Comprueba primero el código de salida y vuelve a generar tu resultado |

Para revertir un informe, conserva el último ya verificado y no lo sustituyas por un archivo vacío o incompleto. El generador de referencia no publica, envía ni elimina nada; la recuperación del ejercicio afecta principalmente a tus resultados, no a un sistema de negocio.

<span id="实际运行记录"></span>

## Registro de ejecución real

El 2026-11-30 se ejecutó realmente en Darwin / arm64 con Python 3.12.11:

| Comando (directorio del ejercicio) | Resultado |
|---|---|
| `python3 scripts/make-fixtures.py` | `fixtures: 3 written`, salida `0` |
| `python3 scripts/generate-daily.py starter/snapshot.json` | Igual a `solution/daily.md`, 2 / 2 / 2, salida `0` |
| `python3 scripts/generate-daily.py starter/failures/empty.json` | Igual a `solution/empty.md`, recuentos cero, salida `0` |
| `python3 validation/check.py` | 19 casos aprobados, hashes de entrada sin cambios, salida `0` |

Los comandos completos, la salida y el error estándar están en `validation/record.md` y `validation/run-output.json` de los materiales. Son autocomprobaciones locales del script realizadas por el autor, no una evaluación de la precisión de las respuestas de Codex; tampoco se probaron plataformas reales, envío de mensajes, programadores de tareas ni tiempos de lectores.

## Condiciones de finalización y siguientes pasos

- El hash de la instantánea original no cambia y la salida incluye intervalo, fuente y los tres criterios de datos.
- Los ejemplos normal, vacío y corrupto terminan según lo acordado, sin inventar datos.
- El informe completo coincide con la comprobación independiente y se revisan manualmente tres hechos de frontera.
- Se registran por separado lo ejecutado y lo pendiente, sin equiparar generación correcta con todas las comprobaciones del proyecto aprobadas.

Una vez estable el proceso, consulta el [ejemplo de Skill de automatización](/es/skills/examples/automation-skill/) para consolidar contrato de entrada, punto de ejecución del script, comando de verificación y recuperación. Aquí un Skill es un conjunto reutilizable de instrucciones, no algo que convierta datos ausentes en correctos por sí solo.

Cuando vayas a programar la ejecución, continúa con [tareas programadas](/es/skills/automations/scheduled-tasks/) y confirma de nuevo entorno real, fuente de datos, zona horaria, gestión de fallos y revisión humana. Este caso no configura ninguna tarea programada:demuestra primero que la ejecución manual es fiable y decide después cómo recopilar, guardar y publicar, para no automatizar el mismo error cada día.

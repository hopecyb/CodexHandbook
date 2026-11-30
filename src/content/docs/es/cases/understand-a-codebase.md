---
caseCategory: development
directoryOrder: 60
contentType: case
title: "Entender una base de código:trazar una ruta principal de solicitud verificable"
description: "Explora en modo de solo lectura un proyecto Python sintético de 20 archivos y verifica el mapa de solicitud a respuesta mediante líneas de código, entradas, salidas y corrección de contraejemplos."
audiences: [developer, beginner]
task: codebase-tour
casePreparation: repository
level: beginner
estimatedMinutes: 60
outputs: [markdown]
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: "Se comprobaron localmente el proyecto sintético de 20 archivos, el mapa de referencia, 3 citas obligatorias y 8 pruebas de solicitudes; no se verificaron repositorios reales, despliegues en red ni tasas de comprensión del modelo."
  environment: "Darwin / arm64, Python 3.12.11; simulación de solicitudes sin conexión con la biblioteca estándar, sin dependencias de terceros."
  evidence:
    - label: "Ver el registro de ejecución de esta página"
      href: "#实际运行记录"
prev:
  link: /es/cases/
  label: "Elegir una tarea práctica"
next:
  link: /es/cases/workflows/explore-plan-execute-verify/
  label: "Explorar, planificar, ejecutar y verificar"
assets:
  - path: /downloads/codebase-tour/codebase-tour-1.0.0.zip
    purpose: Proyecto sintético de 20 archivos, mapa de rutas de referencia, script de comprobación de referencias y contraejemplos
    license: CC0-1.0
    version: 1.0.0
locale: es
source_locale: zh-CN
source_revision: '30b5b78'
translation_status: draft
translated_at: 2026-11-30
---

Al incorporarte a un proyecto, el árbol de directorios muestra «qué archivos existen», pero no demuestra «por cuáles pasa una solicitud». Esta página usa un pequeño proyecto sintético de 20 archivos para practicar la exploración de solo lectura. Entregarás un mapa de la ruta principal entre solicitud y respuesta que otros puedan comprobar en el código, en lugar de confiar en una explicación de arquitectura que suena razonable.

Está dirigido a desarrolladores que pueden leer algo de Python, pero aún no conocen el proyecto. Los 45–75 minutos son una estimación editorial, no cronometrada con lectores. Los comandos de referencia requieren Python 3.10+; no se instalan dependencias, no se accede a la red ni hace falta entender antes todos los archivos.

![Una lupa sigue la trayectoria de una bola por módulos conectados, mientras los módulos desconectados permanecen oscuros a un lado](/illustrations/es/a1-codebase-path.webp)

## Ejemplo mínimo

Abre `examples/complete-workflows/developer/codebase-tour/starter/mini-service/` y ejecuta allí:

```sh
printf '%s\n' '{"method":"GET","path":"/tasks","query":{"owner":"team-a"}}' | PYTHONDONTWRITEBYTECODE=1 python3 -m app
```

El comando simula una consulta de tareas. Recibe la entrada por la entrada estándar y devuelve una línea JSON cuyo cuerpo debe contener `T01` «检查灯塔» y `T04` «整理索引»; el estado de negocio `status` es `200` y el proceso termina con código `0`. No abre un navegador, escucha en un puerto ni inicia un servicio HTTP real.

`PYTHONDONTWRITEBYTECODE=1` evita que Python escriba cachés de bytecode en el proyecto de entrada. «Solo lectura» no se limita a no cambiar funciones:también excluye añadir configuración, instalar dependencias o generar archivos temporales en el proyecto original. Escribe tu mapa en `my-output/` del paquete del ejercicio, no en `starter/`.

La pregunta mínima es:¿por qué `team-a` recibe T01 y T04, pero no T02 ni T03? «Porque lo procesa la capa de servicio» no basta para orientar un cambio. Una respuesta válida debe señalar la expresión de filtrado, la fuente de datos, quién llama al código y dónde se devuelve la salida.

## Materiales y acuerdo de entrega

[Ver el README de materiales](https://github.com/hopecyb/CodexHandbook/blob/main/examples/complete-workflows/developer/codebase-tour/README.md). También puedes [descargar el paquete completo del ejercicio v1.0.0 (ZIP)](/downloads/codebase-tour/codebase-tour-1.0.0.zip). Todas las solicitudes, los títulos de tareas y los módulos son sintéticos y didácticos; consulta la licencia en `LICENSE.md` de los materiales.

```text
codebase-tour/
├── README.md、LICENSE.md、brief.md
├── starter/mini-service/       # Exactamente 20 archivos de proyecto
│   ├── app/                   # Entrada, rutas, manejadores, lógica y acceso a datos
│   ├── data/tasks.json
│   ├── tests/test_flow.py
│   └── README.md
├── prompts/01-explore.md、02-map.md、03-verify.md、04-correct.md
├── solution/map.md、wrong-map.md
└── validation/check.py、anchors.json、input-manifest.json、record.md
```

El límite del repositorio desconocido es `starter/mini-service/`; no confundas `solution/` del material didáctico con la implementación del proyecto. Termina primero tu mapa y después lee la respuesta de referencia. Antes de ejecutar comandos, comprueba el directorio actual:los del proyecto no son los mismos que los de validación desde la raíz del paquete.

Entrega `my-output/map.md` con la entrada, una ruta principal de unos siete pasos, archivos y líneas, filtrado de datos, ramas de error, rutas secundarias y preguntas pendientes. Las líneas son relativas a `starter/mini-service/`, por ejemplo, `app/router.py:10`. No son decorativas:cada salto importante debe señalar una llamada o importación real.

## Ejercicio completo

### 1. Encuentra la entrada a partir del modo de ejecución, no del nombre del directorio

Entrega `prompts/01-explore.md` a Codex o usa este prompt breve:

```text
Lee solo starter/mini-service, sin consultar solution, y enumera primero los 20 archivos.
Partiendo de python3 -m app del README, encuentra la entrada real y sigue la solicitud dada
hasta la respuesta JSON.
Indica primero el orden de lectura y después una ruta principal de no más de 8 pasos;
acompaña cada enlace de llamada con archivo:línea y un fragmento breve.
Si no ves una llamada, márcala como pendiente; no inventes conexiones por los nombres
handler, memory o audit.
No modifiques fuentes, instales dependencias ni inicies servicios de red;
escribe el mapa solo en my-output.
```

Aquí se ejecuta `python3 -m app`. La entrada del módulo, `app/__main__.py:1`, importa `cli.main`, y la línea 3 ejecuta `raise SystemExit(main())`. Este hecho determina mejor el punto de partida que la existencia de un archivo llamado handler.

Lee después `app/cli.py`:recibe JSON por la entrada estándar, llama a `parse_request`, después a `dispatch` y finalmente serializa la respuesta. Ver una definición de función no confirma la ruta principal:hay que volver a la llamada y comprobar parámetros y valores devueltos; de lo contrario, el mapa puede incorporar código antiguo del mismo directorio.

El directorio ayuda a localizar código, pero no hace falta resumir todos los archivos en la primera pasada. Limita la pregunta a la entrada dada, sigue primero la ruta que realmente se ejecuta y añade después las ramas de excepción. Así reduces el riesgo de presentar «componentes que podrían usarse en el futuro» como «componentes que ya se ejecutan».

### 2. Entrega un mapa cuyos enlaces se puedan comprobar uno a uno

Continúa con `prompts/02-map.md`:

```text
Escribe en my-output/map.md la ruta principal de la solicitud dada sin modificar el proyecto.
Cubre entrada, análisis, despacho, validación de owner, filtrado de negocio, lectura de datos,
encapsulado de la respuesta y serialización.
Para cada enlace de llamada, incluye archivo:línea, fragmento breve, entrada y salida;
la ruta principal no debe superar los 8 pasos.
Explica por qué se conservan T01/T04 y se excluyen T02/T03, y al menos dos ramas de error.
Separa hechos leídos, inferencias y puntos pendientes; comprueba si realmente se llama
a legacy_handler y audit.
```

La ruta de referencia tiene siete pasos. La tabla no reparte responsabilidades entre directorios:se estructura según las ubicaciones que atraviesa esta solicitud.

| Paso | Ubicación de la evidencia | Cómo cambia la entrada o el estado |
|---|---|---|
| Entrada | `app/__main__.py:3` | Llama a `main()` y finalmente devuelve el código de salida del proceso |
| Análisis | `app/cli.py:11`, `app/http.py:12` | El texto JSON se convierte en un objeto `Request` |
| Despacho | `app/cli.py:15`, `app/router.py:10` | Tras validar ruta y método, entra en `list_tasks` |
| Validación de campos | `app/handlers/tasks.py:8`, `app/validation.py:5` | owner de query se limita a dos valores conocidos |
| Lectura de datos | `app/services/task_service.py:5`, `app/repositories/memory.py:7` | Lee la lista de tareas del JSON local señalado por la configuración |
| Filtrado y proyección | `app/services/task_service.py:6`, `:7` | Excluye otros owner y elementos archivados, ordena por ID y conserva solo id/title |
| Salida | `app/responses.py:2`, `app/cli.py:16` | Encapsula estado y cuerpo en un diccionario y lo serializa a la salida estándar |

Distingue especialmente dos niveles de retorno:`responses.response` devuelve un diccionario Python; es `cli.main` quien lo convierte en una cadena JSON. Escribir «ya se ha enviado una respuesta de red» donde solo se devuelve un diccionario exagera lo que implementa el ejemplo.

El mapa completo `solution/map.md` añade fragmentos de llamadas y fuentes en cada paso. No pretende que lo copies palabra por palabra, sino mostrar la densidad de evidencia necesaria:otra persona debe poder seguir los parámetros con el mapa, sin imaginar las conexiones entre nombres de módulos.

### 3. Explica las reglas de negocio con registros concretos

`data/tasks.json` contiene cuatro tareas sintéticas:T01 y T04 pertenecen a `team-a` y no están archivadas; T02 también pertenece a `team-a`, pero está archivada; T03 pertenece a `team-b` y no está archivada.

La expresión clave de la ruta principal está en `app/services/task_service.py:6`:

```python
visible = [task for task in tasks if task["owner"] == owner and not task["archived"]]
```

En esta solicitud, `owner` es `team-a`, por lo que T02 se excluye por estar archivada y T03 por tener otro owner. La línea siguiente ordena por ID y proyecta los dos campos id/title; «proyectar» significa aquí conservar solo los campos que se entregan a quien llama, no devolver todos los campos originales.

Aunque el módulo de acceso a datos se llama `memory.py`, lee el JSON con `DATA_FILE.read_text` en cada ejecución. `app/config.py:3` determina su ubicación. Que un nombre no mencione una base de datos no demuestra su ausencia, ni que incluya memory demuestra una caché:hay que leer la implementación.

### 4. Añade las ramas de error que cambian la ruta

Un mapa que solo muestra el éxito sirve para empezar, pero no basta para orientar el diagnóstico. En este proyecto hay que distinguir al menos estos casos:

| Entrada | Punto de decisión en el código | Estado de negocio / código de salida del proceso |
|---|---|---|
| JSON no válido o query no es un objeto | Rama de excepción de `app/cli.py:12` | `400` / `2` |
| Falta owner o su valor no es válido | Rama de excepción de `app/handlers/tasks.py:9` | `400` / `0` |
| La ruta no es `/tasks` | `app/router.py:6–7` | `404` / `0` |
| Se usa un método distinto de GET para `/tasks` | `app/router.py:8–9` | `405` / `0` |

El estado de negocio expresa el resultado de la solicitud; el código de salida indica si el simulador procesó normalmente la estructura de entrada del comando. No afirmes que todos los `400` implican una salida `2`. Esto también muestra que «se ejecutó sin errores» no demuestra el éxito de la operación de negocio.

Los fallos de lectura de datos todavía no se capturan de forma controlada. Si el archivo se corrompe, la implementación actual puede lanzar una excepción y terminar. El mapa de referencia lo registra como un problema de robustez pendiente, sin inventar un manejador de respuesta `500` que no existe. Durante la comprensión basta con registrar la carencia, sin aprovechar la tarea para refactorizar.

## Contraejemplo y reformulación

`solution/wrong-map.md` es un contraejemplo diseñado por el autor, no una conversación real con un modelo:

> El comando entra primero en legacy_handler y después escribe registros mediante audit; memory lee las tareas de una base de datos y router devuelve las tareas de todos los owner.

El problema no es la falta de detalle, sino que las conexiones centrales carecen de respaldo en las fuentes. `legacy_handler.py` define un manejador antiguo, pero `router.py` importa `handlers.tasks.list_tasks`. `audit.py` tiene una función de formato, pero no se integra en la ruta principal actual. Tampoco aparece una conexión a una base de datos en el código.

| Afirmación incorrecta | Evidencia que consultar | Corrección |
|---|---|---|
| legacy_handler es la entrada | Importaciones y llamadas de `__main__.py` y `cli.py` | La entrada llama a `cli.main` |
| Cada solicitud genera un registro de auditoría | Definición de audit y referencias dentro del proyecto | El archivo existe, pero la ruta principal actual no lo llama |
| memory lee una base de datos | `repositories/memory.py:7` y `config.py:3` | En realidad lee un JSON local |
| Se devuelven tareas de todos los owner | `services/task_service.py:6` | Se filtra simultáneamente por owner y archived |

El prompt de reorientación está en `prompts/04-correct.md`. Lo esencial es volver a la evidencia de llamadas, no pedir otra explicación imaginativa:

```text
Este mapa confunde los nombres de archivos con las relaciones de ejecución.
Vuelve a seguir las llamadas reales desde app/__main__.py.
Busca evidencia de cada una de las cuatro afirmaciones sobre legacy_handler, audit,
la base de datos y «todos los owner».
Genera «afirmación anterior / archivo:línea y fragmento breve / corrección»;
retira las afirmaciones sin evidencia o márcalas como pendientes.
Reescribe solo my-output/map.md; no añadas código para convertir el mapa antiguo
en correcto y conserva el ejemplo erróneo.
```

Eliminar «archivos inútiles» sería otra tarea de cambio. Aquí solo hay que señalar que esta ruta no pasa por ellos; no puedes inferir de una solicitud que no los llama que carezcan de utilidad para cualquier uso futuro.

## Cómo verificar

Haz primero tres comprobaciones concretas de líneas, en vez de preguntar vagamente a Codex «¿es correcto el mapa?»:

1. Abre `app/__main__.py:3`, comprueba `raise SystemExit(main())` y confirma arriba que main se importa de `cli`. Esto verifica la entrada y el origen de la salida del proceso.
2. Abre `app/router.py:10`, comprueba `return list_tasks(request)` y que el destino importado sea realmente `handlers.tasks`. Esto verifica un enlace de llamada real del mapa.
3. Abre `app/services/task_service.py:6`, comprueba la condición conjunta completa y revisa la fuente de datos de la línea 5 y la proyección devuelta en la línea 7. Esto verifica el filtrado, no solo el nombre de la función.

Usa `prompts/03-verify.md` y ejecuta en `starter/mini-service/`:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
```

Las 8 pruebas cubren el éxito de team-a, team-b, owner ausente o desconocido, campos de consulta adicionales, errores de ruta y método, JSON incorrecto y estructura de solicitud incorrecta. Ruta y método envían una solicitud cada uno dentro de la misma prueba; el número de pruebas no coincide con el de solicitudes.

Vuelve a la raíz del paquete y ejecuta:

```sh
python3 validation/check.py
python3 validation/check.py --map my-output/map.md
```

El primer comando comprueba el mapa de referencia; el segundo comprueba que tu mapa incluye los tres anclajes y fragmentos de código obligatorios, que todas las referencias detectadas apuntan a líneas dentro de los archivos, y vuelve a ejecutar la solicitud fija y las pruebas y a comprobar los hashes de los 20 archivos.

El comprobador no evalúa la comprensión del lenguaje natural. No demuestra que una flecha entre dos citas correctas sea válida ni detecta toda afirmación incorrecta sin cita. Aunque pase, una persona debe leer cada llamada y trasladar a pendientes las conclusiones sobre «caché, autenticación y despliegue» sin evidencia.

## Recuperación ante fallos

| Síntoma | Comprobar primero | Siguiente paso |
|---|---|---|
| `No module named app` | ¿Estás en `starter/mini-service/`? | Corrige el directorio actual, sin instalar primero paquetes de terceros |
| `400` con salida `0` | ¿Es un error de campo de negocio o de estructura JSON? | Consulta la rama del manejador sin cambiar el código de salida por cuenta propia |
| Las líneas no coinciden | ¿Has leído otra versión o un archivo homónimo de otro directorio? | Vuelve a las fuentes del paquete, localiza el código y actualiza tu mapa |
| Cambian los hashes de entrada | ¿Se modificaron fuentes, añadieron archivos o generaron cachés? | Compara el diff y, en la copia del ejercicio, retira los archivos que hayas generado antes de releer los originales |
| Falla la validación del mapa incorrecto | ¿Faltan los anclajes de entrada, ruta o filtrado? | Vuelve a seguir las llamadas con el prompt de reorientación, sin pegar mecánicamente tres fragmentos en la respuesta |
| Excepción tras corromperse el archivo de datos | ¿La implementación realmente captura esa excepción? | Regístrala como rama no gestionada, sin inventar un mecanismo de recuperación en el mapa |

Si el mapa es incorrecto, conserva la versión anterior y el registro de corrección y redibújalo en un nuevo entregable; mantén intacto el proyecto fuente. Si ya lo modificaste por error, comprueba primero el diff y restaura los archivos del ejercicio desde una copia limpia de los materiales, sin restablecer todo el repositorio y afectar a otros trabajos.

<span id="实际运行记录"></span>

## Registro de ejecución real

El 2026-11-30, en Darwin / arm64 con Python 3.12.11, se ejecutaron realmente la solicitud válida, las 8 pruebas unittest y la comprobación independiente. Salida de la comprobación de referencia:

```text
result: PASS (20 files; 3 anchors; 32 citations in range; 8 tests; source hashes unchanged)
```

El proceso terminó con código `0`. La solicitud válida devolvió T01 y T04; los hashes de los 20 archivos de entrada no cambiaron tras la ejecución. El registro y la salida capturada por máquina están en `validation/record.md` y `validation/run-output.json` de los materiales.

Se cotejaron las tres líneas clave del mapa y sus llamadas adyacentes con las fuentes. El contraejemplo sirve para practicar la corrección y no representa un fallo real de un modelo. No se probaron servidores de red, bases de datos, concurrencia, autenticación real ni tasas de finalización de lectores; una ejecución aprobada del script no sustituye esas comprobaciones.

## Condiciones de finalización y siguientes pasos

- El mapa parte de la entrada real de ejecución y cada llamada importante tiene una ubicación comprobable.
- Explica los dos registros conservados y los dos excluidos, y distingue estado de negocio y código de salida.
- Marca las rutas secundarias como no recorridas y no usa nombres de archivo como prueba de ejecución.
- Se comprobaron las tres citas, una solicitud correcta y las ramas de error; los hashes de entrada no cambian.
- Se distinguen los hechos leídos, las ejecuciones reales, las inferencias y los puntos pendientes, sin inventar capacidades del sistema.

Conserva tu `map.md`; antes del próximo cambio, actualiza las rutas relacionadas y limita el trabajo a un cambio verificable. Continúa con la [plantilla de comprensión](/es/prompts/templates/understand/) o [explorar, planificar, ejecutar y verificar](/es/cases/workflows/explore-plan-execute-verify/) para usar el mapa como evidencia del plan, en lugar de omitir la exploración y empezar a modificar código.

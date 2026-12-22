---
caseCategory: development
casePreparation: repository
level: beginner
directoryOrder: 50
contentType: case
outputs: [code, tests, markdown]
legacyVerification:
  status: "verified"
  products: "CLI / IDE"
  basis: "El ejemplo inicial se verificó con un fallo esperado de tres pruebas; la solución de referencia supera las tres. La cadena de evidencias se organiza en rojo, causa raíz, reparación mínima, verde, regresión y revisión humana."
  checkedAt: "2026-08-25"
title: "Caso: corrección de bugs con verificación"
description: Usa un bug ejecutable en el cálculo de descuentos para reproducir el rojo, localizar la causa raíz, aplicar la reparación mínima, verificar el verde, ejecutar la regresión y revisar el diff.
locale: es
source_locale: zh-CN
source_revision: '7b2fd73'
translation_status: draft
translated_at: '2026-12-22'
---

Trabaja en tu propia copia del carrito del repositorio. Primero reproduce el fallo de la prueba y luego demuestra, con las mismas pruebas, que tu cambio corrige el error.

## Metadatos

| Campo | Valor |
|---|---|
| Público | Desarrolladores |
| Cliente | CLI o IDE con un repositorio local |
| Tiempo estimado | 25-45 minutos |
| Requisito previo | Saber ejecutar un comando de Node.js y leer JavaScript sencillo |
| Dependencias | Node.js 22.16+ y Git (en Windows sirve Git for Windows); sin paquetes npm |
| Registro del caso original | [Resultados anteriores del código inicial y la solución de referencia](/downloads/developer-path/run-record.json); verifica tu copia por separado. |

## 1. Objetivo y contexto

**Contexto de negocio:** `calculateTotal` recibe un porcentaje de descuento. Con un descuento de cero el resultado es correcto, pero `10`, que debe significar un 10 %, se multiplica como si fuera una proporción y produce un total negativo.

**Objetivo:** localizar el error de cálculo, aplicar la reparación mínima y demostrar que las mismas pruebas pasan de rojo a verde.

**Criterios de éxito:**

- La suite inicial tiene de forma fiable un fallo: se esperaba 36 y se obtuvo -360.
- Las tres pruebas pasan después de la reparación.
- Solo cambia la conversión del porcentaje; no se reescribe la API del carrito.
- Puedes explicar por qué el verde posterior debe conservarse junto con el rojo anterior a la corrección.

**Fuera del alcance:** bibliotecas de precisión monetaria, impuestos, conversión de divisas, actualizaciones y UI.

![Flujo de corrección de bugs con verificación](/illustrations/es/flow-bug-fix.webp)

Las dos rutas de retorno son importantes: si falla una prueba relacionada, se vuelve a la reparación mínima; si falla la regresión o la revisión del diff, se vuelve al análisis de la causa raíz. Nunca elimines aserciones ni amplíes los cambios solo para llegar al verde.

<a id="powershell-cart"></a>

## 2. Preparar los materiales

Obtén el código en el [directorio del ejercicio](https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/verified-bug-fix). Si empiezas en la raíz del repositorio, entra primero en ese directorio:

```sh
cd examples/complete-workflows/developer/verified-bug-fix
```

Abre este directorio en Codex: deberías ver `brief.md` y `starter/`. Ejecuta aquí todos los comandos siguientes. En el primer intento, crea una copia de trabajo limpia. Si ya creaste `work/` en la [ruta para desarrolladores](/es/guide/learning-paths/developer/), úsala sin repetir la copia.

**Bash (macOS / Linux):**

```bash
# Primer intento; si las carpetas ya existen, detente y revisa el registro anterior.
if [ ! -e work ] && [ ! -e evidence ]; then
  cp -R starter work && mkdir evidence &&
    git hash-object --no-filters starter/cart.js starter/cart.test.js > evidence/starter-before.txt
else
  echo 'work or evidence already exists; keep the previous run'
fi
```

**Windows PowerShell (hazlo en una misma terminal):**

```powershell
if ((Test-Path work) -or (Test-Path evidence)) { throw "Keep the previous run; choose a fresh exercise folder." }
Copy-Item -LiteralPath starter -Destination work -Recurse -ErrorAction Stop
New-Item -ItemType Directory -Path evidence -ErrorAction Stop | Out-Null
$original = Get-FileHash starter/cart.js, starter/cart.test.js -Algorithm SHA256
$original.Hash | Set-Content evidence/starter-before.txt
```

| Directorio | Función |
|---|---|
| `starter/` | Original con el error. Déjalo intacto para comparar. |
| `work/` | Tu copia: reproduce el fallo, corrígelo y ejecuta las pruebas aquí. |
| `solution/` | Solución de referencia del autor. Consúltala al final; sus pruebas no verifican tu copia. |

Lee primero `brief.md`. Si ya modificaste `work/` y quieres empezar de nuevo, toma una copia limpia del directorio completo del ejercicio para no perder tu trabajo.

<figure class="workshop-illustration">
  <img src="/illustrations/en/powershell-cart.webp" srcset="/illustrations/en/powershell-cart-560.webp 560w, /illustrations/en/powershell-cart.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="La marca de un carrito aparece en un mismo juego de tarjetas de prueba; los originales están sellados y dos ranuras de prueba muestran una cruz y una marca de verificación." loading="lazy" decoding="async">
  <figcaption>El rojo y el verde deben probar la misma copia de trabajo; no entregues la solución de referencia en lugar de tu arreglo.</figcaption>
</figure>

## 3. Reproducir el rojo

Desde la raíz del ejercicio, prueba la copia sin modificar y guarda el resumen del fallo que muestra el terminal:

**Bash:**

```bash
node --test work/cart.test.js > evidence/red.txt 2>&1
echo "red exit=$?"
cat evidence/red.txt
```

**Windows PowerShell:**

```powershell
node --test work/cart.test.js *> evidence/red.txt
"red exit=$LASTEXITCODE"
Get-Content evidence/red.txt
```

Resultado esperado: salida con estado distinto de cero y un fallo de tres pruebas. La evidencia principal se parece a:

```text
Expected values to be strictly equal:

-360 !== 36
```

Si la prueba pasa, detente. Comprueba que no hayas probado `solution/` y compara la implementación y las pruebas de `work/` con las de `starter/`. Reproduce el fallo antes de hacer cambios.

## 4. Exploración de solo lectura

### Explorar

```text
No edites todavía. Lee:
- brief.md
- work/cart.js
- work/cart.test.js

Explica en un máximo de seis puntos:
1. qué entrada activa el fallo;
2. cuáles son los valores esperado y real;
3. la diferencia entre porcentaje y proporción en la fórmula;
4. la ubicación exacta de la reparación mínima;
5. qué comportamiento público debe conservarse;
6. qué verificaciones deben ejecutarse después de corregir.
```

Una explicación correcta indica que el llamador pasa `10` para representar el 10 %, mientras que la implementación calcula `subtotal * 10` sin dividir entre `100`.

## 5. Planificar y aplicar la reparación mínima

```text
Modifica únicamente la conversión del porcentaje en work/cart.js.
Deja starter/ y solution/ sin cambios.
No cambies el nombre de la función, los parámetros, las aserciones, la estructura de archivos ni las dependencias.

Después:
1. ejecuta node --test work/cart.test.js;
2. muestra el resumen real de las pruebas;
3. resume las líneas modificadas y explica el motivo;
4. no hagas commit ni push.
```

El núcleo de la reparación es:

```js
const discount = subtotal * (discountPercent / 100);
```

Cambiar el valor esperado `36` por `-360` solo reescribe la expectativa; no corrige la regla de negocio.

## 6. Verificar el verde

En la misma raíz del ejercicio, vuelve a ejecutar el comando que falló y compara los archivos con los originales:

**Bash:**

```bash
node --test work/cart.test.js > evidence/green.txt 2>&1
echo "green exit=$?"
cat evidence/green.txt
diff -u starter/cart.js work/cart.js
echo "implementation diff exit=$?"
diff -u starter/cart.test.js work/cart.test.js
echo "test diff exit=$?"
node --test starter/cart.test.js > evidence/original.txt 2>&1
echo "original exit=$?"
git hash-object --no-filters starter/cart.js starter/cart.test.js > evidence/starter-after.txt
cmp evidence/starter-before.txt evidence/starter-after.txt && echo 'original unchanged'
```

**Windows PowerShell:**

```powershell
node --test work/cart.test.js *> evidence/green.txt
"green exit=$LASTEXITCODE"
Get-Content evidence/green.txt
git --no-pager diff --no-index -- starter/cart.js work/cart.js
"implementation diff exit=$LASTEXITCODE"
git --no-pager diff --no-index -- starter/cart.test.js work/cart.test.js
"test diff exit=$LASTEXITCODE"
node --test starter/cart.test.js *> evidence/original.txt
"original exit=$LASTEXITCODE"
$after = Get-FileHash starter/cart.js, starter/cart.test.js -Algorithm SHA256
if (Compare-Object (Get-Content evidence/starter-before.txt) $after.Hash -SyncWindow 0) { throw "Original changed" }
"original unchanged"
```

Las dos rutas leen el mismo código. El verde debe dar **3 superadas, salida 0**; el diff de implementación solo debe cambiar la conversión del porcentaje (salida 1 indica diferencias) y el de pruebas no debe mostrar nada, salida 0. Abre `evidence/original.txt`: el original debe seguir dando **2 superadas y 1 fallida, salida 1**, y las huellas de los dos originales deben coincidir con las del inicio. Mirar solo que existan archivos o los códigos de salida, sin leer aserciones ni diferencias, no cuenta como superado.

**Alcance de la verificación:** el autor ejecutó esta cadena en macOS/Bash; no en Windows. En Windows puedes ejecutar `.\verify-windows.ps1` desde la raíz del ejercicio (requiere PowerShell, Node y Git). Aplica el cambio de referencia en un directorio temporal nuevo y comprueba uno a uno rojo, verde, diffs y huellas originales; que el script termine bien no significa que tu arreglo haya pasado, así que conserva los registros manuales anteriores.

Conserva al menos:

| Evidencia | Pregunta |
|---|---|
| Comando que falla antes de la corrección | ¿Se puede reproducir el problema original? |
| Aserción que falla | ¿La prueba cubre realmente el bug? |
| Diff del código | ¿La edición solo afecta a la causa? |
| Prueba relacionada posterior a la corrección | ¿El mismo comportamiento es ahora correcto? |
| Pruebas más amplias | ¿Se ha producido una regresión en comportamientos adyacentes? |

Este ejercicio solo tiene una suite. En un repositorio real también debes ejecutar el lint, la comprobación de tipos y todas las pruebas indicadas en `AGENTS.md`.

## 7. Revisión

```text
Revisa esta reparación sin editar. Enumera primero los hallazgos y después da una conclusión:
- ¿Convierte el porcentaje en vez de debilitar las pruebas?
- ¿Cambió la firma o lógica no relacionada?
- ¿Están cubiertos el carrito vacío, la ausencia de descuento y el 10 %?
- ¿Qué riesgos de precisión monetaria quedan fuera del alcance?
```

Confirma también que no aparecieron dependencias, registros de depuración, formato de todo el archivo ni operaciones Git.

## 8. Fallos y recuperación

| Problema | Respuesta |
|---|---|
| El código inicial no falla | Comprueba que ejecutaste `work/cart.test.js`. Conserva tus cambios y empieza en otra copia del ejercicio tomada de un original intacto. |
| Se obtiene verde tras cambiar la prueba | Compara la prueba con la original, restaura sus aserciones en la copia y corrige únicamente `work/cart.js`. |
| La prueba relacionada sigue fallando | Compara los valores y la posición de `/ 100` |
| La suite completa añade fallos | Vuelve a la causa raíz, al comportamiento público y al alcance |
| La prueba falla de forma intermitente | Estabiliza el entorno; una única ejecución en verde no es evidencia |

## 9. Trasladar el ejercicio a un repositorio real

```text
Objetivo: corregir [comportamiento incorrecto observable].
Reproducción: [comando exacto]; fallo estable: [aserción].
Alcance: solo [implementación] y las pruebas necesarias; sin refactorización ni actualización de dependencias.
Aceptación: pasan la prueba original y las de límites; pasa [comando completo]; diff sin cambios ajenos a la tarea.
Permisos: sin push, publicación ni datos de producción; si necesitas permisos adicionales, detente y explica por qué.
Localiza la causa raíz y los riesgos en modo de solo lectura; espera la aprobación del plan antes de editar.
```

## 10. Conservar el proceso

- Añade una regla a `AGENTS.md` si esta clase de bug se repite.
- Extrae un Skill `regression-guard` que exija evidencias de rojo, verde y regresión.
- Incluye en CI las pruebas de límites frecuentes en vez de conservarlas solo en los chats.

## 11. Capítulos relacionados

- [Diagnosticar antes de corregir](/es/cases/workflows/diagnose-before-fixing/)
- [Ruta de aprendizaje para desarrolladores](/es/guide/learning-paths/developer/)
- [Ejecutar pruebas](/es/guide/quality/run-tests/)
- [Revisar diffs](/es/guide/quality/review-diffs/)
- [Definir cuándo está terminado](/es/prompts/define-done/)

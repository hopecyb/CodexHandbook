---
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  environment: "macOS arm64 / Python 3.12.11; muestra local incluida."
  summary: "Con una muestra fija se cotejaron por número 20 comentarios y 14 usuarios distintos; no se infiere nada sobre el conjunto ni la causa técnica."
  evidence:
    - label: "Muestra, criterios de aceptación y cómo repetirlo"
      href: /downloads/feedback-evidence/README.md
assets:
  - path: /downloads/feedback-evidence/feedback-evidence-1.0.0.zip
    purpose: "20 comentarios, tabla vacía, respuesta agrupada y script de comprobación"
    license: CC0-1.0
    version: 1.0.0
title: Investigación y aprendizaje
description: Entrada a casos de investigación, comparación y aprendizaje con fuentes — énfasis en búsqueda, citas y límites de las conclusiones.
locale: es
source_locale: zh-CN
source_revision: '40f2b17'
translation_status: draft
translated_at: '2026-12-22'
---

La mayor diferencia entre una tarea de investigación y un intercambio normal de preguntas y respuestas es:

> **No solo quieres una respuesta; quieres saber de dónde sale y si es fiable.**

## Entradas de este grupo

- [Matriz de funciones de productos competidores](/es/cases/use-cases/research-and-learning/competitive-feature-matrix/) — Descarga los fragmentos y la plantilla de dos productos ficticios, completa las seis celdas y contrasta cada conclusión con la frase original.

<span id="feedback-evidence"></span>

## Convertir 20 comentarios de usuarios en una tabla de problemas

«La subida se atasca al final» y «el pago está atascado esperando revisión manual» dicen «atascado»: ¿son el mismo problema? [Descargar el ejercicio de comentarios de usuarios (ZIP)](/downloads/feedback-evidence/feedback-evidence-1.0.0.zip). La entrada es `starter/feedback.csv`: cada fila tiene número de comentario, número de usuario y las palabras originales. La salida es una tabla de problemas que permite volver desde cada número a esas palabras. Los materiales están en chino simplificado.

<figure class="workshop-illustration">
  <img src="/illustrations/en/feedback-evidence.webp" srcset="/illustrations/en/feedback-evidence-560.webp 560w, /illustrations/en/feedback-evidence.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Varias fichas de comentarios con la misma marca están sujetas juntas, y una ficha con una marca única se guarda aparte." loading="lazy" decoding="async">
  <figcaption>Una misma persona puede escribir varios comentarios; una opinión que aparece una sola vez también debe conservarse y poder encontrarse.</figcaption>
</figure>

```text
Con el encabezado de starter/issues-template.csv, organiza starter/feedback.csv en my-issues.csv. Agrupa por paso concreto y síntoma; cada comentario pertenece a un solo problema principal. Cuenta por separado los comentarios y los usuarios distintos del grupo, enumera todos los números de comentario (separados por espacios) y cita una frase original por grupo con su número. Conserva también lo que solo planteó una persona y convierte las causas no probadas en preguntas por verificar. Usa los nombres de columna en chino simplificado de la tabla original y cita al pie de la letra, sin convertir los caracteres. Informa además del número de usuarios sin duplicados de toda la tabla.
```

**Cómo cuadrar las cuentas:** F01 y F08 son la misma persona informando dos veces de un problema de subida: 2 comentarios, 1 persona. F02 trata del pago y no va con la subida. F06 lo planteó solo una persona, pero afecta a si quienes usan lector de pantalla encuentran la entrada: no lo escondas en «Otros».

Compara con `solution/issues.csv`: 6 problemas reúnen 20 comentarios y hay 14 usuarios distintos en total. Sumar personas por grupo da 15 porque U03 aparece en dos grupos. Con `python3 scripts/check.py my-issues.csv` se comprueba que cada número se use exactamente una vez y que las citas coincidan carácter por carácter; la gravedad hay que juzgarla aparte.

## Enfoque del grupo

- Cómo exigir fuentes y citas
- Cómo pasar de «creo que» a «esta es la evidencia que encontré»
- Cómo evitar que las conclusiones vayan más allá de lo que los materiales pueden sostener

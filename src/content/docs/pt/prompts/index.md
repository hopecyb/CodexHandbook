---
prev: false
next:
  link: /pt/prompts/basics/
  label: Fundamentos dos prompts
title: Prompts
description: Aprenda a formular com clareza a tarefa, o contexto, as entradas, as restrições e os critérios de aceitação.
locale: pt
source_locale: zh-CN
source_revision: '7cf021d'
translation_status: reviewed
translated_at: 2026-09-20
reviewed_at: "2026-11-30"
---

A seção de prompts mostra como descrever uma tarefa para que o Codex entenda objetivo, contexto, limites e critérios de conclusão. Um bom prompt também permite expor incertezas durante a execução, pedir confirmação quando necessário e devolver um resultado verificável.

![Ilustração: quatro peças — objetivo, contexto, restrições e critério de pronto — formam um cartão de tarefa completo para o agente](/illustrations/pt/task-brief.webp)

## Ordem recomendada

1. [Fundamentos de Prompts](/pt/prompts/basics/)
2. [Quando executar diretamente e quando planejar primeiro](/pt/prompts/ask-for-a-plan/)
3. [Anatomia de uma tarefa](/pt/prompts/task-anatomy/)
4. [Objetivos e contexto](/pt/prompts/goals-and-context/)
5. [Restrições e limites](/pt/prompts/constraints-and-boundaries/)
6. [Definir o concluído](/pt/prompts/define-done/)
7. [Prompts com imagens](/pt/prompts/prompting-with-images/)
8. [Prompts para tarefas longas](/pt/prompts/long-running-tasks/)
9. [Depuração de Prompts](/pt/prompts/prompt-debugging/)
10. [Anti-patterns](/pt/prompts/anti-patterns/)
11. Use os [templates de Prompts](/pt/prompts/templates/) para tipos de tarefa comuns

## Comparação com entradas fixas

A [comparação de prompts em três tarefas](/pt/prompts/comparison-lab/) traz entradas A/B fixas e critérios comuns para um relatório semanal, um artigo e uma correção de bug. Cada par foi executado duas vezes por tarefa: 12 execuções ao todo. Consulte os [tempos registrados](/downloads/prompt-comparison-results/runs.json) e a [revisão por critério](/downloads/prompt-comparison-results/review.md). A amostra é pequena e a avaliação não foi cega; não dá para concluir qual prompt é geralmente mais rápido ou melhor.

## Recursos reutilizáveis

- [Biblioteca de modelos de prompts](/pt/prompts/templates/): comece pelo tipo de tarefa e substitua as variáveis.
- [Lista de estrutura da tarefa](/pt/prompts/task-anatomy/): confira objetivo, contexto, entradas, restrições e critérios de conclusão.
- [Método de depuração de prompts](/pt/prompts/prompt-debugging/): se o resultado for instável, identifique se o problema está no objetivo, contexto ou limites.

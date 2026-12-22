---
title: Pesquisa e aprendizagem
description: Entrada para casos de pesquisa, comparação e aprendizagem com fontes — foco em recuperação, citação e limites das conclusões.
locale: pt
source_locale: zh-CN
source_revision: '40f2b17'
translation_status: draft
translated_at: '2026-12-22'
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  environment: "macOS arm64 / Python 3.12.11; amostra local incluída."
  summary: "Numa amostra fixa, 20 comentários e 14 usuários distintos foram conferidos pelo número; sem inferir nada sobre o todo ou a causa técnica."
  evidence:
    - label: "Amostra, critérios de aceite e como repetir"
      href: /downloads/feedback-evidence/README.md
assets:
  - path: /downloads/feedback-evidence/feedback-evidence-1.0.0.zip
    purpose: "20 comentários, tabela vazia, resposta agrupada e script de conferência"
    license: CC0-1.0
    version: 1.0.0
---

A maior diferença entre tarefas de pesquisa e um «Q&A» comum:

> **Não quer só uma resposta — quer saber de onde veio e se é confiável.**

## Entradas deste grupo

- [Matriz de comparação de funcionalidades](/pt/cases/use-cases/research-and-learning/competitive-feature-matrix/) — Baixe os trechos e a tabela em branco dos dois produtos fictícios. Preencha as seis células e confira cada conclusão no texto original.

<span id="feedback-evidence"></span>

## Transformar 20 comentários de usuários numa tabela de problemas

“O envio trava no final” e “o pagamento está travado esperando conferência manual” usam “travar”: é o mesmo problema? [Baixar o exercício de comentários de usuários (ZIP)](/downloads/feedback-evidence/feedback-evidence-1.0.0.zip). A entrada é `starter/feedback.csv`: cada linha tem o número do comentário, o número do usuário e as palavras originais. A saída é uma tabela de problemas que permite voltar de cada número a essas palavras. Os materiais estão em chinês simplificado.

<figure class="workshop-illustration">
  <img src="/illustrations/en/feedback-evidence.webp" srcset="/illustrations/en/feedback-evidence-560.webp 560w, /illustrations/en/feedback-evidence.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Várias fichas de comentário com a mesma marca estão presas juntas, e uma ficha com marca única é guardada à parte." loading="lazy" decoding="async">
  <figcaption>Uma mesma pessoa pode escrever vários comentários; uma opinião que aparece só uma vez também precisa ser guardada e encontrada.</figcaption>
</figure>

```text
Usando o cabeçalho de starter/issues-template.csv, organize starter/feedback.csv em my-issues.csv. Agrupe por etapa concreta e sintoma; cada comentário pertence a um único problema principal. Conte separadamente os comentários e os usuários distintos do grupo, liste todos os números de comentário (separados por espaço) e cite uma frase original por grupo com o número. Mantenha também o que só uma pessoa apontou e reescreva causas não comprovadas como perguntas a verificar. Use os nomes de coluna em chinês simplificado da tabela original e cite literalmente, sem converter os caracteres. Informe ainda o total de usuários sem repetição da tabela inteira.
```

**Como conferir as contas:** F01 e F08 são a mesma pessoa relatando duas vezes um problema de envio: 2 comentários, 1 pessoa. F02 fala de pagamento e não entra no envio. F06 veio de uma pessoa só, mas diz respeito a usuários de leitor de tela conseguirem achar a entrada: não o esconda em “Outros”.

Compare com `solution/issues.csv`: 6 problemas somam 20 comentários, com 14 usuários distintos no total. Somar pessoas por grupo dá 15 porque U03 aparece em dois grupos. `python3 scripts/check.py my-issues.csv` confere se cada número foi usado exatamente uma vez e se as citações batem caractere por caractere; a gravidade precisa ser julgada à parte.

## Foco deste grupo

- Como exigir fontes e citações
- Como transformar «acho que» em «encontrei esta evidência»
- Como limitar conclusões ao que as fontes realmente sustentam

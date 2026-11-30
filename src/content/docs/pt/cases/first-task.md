---
caseCategory: office
directoryOrder: 120
contentType: case
legacyVerification:
  status: "verified"
  products: "App / CLI / IDE / Cloud"
  basis: "Esta página é um exercício de introdução de baixo risco no manual: altera apenas um arquivo, proíbe rede, exige ler o diff e verificar ponto a ponto segundo os critérios de aceitação; os capítulos prévios (instalação, projeto de prática, verificação) foram cruzados; o conteúdo não depende de detalhes de versão de produto."
  checkedAt: "2026-07-26"
title: Primeira tarefa
description: Conclua uma pequena alteração com um prompt claro e aprenda a rever o resultado.
locale: pt
source_locale: zh-CN
source_revision: '5d823cf'
translation_status: reviewed
translated_at: 2026-07-28
reviewed_at: "2026-11-30"
---


Os exemplos abaixo pressupõem a **App para desktop**; o mesmo prompt funciona no CLI/IDE.

## Metadados

| Campo | Conteúdo |
|---|---|
| Público | Iniciantes |
| Cliente | App para desktop (recomendado) |
| Tempo estimado | 15–20 minutos |

## 1. Objetivo e contexto

**Objetivo:** Concluir uma alteração segura a um arquivo num projeto de prática.

**Critérios de sucesso:** Alterar apenas o arquivo indicado, o resultado corresponde à descrição de aceitação e consegue ler o diff.

## 2. Preparação

- Cliente instalado e sessão iniciada
- Abra uma pasta de prática descartável e confirme que ela contém `hello.md`. Esse é o único arquivo que você autoriza o Codex a modificar.

## 3. Prompt recomendado

```text
Objetivo: no final de hello.md, acrescentar uma seção «Exercício de hoje» com uma lista de três pontos.
Restrições: alterar apenas hello.md; não apagar conteúdo existente; não fazer pedidos de rede.
Aceitação: o arquivo termina com esse título e exatamente três itens de lista.
Se faltar informação, pergunte-me primeiro — não invente.
```

## 4. Execução e revisão

1. Antes de enviar a tarefa, confira o diretório de trabalho e o nome do arquivo. Guarde o texto original para comparar.
2. Uma gravação comum pode ocorrer sem confirmação. Se aparecer uma solicitação, confira se ela abrange apenas este exercício. Veja os diferentes modos em [aprovação e Sandbox](/pt/guide/cli/approvals-and-sandbox/).
3. Compare as duas versões: apenas `hello.md` deve ter mudado. O texto original deve permanecer intacto, seguido do título solicitado e de exatamente três itens de lista.

## 5. Próximos passos

- [Fundamentos de prompts](/pt/prompts/basics/)
- [Verificação](/pt/guide/quality/)
- [Começar aqui](/pt/guide/start-here/)

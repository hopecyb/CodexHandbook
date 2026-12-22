---
title: Saída estruturada
description: Fazer o exec produzir resultados parseáveis por máquina — para passos seguintes, painéis e portões de qualidade.
locale: pt
source_locale: zh-CN
source_revision: '68a69d7'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 30
legacyVerification: {"status": "verified", "products": "CLI / API", "basis": "Conferido com as páginas atuais Non-interactive mode e CLI reference: a finalidade de `--output-schema`, `-o/--output-last-message` e do fluxo de eventos JSONL de `--json`.", "checkedAt": "2026-11-19"}
---

Na primeira automatização, muita gente deixa o Codex escrever um parágrafo «que soa razoável». Serve para uma pessoa ler; não tanto para um script.

A saída estruturada resolve algo direto: o Codex devolver o resultado no formato que defines.

Se uma tarefa não interativa só produz texto livre, o passo seguinte tem dificuldade em decidir automaticamente «passou ou falhou?», «quantos achados?», «que gravidade?». A saída estruturada torna o resultado mais apto a um programa continuar a processar.

## Conteúdo desta página

- Quando pedir JSON / tabela Markdown / campos fixos
- Como vincular um JSON Schema com `--output-schema`
- Estratégia de degradação se o parse falhar

## Mal-entendidos frequentes

### A saída estruturada existe para o passo seguinte se encaixar

Muita gente ouve JSON e schema e toma por mania de engenharia.

A razão prática: se o passo seguinte é um script que julga sucesso/falha, um bot que comenta ou um painel que mostra resultados, precisas de um formato estável — não que o programa adivinhe cada vez o que estás a dizer.

### Formato estável ≠ conclusão fiável

A saída estruturada só garante que «parece o que pediste»; não garante que a tarefa foi bem compreendida.

Resolve a interface de saída; não substitui a definição da tarefa nem a verificação do resultado.

## Uma distinção direta

- Texto livre: para pessoas
- Saída estruturada: para programas

Se o passo seguinte é `jq`, um script, um painel, um portão de qualidade ou um bot de comentários, não deves depender só de linguagem natural livre.

## Prática mínima utilizável

Primeiro, guarde a interface de saída como um JSON Schema versionado, por exemplo `schemas/review-output.json`:

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "type": "object",
  "additionalProperties": false,
  "required": ["pass", "findings"],
  "properties": {
    "pass": { "type": "boolean" },
    "findings": {
      "type": "array",
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": ["severity", "file", "message"],
        "properties": {
          "severity": { "enum": ["P0", "P1", "P2"] },
          "file": { "type": "string" },
          "message": { "type": "string" }
        }
      }
    }
  }
}
```

Faça a CLI validar a mensagem final e gravá-la num arquivo, e depois deixe o passo seguinte verificar as condições de negócio:

```bash
mkdir -p artifacts
tmp=$(mktemp artifacts/.review.XXXXXX)
if codex exec --cd . \
    --output-schema schemas/review-output.json \
    --output-last-message "$tmp" \
    "$(cat prompts/structured-review.md)" \
  && jq -e '.pass == true' "$tmp" >/dev/null; then
  mv "$tmp" artifacts/review.json || {
    status=$?
    rm -f "$tmp"
    exit "$status"
  }
else
  status=$?
  rm -f "$tmp"
  exit "$status"
fi
```

O arquivo temporário fica no mesmo diretório do artifact definitivo, e a substituição atômica só acontece se o comando, o schema e a condição de negócio passarem. Em caso de falha, o código de saída diferente de zero é preservado e o artifact antigo não é tomado como resultado desta execução. O prompt ainda deve descrever o significado dos campos, mas as restrições de formato são as do schema.

## Distinguir três tipos de saída

| Entrada | O que você obtém | Adequado a |
|---|---|---|
| stdout padrão | A mensagem final legível por pessoas | Ver no terminal, pipelines simples |
| `-o` / `--output-last-message` | Grava apenas a mensagem final no arquivo indicado | artifact, combinação com `--output-schema` |
| `--json` | Fluxo de eventos JSONL da execução | Consumo de progresso, chamadas de ferramentas e telemetria; não é um único objeto JSON de negócio |

## Armadilhas frequentes

### 1. Depender só do prompt para dizer «saída em JSON»

O resultado pode vir com explicações misturadas ou com campos que variam. Na CLI atual, prefira `--output-schema`; a abordagem só com prompt fica como solução de compatibilidade para versões antigas.

### 2. Um nome de campo hoje, outro amanhã

Quando um script passa a depender de um campo, mantenha o schema como uma interface; não o altere à toa.

### 3. Querer que a saída estruturada resolva toda a vaguidade

Ela resolve a «estabilidade do formato». Se a própria tarefa está mal definida, o JSON só vai emitir de forma estável um resultado confuso.

## Fluxo de trabalho recomendado

```text
Definir schema (versão v1)
    → O Prompt referencia o ficheiro de schema @schemas/review-output.json
    → Executar exec
    → Validar com jq / validador próprio
    → Se não passar, exit 1
```

Com saídas grandes podes pedir um campo de caminho de ficheiro; o Agent escreve em `artifacts/` e a CI sobe o artifact.

## Como julgar

Se o resultado o consome «o programa seguinte», estrutura.
Se é sobretudo para ler e discutir, o texto livre costuma ser mais natural.

Enquanto o resultado tiver de continuar a ser processado por um programa, faz o Codex devolvê-lo com campos acordados e estáveis.

## Comparação com o SDK

| | CLI + output schema | SDK |
|---|---|---|
| Custo de integração | Baixo | Médio |
| Segurança de tipos | Por convenção + validação | Tipos do SDK |
| Adequado | Scripts de CI | Serviços multi-tenant |

Ver [Visão geral do SDK](/pt/guide/developer-platform/sdk-overview/).

## Erros frequentes

- Restringir o JSON só pelo prompt: o modelo mistura explicações e o parse falha
- Mudança de schema sem subir versão; CI antiga faz parse mal
- Meter secrets em campos JSON que voltam aos logs
- Sem comportamento de saída claro perante falha de parse

## Lista de aceitação

- [ ] Há ficheiro de schema ou campos documentados
- [ ] A CI falha de forma explícita se o parse falhar
- [ ] Saídas de exemplo em `fixtures/` para regressão
- [ ] Alinhado com a estratégia de [códigos de saída](/pt/guide/developer-platform/non-interactive/exit-codes-and-retries/)

## Fontes de referência
- [OpenAI: Non-interactive mode](https://learn.chatgpt.com/docs/non-interactive-mode)
- [OpenAI: CLI reference](https://learn.chatgpt.com/docs/cli/reference)

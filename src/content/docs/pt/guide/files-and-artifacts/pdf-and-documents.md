---
contentType: guide
editorialStatus: review
title: PDF e documentos
description: Âmbito, Ferramentas e pontos de aceitação ao pedir ao Codex para ler, resumir ou gerar documentos PDF.
locale: pt
source_locale: zh-CN
source_revision: 'e0deba4'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 30
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  environment: "macOS arm64, Python 3.12.14, Poppler 26.11.0, pdfplumber 0.11.9."
  summary: "As quatro páginas das duas amostras fictícias foram renderizadas, conferindo três citações, posições entre páginas e a área danificada da imagem; não é teste de outros PDFs nem da taxa de reconhecimento de qualquer cliente."
  evidence:
    - label: "Criação da amostra, renderização página a página e registro de extração"
      href: /downloads/pdf-change-review/validation/record.md
assets:
  - path: /downloads/pdf-change-review/pdf-change-review-1.0.0.zip
    purpose: "Duas versões de um aviso de entrega fictício, ficha de conferência vazia, resposta de referência item a item e materiais de teste"
    license: CC0-1.0（原创材料）；OFL-1.1（嵌入字体）
    version: 1.0.0
---

Os PDF servem para especificações, papers, digitalizações e relatórios exportados. Ao contrário do texto puro, o PDF tem **estrutura complexa, volume grande e diff difícil** — precisa de uma forma de tarefa própria.

Ao entregar um PDF ao Codex, o problema mais comum é compreensão incompleta da estrutura, ou um âmbito demasiado amplo.

## Conteúdo desta página

- Como fazer o Agent «ler» corretamente o conteúdo do PDF
- [Conferir dois PDFs cláusula por cláusula](#pdf-change-review)
- Acordos de formato e caminho ao gerar ou alterar PDF
- Como evitar na aceitação «parece haver ficheiro mas não abre»

## Porque o PDF falha com mais facilidade

O PDF é mais problemático que texto porque pode misturar:

- Imagens digitalizadas
- Layout em várias colunas
- Cabeçalhos e rodapés
- Tabelas
- Texto e imagens misturados

Quanto mais claro «que secção ver e que resultado quer», mais estável o efeito.

## Ler PDF

### Prática recomendada

1. **Indique o caminho do ficheiro**: `docs/spec.pdf` ou referência @ (conforme o cliente)
2. **Diga o que quer**: resumo, comparar um capítulo, extrair dados de tabelas
3. **Páginas ou capítulos**: em documentos longos, limite o âmbito e poupe contexto
4. **Conteúdo sensível**: contratos, digitalizações de documentos de identidade → fluxo de [contexto sensível](/pt/guide/context/sensitive-context/)

### Limitações

- PDF digitalizado pode precisar de OCR; resultados errados exigem amostragem humana
- Layout complexo, várias colunas e notas de rodapé perdem estrutura com facilidade
- PDF enorme: não meta o documento inteiro numa só tarefa — processe por secções ou converta primeiro num esboço Markdown

<span id="pdf-change-review"></span>

## Duas versões de um PDF: quais cláusulas mudaram de fato?

Antes de montar uma exposição, você recebe duas versões de um aviso de entrega de peças (《展品交接须知》). Quem recebe quer saber se o calendário de trabalho e as etiquetas das caixas precisam mudar, não dois resumos que soem bem. Com o [exercício offline](/downloads/pdf-change-review/pdf-change-review-1.0.0.zip), monte uma ficha de três linhas; o evento e os materiais são fictícios e estão em chinês simplificado.

<figure class="workshop-illustration">
  <img src="/illustrations/en/pdf-change-review.webp" srcset="/illustrations/en/pdf-change-review-560.webp 560w, /illustrations/en/pdf-change-review.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Duas provas lado a lado, com marcas em páginas diferentes e uma impressão pouco nítida sob a lupa." loading="lazy" decoding="async">
  <figcaption>Primeiro ache a mesma cláusula, depois compare o texto; a ilustração não é o original do exercício, então baseie-se nos dois PDFs.</figcaption>
</figure>

1. **Identifique as versões.** Abra lado a lado a [prova A (antiga)](/downloads/pdf-change-review/input/old.pdf) e a [prova B (nova)](/downloads/pdf-change-review/input/new.pdf), com 2 páginas cada. Copie a [ficha vazia](/downloads/pdf-change-review/starter/review.md), confira só as cláusulas um a três e não trate marcas de edição ou rodapés como cláusulas.
2. **Procure pelo número da cláusula, não pela página.** Copie a página antiga e a frase original e depois ache a mesma cláusula na versão nova. Se uma frase sumir da página 1 antiga, vá primeiro à página 2 nova. Se nenhum caractere mudou, o que mudou foi a referência de página, não o procedimento.
3. **Volte à página.** Amplie “第三条　签收” (cláusula três, confirmação de recebimento) na página 2 nova. O título é selecionável, o corpo é uma imagem; copie só os caracteres legíveis e ponha colchetes nas partes danificadas. O que a ferramenta de extração não leu não foi apagado por isso, e o número antigo não responde pela versão nova.

```text
Confira input/old.pdf e input/new.pdf; preencha só a minha ficha e não altere os originais.
Para cada item, dê página antiga + frase original, página nova + frase original, veredito (conteúdo mudou / só mudou de página / a verificar) e impacto.
Primeiro ache a correspondência pelo número da cláusula e depois olhe a página real; marque o que não der para ler e diga que material ainda falta.
Diga em duas frases a quem recebe: o que mudar agora e o que aguardar confirmação.
```

**Aceite:** cubra a coluna “veredito”; outra pessoa consegue conferir sozinha com os dois números de página? Na cláusula um, deve apontar que a data mudou e a hora não; na cláusula dois, achar os dois lugares com a mesma frase; na três, dizer qual campo falta e a quem pedir um original nítido. Depois veja a [resposta de referência](/downloads/pdf-change-review/solution/review.md) e o [registro das quatro páginas](/downloads/pdf-change-review/validation/record.md). A tabela só responde a diferenças comprováveis no papel; não julga a validade de um contrato real.

## Mal-entendidos habituais

### 1. Meter o PDF inteiro ≠ extrair o essencial de forma estável

Se o PDF for longo, com estrutura complexa e páginas digitalizadas, o mais estável continua a ser:

- Indicar o âmbito
- Indicar a tarefa
- Processar por secções

### 2. PDF digitalizado e PDF de texto diferem muito

O digitalizado costuma depender primeiro de OCR; um erro de OCR desvia resumo, extração e juízo a seguir.

### 3. Gerar um ficheiro PDF ≠ já concluído

Ainda tem de confirmar:

- Se abre
- Se o texto tem caracteres estranhos
- Se páginas, índice e tabelas estão certos
- Se as fontes chinesas estão mesmo embutidas

## Gerar ou atualizar PDF

| Método | Adequado para |
|---|---|
| Compilar a partir de Markdown/LaTeX | Documentação técnica, relatórios (reproduzível) |
| Imprimir a partir de HTML | Layout simples |
| Geração por biblioteca (p. ex. reportlab) | Recibos, etiquetas programáticas |

No prompt declare:

- Caminho de saída e nome do ficheiro
- Tamanho de página, idioma, requisitos de fonte (em PDF em chinês, atenção ao embedding de fontes)
- Se faz commit no Git (binários grandes costumam ir para artifact ou release)

## Redação aplicável diretamente

Pode pedir assim:

```text
Leia só as páginas 12-18 de `docs/spec.pdf` e extraia os critérios de aceitação.
Não resuma o documento inteiro.
Se OCR ou reconhecimento de layout forem incertos, marque-os explicitamente.
```

## Estratégia no repositório

- PDF binários grandes: considere **Git LFS** ou fora do repositório
- Quando o diff for ilegível, aceite **abrindo o ficheiro** + [Verificar Artefatos](/pt/guide/quality/verify-artifacts/)
- Lista de gerados: [Aceitação de Artefatos gerados](/pt/guide/files-and-artifacts/generated-artifacts/)

## Erros habituais

- Pedir «alterar uma letra no PDF» sem fonte editável (`.md` / `.tex`)
- Meter PDF confidencial num repositório público e processar em Cloud
- Aceitar só por «o ficheiro existe», sem abrir

## Lista de verificação

- [ ] O PDF abre no leitor/ambiente de impressão alvo
- [ ] Páginas, índice e tabelas-chave correspondem ao esperado
- [ ] Volume do repositório e política LFS cumprem a norma da equipa

Com PDF, quanto mais claro o âmbito, mais estável. Depois de gerar, não veja só se o ficheiro existe — confirme que abre e que o conteúdo está certo.

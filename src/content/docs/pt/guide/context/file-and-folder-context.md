---
title: contexto de arquivos e pastas
description: Indicar arquivos relevantes e evitar ruído irrelevante.
locale: pt
source_locale: zh-CN
source_revision: '102caf2'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 20
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  environment: "macOS arm64 / Python 3.12.11; amostra local incluída."
  summary: "A prévia não grava nada; uma cópia temporária ensaia as movimentações, a reversão item a item e a recusa em caso de conflito."
  evidence:
    - label: "Amostra, critérios de aceite e como repetir"
      href: /downloads/file-organizer/README.md
assets:
  - path: /downloads/file-organizer/file-organizer-1.0.0.zip
    purpose: "Prévia de 6 arquivos, 3 movimentações aprovadas e reversão numa cópia"
    license: CC0-1.0
    version: 1.0.0
---

Não diga só «ajude a alterar um pouco»: diga também ao Codex que arquivos deve ver e quais não.

Pode já saber que o problema está nalgum diretório; mas se o alcance não estiver claro, o Codex pode puxar também arquivos irrelevantes.

<span id="organize-files"></span>

## Arrumar arquivos bagunçados: primeiro, uma lista de prévia

Na área de trabalho há dois recibos com o mesmo nome, um de 36 yuans e outro de 30. Você quer classificar o material, não que o Codex adivinhe qual manter. [Baixar o exercício de organização (ZIP)](/downloads/file-organizer/file-organizer-1.0.0.zip), descompacte e abra a pasta. Pratique com os 6 arquivos dela, não com a sua pasta de downloads. Nomes e conteúdos estão em chinês simplificado.

<figure class="workshop-illustration">
  <img src="/illustrations/en/organize-files.webp" srcset="/illustrations/en/organize-files-560.webp 560w, /illustrations/en/organize-files.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Dois recibos com o mesmo carimbo redondo estão em lugares diferentes, na mesa e num escaninho, ao lado de uma lista de organização ajustável." loading="lazy" decoding="async">
  <figcaption>Ter o mesmo nome não é motivo para sobrescrever. Anote primeiro na prévia onde cada um está e depois decida o que mover.</figcaption>
</figure>

O pacote tem duas regras de nome: `纪要-*.md` (atas) vai para `会议` e `票据-*.csv` (recibos) para `账单`. Case os nomes originais sem converter caracteres.

**Primeiro só leitura; envie isto ao Codex:**

```text
Leia primeiro as regras de classificação do README.md e depois apenas leia starter/inbox, listando para cada arquivo o local atual, o destino proposto e o motivo. As duas regras de prefixo valem só para o diretório raiz; use os nomes das pastas de destino como estão no pacote; não mexa nos arquivos que já estão em subpastas. Com nomes repetidos ou uso incerto, deixe no lugar e diga o que precisa me perguntar. Coloque a prévia na conversa e pare: não mova, não crie nem apague nada.
```

**Você aprova:** compare com `solution/preview.csv`: 3 podem ser movidos; os recibos de mesmo nome, o recibo já arquivado e o bilhete de uso incerto ficam onde estão. Se algum dos recibos homônimos aparecer como “sobrescrever” ou “deduplicar”, devolva a lista e não execute.

Depois de conferir, envie: **“Aprovo esses 3. Rode `python3 scripts/organize.py rehearse --approve` na raiz do pacote e me mostre as movimentações reais e o resultado da reversão.”** O script só organiza uma cópia temporária recém-criada. Confira duas coisas: moveram-se exatamente os 3 da lista; e, após a reversão, todos os caminhos, pastas e conteúdos são iguais ao ponto de partida.

## Por que o alcance importa

Quando o alcance é demasiado amplo, estes problemas aparecem juntos:

- Lê muitos arquivos irrelevantes
- O Contexto fica ocupado por informação inútil
- Trata outro arquivo semelhante como alvo
- O alcance das mudanças ultrapassa o esperado

Por isso o contexto de arquivos e pastas serve para desenhar fronteiras.

## Por que delimitar o alcance dos arquivos

Pense nisto como levar alguém ao escritório a procurar documentos:

- Se disser só «vá procurar», pode revolver meio piso
- Se disser «olhe só a pasta azul do terceiro armário», a eficiência sobe muito

Com o Codex é igual. Quanto mais claro o alcance, menos precisa de completar por adivinhação.

## Um exemplo simples

Indique caminhos relevantes:

```text
Leia apenas src/components/Button.tsx e o respetivo arquivo de teste; não percorra o repositório inteiro.
```

Esta frase deixa claro ao mesmo tempo:

- Onde olhar
- Onde não olhar
- Não alargar o alcance por conta própria

## Mal-entendidos frequentes

### 1. Quanto mais arquivos relevantes, melhor?

Demasiado poucos fazem-no adivinhar; demasiados diluem o foco.
O mais adequado: **dar só o que a tarefa atual realmente precisa.**

### 2. Não sei onde estão os arquivos relevantes — o que fazer?

Pode pedir-lhe primeiro para reduzir o alcance, mas com o objetivo claro, por exemplo:

```text
Primeiro ajude a encontrar os arquivos relacionados com o estilo do botão de login; ainda não altere nada.
```

Localizar primeiro e executar depois costuma ser mais estável do que «percorrer o repositório inteiro e alterar pelo caminho».

### 3. Sem indicar alcance não importa — ele encontra sozinho?

Pode encontrar, mas o custo costuma ser:

- Lê mais
- Fica mais lento
- É mais fácil arrastar arquivos semelhantes
- É mais provável alterar sítios que não esperava

### 4. É preciso indicar pasta e arquivo?

Não necessariamente, mas quanto mais concreto, melhor.

- Já sabe o arquivo: aponte o arquivo
- Só sabe a zona aproximada: aponte primeiro o diretório
- Totalmente incerto: peça primeiro só localização e explicação

## Três coisas que convém acrescentar no prompt

Se recear que altere demais, acrescente no prompt:

1. Só olhar que arquivos ou diretórios
2. Não percorrer onde
3. Antes de modificar, dizer que arquivos serão afetados

No IDE, confirme se a raiz da área de trabalho atual está correta.

## Formulações prontas a usar

Pode usar esta forma:

```text
Olhe primeiro só `src/pages/home/` e `src/components/Hero.tsx`.
Não percorra `backend/` nem `scripts/`.
Se precisar de outros arquivos, diga-me primeiro porquê e só depois continue.
```

Indicar o alcance de arquivos ao Codex é reduzir adivinhação, ruído e alterações erradas.

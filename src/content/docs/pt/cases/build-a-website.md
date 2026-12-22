---
caseCategory: creation
directoryOrder: 40
title: 'Criar um site: dos materiais do evento a uma página para visualizar'
description: Baixe os requisitos, a página inicial e o resultado de referência para praticar layout responsivo, uso do teclado e correção reproduzível de um botão.
contentType: case
audiences: [creator, developer]
level: beginner
outputs: [html, markdown]
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  environment: "Página de referência original: Python 3.12.11 / Darwin arm64, navegador embutido do Codex, desktop e tela estreita; exercício de teclado: Playwright 1.62.1 / Chromium 153.0.8010.12, 1280 × 720."
  summary: "A página de referência e a falha de link foram conferidas em setembro; o exercício de teclado, incluído em novembro, foi medido antes e depois da correção com a mesma sequência de teclas. Isso não representa compatibilidade entre navegadores, conformidade de acessibilidade nem conclusão por leitores."
  evidence:
    - label: "Revisão no navegador e correções visuais reais"
      href: /downloads/reading-event/validation/browser-review.md
    - label: "Falha de link e registro do conserto"
      href: /downloads/reading-event/validation/recovery.json
    - label: "Registro tecla a tecla da falha de teclado e da correção"
      href: /downloads/keyboard-event/validation/record.md
assets:
  - path: /downloads/reading-event/reading-event-1.0.0.zip
    purpose: "Requisitos fixos, fatos fictícios, HTML inicial, página de referência, amostra com erro, modelo de aceite e scripts de verificação"
    license: CC0-1.0
    version: 1.0.0
  - path: /downloads/keyboard-event/keyboard-event-1.0.0.zip
    purpose: "Página com falha de teclado, página corrigida, ficha de aceite e rastro de foco do mesmo evento fictício"
    license: CC0-1.0
    version: 1.0.0
locale: pt
source_locale: zh-CN
translation_status: draft
translated_at: '2026-12-22'
source_revision: '9931f4a'
---

Transforme os materiais de um evento em um site de uma página que possa ser aberto no navegador. Entregue uma página estática local e um registro de aceite. O evento e o local são fictícios; a forma de inscrição ainda não foi definida.

[Baixar o pacote completo](/downloads/reading-event/reading-event-1.0.0.zip) · [Abrir a solução de referência](/downloads/reading-event/solution/index.html) · [Ler sobre os materiais](/downloads/reading-event/README.md)

## Objetivo e preparação

A página deve apresentar o evento, horário, local, limite de vagas, custo, o que levar e informações pendentes. O botão principal deve ir apenas às orientações de participação na própria página, sem sugerir que a inscrição já está disponível.

Depois de extrair o pacote, copie `starter` para uma nova pasta `work` e deixe o modelo editar somente `work/index.html`. Use `facts.md`, `brief.md` e `prompt.md` da raiz do pacote como entradas somente para leitura. Consulte `solution` apenas depois de terminar. O HTML pode ser aberto diretamente no navegador, sem instalar dependências de frontend.

Para usar um servidor local, siga o comando Python opcional no README. Se a porta estiver ocupada, escolha outra livre; não encerre um serviço desconhecido.

## Envie a tarefa

```text
Com base em facts.md e brief.md, termine o index.html atual como uma página
para um encontro de leitura. Altere somente index.html, usando HTML e CSS
incorporado. Não adicione dependências, acesso à rede, implantação ou envio.
Mantenha a forma de inscrição como pendente; o botão principal deve apenas
saltar para as orientações de participação nesta página. Ao terminar, confira
a tela de desktop, uma tela estreita de 375 px, o foco do teclado e os links
internos. Liste as verificações efetivamente feitas e o que falta; não declare
aprovados testes que não foram executados.
```

O [esboço do layout](/downloads/reading-event/wireframe.md) descreve a ordem de leitura em duas colunas no desktop e uma no celular. Cores e decoração podem mudar; os fatos, pontos desconhecidos e critérios de aceite não podem.

## Confira o resultado

| Verificação | Critério de aceite |
|---|---|
| Fatos | 17/10/2026, 14h–15h30, sala de leitura fictícia, 18 pessoas, grátis e levar um livro de forma voluntária correspondem aos materiais |
| Pendências | A inscrição permanece pendente; sem inventar QR code, telefone ou link |
| Celular | Legível a 375 px, sem rolagem horizontal |
| Interação | Tab alcança o botão principal com foco visível; Enter ou clique leva às orientações de participação |
| Escopo | Somente `work/index.html` mudou; sem nova dependência, formulário de coleta ou publicação externa |

Copie o [modelo de aceite](/downloads/reading-event/review-template.md) para fora da pasta de trabalho e preencha seus próprios resultados. A página de referência foi escrita pelo autor; o registro dele não substitui a conferência do resultado produzido pelo modelo nesta execução.

## Acompanhe uma falha de botão e sua correção

No pacote, o botão de `fixtures/broken.html` aponta incorretamente para `#signup`, enquanto a seção real é `#participation`. A página parece completa, mas o botão não chega ao destino.

Execução opcional:

```sh
python3 validation/reproduce.py
```

O reprodutor verifica a página quebrada em uma pasta temporária, sai com código 1 e informa `missing-fragment`. Depois altera apenas o `href`, verifica de novo e sai com código 0. O fixture original fica inalterado. O [registro salvo](/downloads/reading-event/validation/recovery.json) contém as duas verificações.

Não “corrija” apagando o botão ou ignorando o teste. Mude apenas o link de destino e clique para conferir. O script de links não avalia design, fatos nem experiência com teclado; verifique esses aspectos separadamente.

<span id="keyboard-event"></span>

## Validar a página do evento sem mouse

Desta vez o endereço do link está certo, mas quem usa só o teclado consegue chegar lá? [Baixar o exercício de aceite por teclado](/downloads/keyboard-event/keyboard-event-1.0.0.zip). Ele usa o mesmo encontro fictício com outra falha; não é preciso mudar a página da seção anterior, e não há inscrição real. Os materiais estão em chinês simplificado.

<figure class="workshop-illustration">
  <img src="/illustrations/en/keyboard-event.webp" srcset="/illustrations/en/keyboard-event-560.webp 560w, /illustrations/en/keyboard-event.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="A tecla Tab de um teclado ligada à página de um evento, com um contorno de foco em um dos links." loading="lazy" decoding="async">
  <figcaption>Olhe o contorno de foco antes de apertar a próxima tecla. A ilustração não é uma captura real; siga a página de prática.</figcaption>
</figure>

**Primeiro, seja um visitante.** Copie `starter/` para `work/` e salve à parte a [ficha de aceite](/downloads/keyboard-event/review.md). Abra `work/index.html` numa nova aba de um navegador de desktop, a partir de um endereço sem fragmento `#`. Não use o mouse em nenhum momento; observe o contorno de foco, que mostra onde a próxima tecla vai agir.

| Teclas em sequência | O que deve aparecer se estiver tudo certo? |
|---|---|
| `Tab` → `Tab` | Primeiro aparece “跳到主要内容” (ir ao conteúdo); no segundo toque, o contorno deve estar em “查看参与说明” (ver como participar). |
| `Shift+Tab` → `Tab` | Dá para voltar ao link de salto e avançar de novo ao principal, sem pular nem prender. |
| `Enter` | O foco vai para a seção “参与说明” e o endereço termina em `#participation`; ali ainda consta que a forma de inscrição não foi definida. |
| `Tab` → `Enter` | O contorno vai para “回到活动标题” (voltar ao título); ao acionar, o foco volta ao título e o endereço termina em `#event-title`. |

Na página com falha, **o segundo Tab pula o link principal** e cai em “回到活动标题”, mais abaixo. Anote a primeira tecla que desviou e onde caiu de fato, e passe isso ao Codex; dizer só “o botão quebrou” pode levá-lo a consertar um endereço que já estava certo.

```text
Corrija apenas work/index.html: apertando Tab duas vezes a partir do topo, o foco pula “查看参与说明” e cai em “回到活动标题”.
Mantenha os href, os dados do evento e o contorno de foco; não adicione formulário de inscrição, não acesse a rede nem envie nada.
Encontre o atributo que tira o link principal da ordem de Tab. Depois de alterar, liste as teclas a retestar e deixe em branco o que não tiver conferido de fato.
```

**Depois de corrigir, percorra tudo de novo.** A [correção de referência](/downloads/keyboard-event/solution/index.html) só remove `tabindex="-1"` do link principal, e o link com `href` volta à ordem normal de Tab. Não faça localizar e substituir na página toda: a seção de destino mantém o atributo para receber o foco nos saltos internos sem ocupar mais uma parada de Tab. Abra outra aba, repita as sete teclas da tabela e anote os dois resultados lado a lado.

O [registro medido](/downloads/keyboard-event/validation/record.md) traz o foco e o endereço de cada passo, antes e depois, no mesmo Chromium. Se o primeiro Tab for para a barra do navegador, confira se a página tem o foco e se o navegador permite tabular pelos links; anote a diferença de ambiente. Passar por esse único caminho não é uma validação de acessibilidade com leitor de tela, em todos os navegadores ou de um site inteiro.

## Ajuste visual real e limites da verificação

Na primeira checagem móvel do autor, o texto decorativo de um livro saía do cartão. Ele ajustou tamanho da fonte e espaçamento interno na tela estreita e verificou novamente. As observações de desktop e celular, foco do teclado, botão principal e fatos F1–F7 estão na [revisão do navegador](/downloads/reading-event/validation/browser-review.md).

Este exercício não testou todos os navegadores, um celular físico, o uso completo de leitor de tela nem a conclusão por leitores independentes. O site não foi publicado e a taxa de sucesso do modelo não foi medida. Antes de publicar, confirme separadamente hospedagem, conteúdo público e permissão de implantação.

Próximo: [revisar diferenças](/pt/guide/quality/review-diffs/) · [laboratório de recuperação de falhas](/pt/guide/reference/troubleshooting/failure-recovery-lab/)

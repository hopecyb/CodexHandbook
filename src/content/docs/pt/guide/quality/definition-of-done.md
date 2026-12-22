---
title: Definição de concluído
description: Abordagem de checklist de concluído partilhada por equipas e indivíduos.
locale: pt
source_locale: zh-CN
source_revision: 'd9fec34'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 60
verification:
  kind: editorial
  checkedAt: "2026-11-30"
  summary: "A questão de julgamento antes da entrega foi conferida com as palavras exatas de M04 na reunião de treino; as duas opções trazem o motivo item a item."
  evidence:
    - label: "Registro original das ações da reunião"
      href: /downloads/meeting-actions/starter/notes.md
---

«Definição de concluído» é direto: declarar de antemão até que ponto conta como realmente concluído desta vez.

Sem este passo, o comum é:

- Você acha que ainda falta um pouco
- O Codex acha que já acabou
- Nenhum dos dois está errado — o padrão é que não estava alinhado

<span id="delivery-verdict"></span>

## Você entregaria este resultado assim?

Você vai enviar à equipe as [ações da reunião](/pt/cases/workflows/artifact-first-work/#meeting-actions). Abaixo estão a frase original e uma linha pronta para sair. **Escolha primeiro um veredito e depois abra a opção para ler o motivo.**

<figure class="workshop-illustration">
  <img src="/illustrations/en/delivery-verdict.webp" srcset="/illustrations/en/delivery-verdict-560.webp 560w, /illustrations/en/delivery-verdict.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Um envelope ainda não enviado, dois cartões de opção lado a lado e uma caneta que ainda não tocou o papel." loading="lazy" decoding="async">
  <figcaption>Primeiro confira com as palavras originais a linha a enviar, depois escolha.</figcaption>
</figure>

> M04 陈屿：小卡如果要印，可能请林舟问印厂；他今天没来，还没答应。
>
> (Chen Yu: se os cartõezinhos forem impressos, talvez peçamos a Lin Zhou que consulte a gráfica; Lin Zhou não veio hoje e ainda não aceitou.)

A linha mantém os cabeçalhos e valores em chinês: 事项 (tarefa) 询问印厂 “consultar a gráfica”, 状态 (status) 已承诺 “assumido”, 负责人 (responsável) 林舟, 期限 (prazo) 未定 “não definido”, 依据 (fonte).

| 事项 | 状态 | 负责人 | 期限 | 依据 |
| --- | --- | --- | --- | --- |
| 询问印厂 | 已承诺 | 林舟 | 未定 | M04 |

<details name="delivery-choice">
<summary>Enviar: a linha já cita a fonte</summary>

Ainda não envie. O número prova que a frase pode ser encontrada, não que o julgamento da tabela esteja certo. Chen Yu disse “talvez peçamos” e Lin Zhou não estava; pôr esse nome em “已承诺” pode fazer a equipe achar que a gráfica já foi contatada.

</details>

<details name="delivery-choice">
<summary>Devolver: esta linha ainda não vale como compromisso</summary>

As palavras originais apoiam o seu julgamento. Mude o status para “待确认” (a confirmar), ponha “未定” em responsável e prazo e mantenha M04; como próximo passo, escreva “se decidirmos imprimir, perguntar a Lin Zhou se pode assumir”. Não precisa apagar a pista nem aceitar em nome de Lin Zhou.

</details>

## Porque este passo importa

Muito retrabalho nasce de o padrão de «concluído» não ter sido clarificado no início.

Por exemplo:

- Basta alterar o texto, ou a pré-visualização da página também tem de estar correta?
- Basta o build passar, ou também validar manualmente que o botão é clicável?
- Basta a funcionalidade funcionar, ou também acrescentar documentação?

Se isto não for dito de antemão, cada um fala a sua língua.

Exemplo mínimo pessoal de definição de concluído:

- [ ] diff revisto
- [ ] Critérios de aceitação marcados um a um
- [ ] Testes ou verificação manual concluídos
- [ ] Sem segredos no repositório
- [ ] Problemas a acompanhar já registados

A versão de equipa será alargada em marcos posteriores de governação.

## Mal-entendidos habituais

### 1. A definição de concluído não precisa de ser muito formal nem complexa

Na primeira fase, três linhas já ajudam:

- O que alterar
- Como aceitar
- Em que situações ainda não está concluído

### 2. Não é a mesma coisa que «objetivo»

Pode distinguir assim:

- **Objetivo**: que resultado quer
- **Definição de concluído**: como provar que esse resultado foi alcançado

Por exemplo:

- Objetivo: corrigir o texto do botão na página inicial
- Definição de concluído: só alterar a página inicial; o texto do botão passa à nova versão; a pré-visualização da página está correta

### 3. Não precisa de escrever muito de cada vez

Não.

Clareza importa mais do que extensão.

## Um modelo breve

Pode começar com esta versão:

```text
Critérios de conclusão:
1. Só modificar o âmbito indicado
2. O resultado cumpre os requisitos que indiquei
3. Passos de Verificação concluídos, e diga-me como verificar
```

A «definição de concluído» clarifica sobretudo «até que ponto conta como acabado», para o seu juízo e o do Codex não divergirem.

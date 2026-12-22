---
title: Thread, Tarefa e projeto
description: Esclareça a relação entre sessão, Tarefa e área de trabalho do projeto.
locale: pt
source_locale: zh-CN
source_revision: '46569b4'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 60
legacyVerification:
  status: verified
  products: App / CLI / IDE / Cloud
  basis: "Ajuda local da CLI sobre retomar sessões e documentação oficial do Cloud conferidas; arquivos locais, commits e resultados remotos são aceitos separadamente."
  checkedAt: '2026-11-30'
---

Produtos diferentes podem usar palavras um pouco distintas; neste handbook unificamos assim:

- **Projeto / área de trabalho**: pasta ou raiz do repositório a que o Codex se vincula
- **Thread / sessão**: uma conversa contínua; o contexto se acumula
- **tarefa**: um trabalho com objetivo claro (pode incluir várias chamadas de Ferramenta)

Muita gente mistura estes termos — e o problema mais comum fica assim:

- Por que ele ainda lembra o que eu disse antes
- Por que, mesmo tendo mudado a pergunta, ele segue na direção antiga
- Por que «no mesmo projeto» ainda se recomenda abrir uma Thread nova

O projeto define *onde* ele trabalha; a Thread define *ao longo de qual conversa* ele continua; a tarefa define *o que* você quer que ele faça desta vez. Separar as três camadas deixa muitos hábitos de uso bem mais claros.

![Ilustração: vista em corte de uma grande caixa de projeto com várias pastas de tarefas, cada uma com algumas conversas](/illustrations/pt/threads-tasks-projects.webp)

## Separe as três camadas primeiro

- **Projeto / área de trabalho**: para qual repositório ou pasta você o levou
- **Thread / sessão**: a conversa contínua atual entre vocês
- **tarefa**: um objetivo concreto dentro dessa conversa

No mesmo projeto pode haver muitas Threads.
Na mesma Thread pode ter havido mais de uma tarefa.
O problema costuma ser este: a tarefa mudou, mas a Thread ainda carrega contexto antigo.

<span id="state-after-close"></span>

## O que sobra depois de fechar a conversa?

Suponha que você editou com o Codex um aviso de evento, fechou a janela e, no dia seguinte, alguém da equipe diz “não recebi”. Ainda não peça ao Codex para refazer. **Fechar a janela não desfaz o que foi gravado em disco, e salvar na sua máquina não envia nada a ninguém.** Siga o que você realmente fez ontem:

<figure class="state-map">
  <figcaption><strong>Um aviso, quatro lugares para procurar registro</strong> · Cada seta exige a ação correspondente; não são quatro cópias sincronizadas automaticamente.</figcaption>
  <img src="/illustrations/en/state-after-close.webp" srcset="/illustrations/en/state-after-close-560.webp 560w, /illustrations/en/state-after-close.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Sobre uma mesa, um balão de fala, uma pasta e cartões encadernados, com uma bandeja em forma de nuvem pendurada à parte." loading="lazy" decoding="async">
  <ol>
    <li><strong>Discutido numa sessão</strong><span aria-hidden="true"> → </span>Histórico da conversa: dá para recuperar o pedido; um texto dizendo “feito” não é um arquivo.</li>
    <li><strong>Gravado num arquivo</strong><span aria-hidden="true"> → </span>Diretório de trabalho real: abra o aviso para conferir o que foi para o disco.</li>
    <li><strong>Alterações escolhidas e commitadas</strong><span aria-hidden="true"> → </span>Histórico Git local: o commit registra o que foi escolhido, que pode não incluir este aviso.</li>
    <li><strong>Delegado à parte ao Cloud</strong><span aria-hidden="true"> → </span>Página da tarefa na nuvem: confira o diff remoto; vê-lo não atualiza o diretório local.</li>
  </ol>
</figure>

| Ao reabrir, o que você procura? | Onde olhar primeiro | Quando considerar encontrado? |
|---|---|---|
| O prazo combinado ontem | A sessão original no cliente original; na CLI, `codex resume` permite escolher entre as sessões salvas | Você acha a frase combinada. Abrir uma conversa vazia não restaura a antiga. |
| O aviso alterado ontem | A pasta onde a tarefa rodou; se usou um worktree separado, veja nele, não só no diretório principal | Abra o arquivo real e confira a data. Num repositório Git, `git status --short` mostra o que não foi commitado; saída vazia não significa que o arquivo não existe. |
| Uma versão que possa ser repassada | Para um `notice.md` na raiz do repositório: rode `git show HEAD:notice.md` na branch de destino para ler essa versão; para outros arquivos, use o caminho relativo à raiz | Texto e data como esperado. Anote a versão com `git rev-parse --short HEAD`; se um colega for buscá-la no remoto, confira também o commit da branch remota ou do PR. |
| Trabalho em segundo plano iniciado na web | A tarefa Cloud correspondente: primeiro o status, depois logs e diff | “Aguardando resposta”, “concluída” e “mesclada” são estados diferentes. Para usar o resultado localmente ainda é preciso buscá-lo ou aplicar as alterações. |

**Autoteste de um minuto:** num diretório de prática recém-criado, peça ao Codex para escrever uma única linha de um aviso fictício, sem commit. Anote o caminho, feche a conversa e reabra o arquivo pelo gerenciador de arquivos. Ler essa linha só prova que o arquivo foi salvo; não que houve commit ou push, nem que alguma tarefa continua rodando. Um buffer não salvo do editor também não está no disco.

Para retomar na CLI, confira antes `codex resume --help`; sobre onde a execução acontece na nuvem, veja [a documentação do Cloud da OpenAI](https://learn.chatgpt.com/docs/cloud). Para outra pessoa assumir amanhã, entregue **o local do arquivo, a versão e o próximo ponto não verificado**, e não um “veja a conversa de ontem”.

## Sugestões práticas

- Ao mudar de tema, **abra uma Thread nova**, para evitar interferência do contexto antigo
- Em tarefas longas, escreva fases e checkpoints; veja [Prompts para tarefas longas](/pt/prompts/long-running-tasks/)
- Quando precisar continuar entre sessões, faça um resumo de Transferência: veja [Transferência e retomada](/pt/guide/agent-work/handoff-and-resume/)

## Mal-entendidos comuns

### 1. No mesmo repositório deveria usar sempre a mesma Thread?

Não necessariamente.
O repositório não mudou — isso não quer dizer que a tarefa não mudou.
Quando a tarefa muda de tema, a Thread antiga pode começar a trazer ruído.

### 2. Abrir uma Thread nova equivale a perder todo o contexto?

Isso não é necessariamente ruim.
Muitas vezes você precisa exatamente «descartar contexto irrelevante» e manter só o que é realmente relevante para esta tarefa.

### 3. tarefa e Thread são a mesma coisa?

Não são o mesmo conceito.
A Thread é como um recipiente; a tarefa é um trabalho concreto dentro do recipiente.

O projeto define onde ele age; a Thread define que histórico ele carrega; a tarefa define o que deve concluir desta vez.

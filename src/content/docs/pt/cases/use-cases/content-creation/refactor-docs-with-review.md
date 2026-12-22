---
title: Refatorar um site de documentação com revisão
description: "Refatore em pequenos passos um site de documentação Astro/Starlight; com uma página em chinês e duas traduções, pratique marcá-las como desatualizadas, corrigir o texto e verificar um download compartilhado."
locale: pt
source_locale: zh-CN
source_revision: '6873734'
translation_status: draft
translated_at: '2026-12-22'
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  environment: "Darwin arm64, biblioteca padrão do Python 3.12.11."
  summary: "Só o exercício de defasagem de tradução foi executado. O caso errado sai com 1 e, após revisão página a página, com 0; três testes de regressão passam. Os passos de build do site são exemplos; não houve revisão independente de tradução nem teste no cliente."
  evidence:
    - label: "Comandos de verificação offline, falhas esperadas e resultados reais"
      href: /downloads/translation-drift/validation/run.md
assets:
  - path: /downloads/translation-drift/translation-drift-1.0.0.zip
    purpose: "Uma página em chinês, duas traduções propositalmente erradas, um verificador offline e referências de revisão página a página"
    license: CC0-1.0
    version: 1.0.0
caseCategory: "development"
directoryOrder: 75
contentType: "case"
---

Este caso demonstra tarefas de **engenharia de conteúdo**: Markdown multi-ficheiro, configuração da barra lateral, verificação por build. A stack é semelhante à deste manual, mas o cenário migra para qualquer site estático.

Quer só praticar a atualização de traduções? Vá para o [exercício offline com uma página e duas traduções](#translation-drift); não é preciso montar um site antes.

## Metadados

| Item | Valor |
|---|---|
| Domínio | Criação de conteúdo / engenharia de documentação |
| Entrada | CLI ou IDE |
| Risco | Médio (muitas ligações e navegação) |
| Duração | 1–3 horas (conforme a escala) |

Descrição do modelo: [modelo de caso](/pt/cases/use-cases/case-study-template/)

## Contexto

Após acrescentar um capítulo ao site de documentação, é preciso:

1. Atualizar os slugs da barra lateral em `astro.config`
2. Corrigir ligações relativas no texto
3. `npm run build` sem erros

Humanos esquecem facilmente slugs; adequado a um Agent **executar por checklist + aceitar com build**.

## Preparação

- [ ] Ramo git limpo
- [ ] `npm run build` a correr localmente
- [ ] Lista de caminhos das novas páginas e posição-alvo na sidebar

## Prompt da tarefa (exemplo)

```text
Objetivo: acrescentar environment-variables.md a 12-reference e ligá-lo à barra lateral e ao index.
Restrições: alterar apenas src/content/docs e astro.config.mjs; não atualizar dependências.
Aceitação: npm run build com sucesso; sem ligações mortas.
Passos: alterar config primeiro, depois escrever o md, por fim atualizar 12-reference/index.md.
```

## Pontos de execução

- **Config primeiro, conteúdo depois:** evitar build a reportar missing slug
- Commit de 3–5 arquivos por lote, para facilitar a review
- Usar [Explorar—Planejar—Executar—Verificar](/pt/cases/workflows/explore-plan-execute-verify/)

## Verificação

- [ ] Cada slug da barra lateral tem arquivo correspondente
- [ ] Ligações internas seguem a convenção de caminhos relativos
- [ ] Log do build sem avisos Starlight (se a equipe exigir zero avisos)

<a id="translation-drift"></a>

## O original em chinês mudou: como impedir que os outros idiomas ensinem o passo antigo?

Uma apostila em chinês sobre o carrinho acaba de trocar “edite o original” por “copie primeiro e edite só a cópia”, e a lista para download passou à v2. Quem lê em inglês continua estragando o original; quem lê em japonês clica, no último passo, numa lista que não existe. As duas páginas fazem build; `reviewed` numa tradução só quer dizer que alguém olhou da última vez.

<figure class="workshop-illustration">
  <img src="/illustrations/en/translation-drift.webp" srcset="/illustrations/en/translation-drift-560.webp 560w, /illustrations/en/translation-drift.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Três cartões com marcas diferentes, ligados a uma pasta de origem e a uma bandeja de downloads; uma lupa confere as ligações." loading="lazy" decoding="async">
  <figcaption>A marca de versão avisa para conferir; qual arquivo editar e onde baixar se verifica no texto.</figcaption>
</figure>

[Baixar o exercício offline com uma página e duas traduções (ZIP, v1.0.0)](/downloads/translation-drift/translation-drift-1.0.0.zip). Descompacte e abra um terminal no diretório com `drift.py`; só é preciso Python 3.10+ e uns 20–30 minutos. Rode os comandos um a um; no Windows, `python3` pode virar `py -3`. As páginas do exercício estão em chinês, inglês e japonês.

```sh
python3 drift.py init
python3 drift.py check
python3 drift.py mark-stale
```

O primeiro só cria um novo `work/` e preserva os originais. O segundo deve sair com **1**: o inglês acusa `EDIT_TARGET`, o japonês `DOWNLOAD` e ambos `REVIEW`. Compare `input/zh-before.md.txt` com `work/zh.md` e separe “mudou o arquivo a editar” de “mudou a lista”. O terceiro marca as duas traduções como `stale` e **mantém o `source_revision` antigo**; trocar um rótulo não é trocar a tradução.

| Qual página | Na cópia, mude só isto | Como revisar |
|---|---|---|
| `work/en.md` | No passo 2, `starter/cart.js` → `work/cart.js` | Leia a tradução: primeiro copia e depois edita só a cópia? Não perca o “só” nem coloque o original como alvo. |
| `work/ja.md` | Destino do download `/ja/downloads/cart-check-v2.txt` → `/downloads/cart-check-v2.txt` | Arquivo compartilhado não leva prefixo de idioma. Abra `work/public/downloads/cart-check-v2.txt` e confirme que é a lista nova. |

Corrija primeiro o inglês e rode `python3 drift.py check`: o erro de destino some, mas `stale` deve permanecer. Depois de conferir frase a frase, confirme um idioma por vez; use a data real da revisão:

```sh
python3 drift.py review en --date 2026-11-30
python3 drift.py check
# Só agora corrija o japonês e abra a lista para revisar.
python3 drift.py review ja --date 2026-11-30
python3 drift.py check
```

No meio deve aparecer `en: OK` com o japonês ainda vermelho, saída **1**; só no fim `en: OK` e `ja: OK`, saída **0**. Cada revisão atualiza `source_revision`, `translation_status` e `reviewed_at`. Guarde as saídas vermelha e verde e as duas diferenças do texto. `review` falha sem a correção, e também não se “apaga o vermelho” atualizando versões em massa.

**Não deixe o sinal verde ler a tradução por você.** Se o “only” em inglês virasse “never”, os caminhos não mudariam e o verificador poderia aprovar. Ele só confere caminhos, links e registros de revisão deste exercício. `reference/` traz dois resultados de referência; `python3 test_drift.py` repete tudo num diretório temporário sem tocar na sua cópia. Para o seu site, leve “listar as páginas afetadas → marcar como desatualizadas → corrigir e revisar manualmente → confirmar idioma por idioma”, e não o script do exercício como carimbo para o site todo.

## Recuperação de falhas

| Problema | Tratamento |
|---|---|
| Erro de slug na sidebar | Confrontar docs Astro; corrigir slug ou acrescentar md |
| Ligação morta | `grep` o caminho-alvo; corrigir ligação ou acrescentar página |
| Build OOM | Alterar por lotes; aumentar memória Node localmente |

## Retrospectiva

- À terceira ocorrência do mesmo «novo capítulo + sidebar», consolidar como Skill
- Marcar itens concluídos no ROADMAP para evitar desfasamento entre documentação e plano

## Fontes de referência
- Fluxo real de iteração M2 da documentação neste repositório

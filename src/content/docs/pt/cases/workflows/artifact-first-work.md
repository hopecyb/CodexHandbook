---
title: Artefato primeiro
description: Acordar primeiro a forma e o caminho do artefato final, depois derivar os passos — adequado a documentação, configuração, relatórios e entregáveis semelhantes.
locale: pt
source_locale: zh-CN
source_revision: 'db770b2'
translation_status: draft
translated_at: '2026-12-22'
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  environment: "macOS arm64 / Python 3.12.11; amostra local incluída."
  summary: "Amostra fixa com 4 itens; confere compromissos, propostas, responsáveis e prazos, sem avaliar redação livre."
  evidence:
    - label: "Amostra, critérios de aceite e como repetir"
      href: /downloads/meeting-actions/README.md
assets:
  - path: /downloads/meeting-actions/meeting-actions-1.0.0.zip
    purpose: "Falas da reunião, tabela de ações vazia, resposta de referência e conferência de campos"
    license: CC0-1.0
    version: 1.0.0
---

**Artefato primeiro** significa clarificar a forma e a localização do entregável antes de deixar o Codex derivar os passos. Adequado a tarefas com saída clara — documentos Markdown, OpenAPI, scripts de migração, esboços de apresentação — e pode combinar-se com [trabalho orientado por especificação](/pt/cases/workflows/specification-driven-work/).

## Foco desta página

- Como descrever a estrutura do artefato em vez dos detalhes do processo
- Verificação de consistência em artefatos multi-ficheiro
- Alinhamento com as capacidades de [arquivos e artefatos](/pt/guide/files-and-artifacts/)

<span id="meeting-actions"></span>

## Transformar anotações de reunião em ações que dá para acompanhar

A tabela enviada depois da reunião precisa separar “eu sou responsável” de “dá para perguntar a essa pessoa”. [Baixar o exercício de ações de reunião (ZIP)](/downloads/meeting-actions/meeting-actions-1.0.0.zip), descompacte e entregue ao Codex as 5 frases de `starter/notes.md`. A tabela usa três status fixos dos materiais em chinês: `已承诺` (comprometido), `提议` (proposta) e `待确认` (a confirmar).

<figure class="workshop-illustration">
  <img src="/illustrations/en/meeting-actions.webp" srcset="/illustrations/en/meeting-actions-560.webp 560w, /illustrations/en/meeting-actions.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Uma cadeira vazia ao lado da mesa de reunião; sobre a mesa, um cartão de tarefa preenchido por alguém e um bilhete ainda sem dono." loading="lazy" decoding="async">
  <figcaption>Registre quem disse o quê e depois decida se é compromisso, sugestão ou algo a confirmar.</figcaption>
</figure>

```text
Usando o cabeçalho de starter/actions-template.csv, organize as anotações em my-actions.csv sem alterar o original. Para cada item, informe a tarefa, o status (use exatamente os três status do README.md), responsável, prazo, número e texto da frase de origem, e como acompanhar. Sem pessoa ou data definida, escreva “未定”; não trate quem sugeriu como quem vai executar. Mantenha os cabeçalhos, status e citações em chinês simplificado dos materiais, sem converter caracteres. Escreva prazos definidos como YYYY-MM-DD HH:MM.
```

**Na conferência, não conte apenas as linhas.** Em M02, 方晴 assume o texto da página de inscrição e dá um prazo; em M05, 周禾 aceita revisar o roteiro, mas não dá data. As duas linhas são compromissos, mas só a primeira pode ter prazo. Confira mais duas: M03 é uma proposta, e 林舟, citado em M04, não assumiu o trabalho.

Primeiro leia a saída com as suas palavras; depois compare com `solution/actions.csv` ou peça ao Codex para rodar `python3 scripts/check.py my-actions.csv` na pasta do exercício, conferindo quatro citações e os campos principais. Em seguida, faça as [questões de veredito de entrega](/pt/guide/quality/definition-of-done/#delivery-verdict).

## Prática mínima viável

```text
Artefato-alvo:
- docs/api/auth.md (com 3 subseções: visão geral, endpoints, códigos de erro)
- Estilo consistente com @docs/api/users.md

Primeiro produza o esboço do sumário e os pontos de cada seção; não escreva o texto completo;
após a minha confirmação, gere e verifique se as ligações internas são válidas.
```

## Fluxo recomendado

```text
Definir a lista de artefatos (caminho + formato + referência de exemplo)
    → Esboço ou ficheiros-esqueleto
    → Confirmação humana
    → Preencher conteúdo + ligações cruzadas
    → Verificar (lint, verificação de ligações, pré-visualização)
```

Para artefatos visuais, peça capturas ou notas de pré-visualização; ver [verificar artefatos](/pt/guide/quality/verify-artifacts/).

## Erros comuns

- Caminho do artefato inconsistente com as convenções do repositório (diretório errado)
- Gerar só um arquivo e ignorar navegação e atualização do index
- Não confrontar com o exemplo — estilo fragmentado
- Artefatos binários (pptx/docx) sem explicar como o humano abre e aceita

## Limites de segurança

- Se o gerado incluir conteúdo com direitos de terceiros, é necessária verificação humana de conformidade
- Não sobrescrever caminhos de configuração de produção; produza primeiro num ramo ou sob `draft/`

## Lista de aceitação

- [ ] Todos os arquivos declarados existem e abrem
- [ ] Formato consistente com o exemplo citado
- [ ] Ligações / sumário / frontmatter válidos
- [ ] Cumpre [definir concluído](/pt/prompts/define-done/)

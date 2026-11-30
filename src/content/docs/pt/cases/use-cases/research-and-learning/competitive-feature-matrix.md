---
caseCategory: creation
directoryOrder: 85
contentType: case
level: beginner
audiences: [creator, team]
outputs: [markdown]
editorialStatus: review
verification:
  kind: editorial
  checkedAt: "2026-11-30"
  summary: "Cada célula do gabarito foi conferida com os sete trechos fictícios. Não foram avaliadas as respostas do modelo nem a taxa de conclusão por leitores independentes."
assets:
  - path: /downloads/competitive-feature-matrix/competitive-feature-matrix-1.0.0.zip
    purpose: "Três documentos fictícios datados, uma tabela em branco com seis células, o gabarito e as notas de conferência."
    license: CC0-1.0
    version: 1.0.0
title: "Caso: matriz de comparação de funcionalidades"
description: "Compare comentários, histórico de versões e exportação em dois produtos fictícios. Cite a fonte de cada célula e separe o que está confirmado do que falta verificar."
locale: pt
source_locale: zh-CN
source_revision: "f57773f"
translation_status: reviewed
translated_at: "2026-11-30"
reviewed_at: "2026-11-30"
---

Sua equipe quer escolher uma ferramenta de tarefas. Convidados podem comentar? Por quantos dias ficam guardadas as versões anteriores? Dá para exportar a lista de tarefas diretamente em CSV? A entrega não é um ranking, mas uma **tabela com dois produtos e três perguntas** que permita conferir cada resposta e identificar o que perguntar ao fornecedor.

[Baixar o exercício offline (ZIP)](/downloads/competitive-feature-matrix/competitive-feature-matrix-1.0.0.zip) · [Ver os trechos das fontes](/downloads/competitive-feature-matrix/starter/sources.md) · [Abrir a tabela em branco](/downloads/competitive-feature-matrix/starter/matrix.md)

## 1. Prepare sua cópia de trabalho

Descompacte o arquivo, copie `starter/` para uma pasta nova chamada `work/` e abra apenas `work/`. Nela estão `sources.md` (sete trechos numerados de três documentos) e `matrix.md` (a tabela em branco). Deixe o gabarito fechado por enquanto. Preencha a tabela em um editor de texto ou peça ajuda ao Codex; o exercício funciona offline.

O material em chinês retrata a situação em 2026-11-30. Compare apenas as edições para equipes dos produtos fictícios **纸桥 2.0** e **页舟 3.1**. Uma data mais recente ou a possibilidade de converter um arquivo são pistas, não garantias do produto.

## 2. Preencha uma célula e aplique o mesmo critério às cinco restantes

Q1 diz que convidados podem comentar, mas não editar o texto da tarefa. Para 纸桥, você pode escrever: **“Confirmado: convidados podem comentar, mas não alterar o texto da tarefa [Q1].”** Escrever que convidados podem editar tarefas seria um erro, mesmo com o identificador correto.

| O que mostram as fontes | O que escrever na célula |
|---|---|
| Uma frase responde expressamente para aquela versão e função de usuário | Marque “Confirmado”; informe sim, não ou o valor, o identificador e as condições aplicáveis. |
| Dois documentos dão respostas incompatíveis à mesma pergunta | Marque “Fontes em conflito — a confirmar”; registre as duas afirmações e seus identificadores. Não decida pela data. |
| Uma funcionalidade relacionada é mencionada, mas a pergunta não é respondida | Marque “Informação insuficiente — a confirmar”; diga o que falta e cite o trecho mais próximo. |

Em `work/`, você pode pedir:

```text
Leia apenas sources.md e preencha somente matrix.md. Compare as edições para equipes de 纸桥 2.0 e 页舟 3.1. Não use a internet nem consulte o gabarito.
Em cada célula, indique o estado, a resposta ou a lacuna e o identificador do trecho. Preserve condições como convidado, administrador e exportação direta.
Em caso de conflito, cite as duas frases e seus identificadores. Se não houver prazo de retenção, não invente um número.
Abaixo da tabela, escreva uma pergunta concreta ao fornecedor para cada ponto pendente.
```

## 3. Volte às citações antes de entregar

Localize em `sources.md` a frase correspondente a cada uma das seis células. Poder restaurar uma versão informa por quantos dias ela fica disponível? “Apenas XLSX” permite a mesma conclusão que “o documento não menciona CSV”? Se dois textos sobre a mesma versão divergem, você manteve as duas informações?

Só então abra o [gabarito com as notas de conferência](/downloads/competitive-feature-matrix/solution/matrix.md). O resultado esperado é **4 células confirmadas, 1 conflito e 1 caso de informação insuficiente**. Acertar a contagem não basta: cada trecho deve sustentar a conclusão, e cada pendência precisa de uma pergunta específica. Se você transformou “não informado” em “não oferece suporte”, corrija essa célula e explique o que a fonte de fato diz.

Entregue seu próprio `work/matrix.md`, não o gabarito. O objetivo é verificar citações e inferências, não eleger o melhor produto.

## Opcional: use produtos reais

Defina a versão, o plano, a função do usuário e a data de consulta. Substitua os trechos fictícios por fontes oficiais e registre a URL e a seção de cada passagem. Separe as observações de testes internos da documentação pública; deixe em aberto o que o fornecedor ainda precisa esclarecer. Para reutilizar a tabela de evidências, veja o [Skill de pesquisa com fontes](/pt/skills/examples/research-skill/) e o [guia de verificação de fontes](/pt/guide/quality/validate-sources/).

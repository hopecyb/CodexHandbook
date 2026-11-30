---
caseCategory: office
directoryOrder: 80
title: Pré-visualizar antes de organizar documentos em lote
description: Resolva a organização de documentos com nomes, formatos e campos inconsistentes sem perder os originais.
contentType: case
audiences: [creator, beginner]
casePreparation: repository
level: beginner
estimatedMinutes: 40
outputs: [markdown, csv]
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: A implementação de referência da biblioteca padrão, a verificação independente e as amostras planejadas de falha foram executadas; não houve teste com leitores, segunda revisão humana ou aceitação visual no navegador.
  environment: Darwin arm64 / Python 3.12.11; biblioteca padrão offline, sem depender de um cliente Codex específico.
  evidence:
    - label: Resumo de execução desta página e registros nos materiais
      href: /cases/batch-clean-documents/#verification
assets:
  - path: /downloads/batch-clean-documents/batch-clean-documents-1.0.0.zip
    purpose: Documentos sintéticos desorganizados, scripts de pré-visualização e reversão, resultados de referência e amostras de falha
    license: CC0-1.0
    version: 1.0.0
locale: pt
source_locale: zh-CN
source_revision: '03b75ef'
translation_status: draft
translated_at: 2026-11-30
---

Esta página resolve o problema de organizar um lote de documentos com nomes, formatos e campos inconsistentes sem perder os originais. Ao terminar, você conseguirá revisar uma prévia, transformar três documentos sintéticos de texto simples em cópias padronizadas e numa tabela de campos, e desfazer os resultados gerados nesta execução.

É necessário saber fornecer materiais locais ao Codex; leitura e conferência manual não exigem programação, mas os scripts de referência do pacote exigem Python 3.10+. O tempo indicado é uma estimativa editorial, não cronometrada com leitores.

![Documentos desorganizados passam primeiro por uma etapa de pré-visualização; cópias organizadas são geradas e os originais ficam numa bandeja separada](/illustrations/pt/b-document-preview-gate.webp)

## Diferença em relação ao exercício de organizar arquivos

[Organizar arquivos — como lidar com nomes repetidos](/pt/guide/context/file-and-folder-context/#organize-files) pratica contexto de diretórios e tratamento de nomes repetidos. Aqui, em vez de mover um conjunto de arquivos, tratamos aliases de campos, formatos de data e estrutura **dentro dos arquivos**, produzindo também uma tabela de campos com fontes rastreáveis.

O escopo são três textos simples UTF-8, sem estilos Word, diagramação de PDF ou reconhecimento de digitalizações. Padronizar nomes é só parte da entrega; os txt originais são sempre preservados.

## Exemplo mínimo e materiais

Os campos `日期：2026/06/03` e `主题：选题会` de `零散记录 甲.txt` dão origem a `documents/2026-06-03_DOC-01.md`, e a tabela registra `DOC-01,2026-06-03,选题会,角色甲`. No corpo, só se removem espaços externos, sem reescrever “confirmar dois rascunhos”.

Diretório dos materiais no repositório: `examples/complete-workflows/creator/batch-clean-documents/`. Todos os nomes de pessoas são papéis sintéticos e os materiais usam CC0 1.0. [Baixar o pacote completo de exercícios v1.0.0 (ZIP)](/downloads/batch-clean-documents/batch-clean-documents-1.0.0.zip), ou consulte apenas o [README](/downloads/batch-clean-documents/README.md).

| Material | Conteúdo |
|---|---|
| `brief.md`, `input/rules.md` | Limites das alterações, aliases de campos, datas e regras de nomes |
| `input/*.txt` | Três documentos sintéticos com nomes e dois-pontos inconsistentes |
| `prompts/` | Leitura, pré-visualização e execução, seguidas de conferência |
| `solution/clean.py`, `solution/preview.json`, `solution/reference/` | Ferramenta de referência da biblioteca padrão, prévia e cópias de entrega |
| `validation/` | Valores esperados independentes, hashes de entrada, testes de falha/rollback e registros |

## 1. A pré-visualização deve vir antes da execução

```text
Leia brief.md, input/rules.md e os três txt, sem consultar solution.
Liste nome original, nome de destino, identificador, data, título, responsável e decisão sobre o corpo.
Padronize datas em YYYY-MM-DD; mapeie ID/编号, 主题/标题 e 内容/正文 conforme as regras.
Produza primeiro preview.json, sem documentos finais; espere eu conferir os três mapeamentos.
Pare se houver campos ausentes, ID repetido, campo desconhecido ou data inválida, sem adivinhar.
Preserve os originais e grave resultados somente num novo my-output/.
```

Confira manualmente cada nome de destino e data, além de possíveis exclusões ou alterações acidentais no corpo. A prévia não é apenas a contagem “serão processados 3 arquivos”. O `prompts/02-produce.md` do pacote exige uma parada para confirmação aqui, em vez de unir automaticamente prévia e execução numa única instrução.

O comando de pré-visualização da ferramenta de referência está abaixo. Execute no diretório dos materiais, com Python 3.10+:

```sh
python3 solution/clean.py preview --plan preview.json
```

Ele não gera documentos finais; a prévia contém o SHA-256 dos arquivos de origem (uma impressão digital para conferir mudanças nos bytes) e todos os campos. Se já existir uma prévia com o mesmo nome, a sobrescrita é rejeitada; revise e escolha outro nome.

## 2. Após confirmar, gere cópias e tabela de campos

Só depois de confirmar a prévia, execute separadamente:

```sh
python3 solution/clean.py apply --plan preview.json --output my-output
python3 validation/check.py --output my-output
```

A entrega inclui três `documents/*.md`, `fields.csv` e `execution.json`. A ferramenta relê os originais e compara a prévia completa com o conteúdo atual; para se a entrada mudou ou a prévia foi editada manualmente. O diretório de saída não pode existir; se existir, não o sobrescreve nem acrescenta sufixos automaticamente.

O validador independente não chama a função de limpeza; usa três conjuntos fixos de valores esperados para conferir nomes, corpos, campos e hashes originais. Abra também os três documentos manualmente: identificador, data e responsável devem corresponder aos originais um a um. Contagem correta de arquivos não garante conteúdo correto.

## 3. Exemplo de erro e reformulação

**Contraexemplo planejado:** “Coloque todos os documentos no mesmo formato, sobrescreva nomes repetidos e invente um responsável quando faltar.” Isso confunde nomes iguais com conteúdo igual e fabrica registros.

Reformule: “Liste problemas de campos ausentes, sem inventar nomes; revise primeiro os três mapeamentos; pare se o novo diretório já existir. Preserve os originais e padronize a estrutura nas cópias.” Os testes negativos cobriram de fato prévia desatualizada, prévia alterada, execução repetida e desfazer após edição; não são transcrições de conversas com modelos.

## 4. Desfazer sem perder alterações posteriores

Desfaça somente resultados desta execução que não foram alterados:

```sh
python3 solution/clean.py rollback --output my-output
```

O rollback exclui **todo o diretório de resultados desta execução**, preservando os originais; antes de executar, confirme se a entrega ainda é necessária e guarde outra cópia se preciso. A ferramenta verifica o manifesto de execução, hashes e arquivos/diretórios extras. Se os resultados foram editados, os originais mudaram ou surgiram arquivos no diretório, rejeita a exclusão e preserva o estado para exame humano, sem limpeza forçada.

| Sintoma | Próximo passo |
|---|---|
| Entrada alterada, prévia desatualizada | Leia o diff, gere com outro nome de prévia e confirme novamente |
| Saída já existe | Preserve o diretório antigo e use outro caminho de destino vazio |
| Campo ausente ou ID repetido | Confira a fonte original, sem alterar o validador para contornar |
| Rollback rejeitado | Examine o manifesto e alterações posteriores, salve o conteúdo necessário e decida manualmente |

- [ ] Confirme manualmente as três prévias, não apenas a quantidade.
- [ ] Os três documentos correspondem à tabela de campos, item por item, sem reescrever os corpos.
- [ ] Os hashes de entrada não mudaram e o manifesto permite rastrear as fontes.
- [ ] Teste rejeições e rollback em cópias temporárias; preserve o diretório final da entrega.

Continue em [verificar resultados](/pt/guide/quality/). O rollback deste exemplo decorre de “não alterar os originais”; não promete recuperar quaisquer arquivos já sobrescritos.

<a id="verification"></a>

## Registro de execução e escopo

Em 2026-11-30, o autor executou a implementação de referência, `python3 validation/check.py` e `python3 validation/test_failures.py` em Darwin arm64 / Python 3.12.11, todos com saída 0. Saída da conferência independente:

```text
CHECK PASS: 3 names, bodies, fields; input hashes unchanged
```

Os subcomandos de verificação ou execução das amostras de falha saíram com 1 conforme esperado; o script de testes confirmou a rejeição e saiu com 0. Comandos completos, saídas literais e códigos de saída estão no `validation/record.md` dos materiais. O SHA-256 das entradas está em `validation/input-manifest.json`.

Não houve build do site, tarefas num cliente real ou cronometragem com leitores; apresentação visual dos gráficos, julgamentos em linguagem natural e ilustrações aguardam aceitação humana. A aprovação do script cobre apenas os materiais fixos e a estrutura acordada deste exercício.

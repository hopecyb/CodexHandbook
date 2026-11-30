---
caseCategory: office
directoryOrder: 90
title: Transformar três opções num memorando de decisão que aceita questionamentos
description: Evite recomendações que, mesmo após ler todas as opções, selecionam apenas evidências favoráveis.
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
      href: /cases/decision-memo-from-options/#verification
assets:
  - path: /downloads/decision-memo-from-options/decision-memo-from-options-1.0.0.zip
    purpose: Materiais de três opções sintéticas, memorando de referência, script de verificação independente e contraexemplos
    license: CC0-1.0
    version: 1.0.0
locale: pt
source_locale: zh-CN
source_revision: '31845b5'
translation_status: draft
translated_at: 2026-11-30
---

Esta página trata do problema de ler todas as opções, mas selecionar apenas evidências favoráveis na recomendação. Ao terminar, você conseguirá comparar três propostas sintéticas pelos mesmos critérios e elaborar um memorando de decisão com evidências contrárias, riscos e condições que alterariam a recomendação.

É necessário saber fornecer materiais locais ao Codex; leitura e conferência manual não exigem programação, mas os scripts de referência do pacote exigem Python 3.10+. O tempo indicado é uma estimativa editorial, não cronometrada com leitores.

![Evidências de três opções são colocadas na mesma balança, sem retirar os riscos da opção recomendada](/illustrations/pt/b-balanced-evidence.webp)

## Exemplo mínimo — a recomendação exige evidências contrárias

> Recomendo B sob condições: atende ao orçamento, prazo e exportação, e permite manutenção em rodízio; porém custa 1.200 yuans a mais que A, leva mais 3 dias, o preço de renovação é desconhecido e a exportação de anexos não foi testada. Não pagar antes de concluir a validação e confirmar o orçamento.

O objetivo não é soar firme, mas permitir que colegas perguntem “qual material sustenta isso e o que mudaria a decisão?”. Trata-se de um exercício sintético de opções de colaboração administrativa, não de aconselhamento de compra real.

## Materiais e critérios comuns de comparação

Diretório dos materiais: `examples/complete-workflows/creator/decision-memo-from-options/`. Entradas, textos e código são materiais sintéticos originais publicados sob CC0 1.0; [Baixar o pacote completo de exercícios v1.0.0 (ZIP)](/downloads/decision-memo-from-options/decision-memo-from-options-1.0.0.zip), ou consulte apenas o [README](/downloads/decision-memo-from-options/README.md).

| Material | Finalidade |
|---|---|
| `input/criteria.md` | Requisitos obrigatórios de orçamento, prazo e exportação; preferências de permissões e rodízio |
| `input/option-A.md` a `option-C.md` | Três opções, com identificadores estáveis como A-1 para cada evidência |
| `brief.md`, `prompts/` | Escopo da tarefa e prompts em três etapas |
| `solution/` | Matriz de referência, memorando, script de composição fixa e modelo |
| `validation/` | Conferências independentes de números/fontes, contraexemplo de viés, lista humana e registros |

Requisitos obrigatórios são condições que devem ser cumpridas: custo fixo no primeiro ano ≤2.400 yuans, implantação ≤7 dias e suporte a exportação CSV. Preferências são comodidades comparadas só depois dos requisitos: permissões por papel e manutenção em rodízio. Não invente uma “nota geral 98” sem fundamento nem apresente o custo fixo do primeiro ano como custo total de longo prazo.

## 1. Faça primeiro a matriz, sem recomendar de imediato

```text
Leia brief.md e todos os materiais de input/, sem consultar solution.
Faça primeiro matrix.csv: option,cost_cny,setup_days,csv_export,eligible,evidence.
Compare as três opções por custo fixo do primeiro ano, tempo de implantação e exportação CSV;
aplique os requisitos obrigatórios antes de comparar preferências.
Na coluna evidence, preserve os três identificadores de fonte de cada opção, separados por ponto e vírgula;
use yes/no em eligible.
Grave num novo my-output/, sem alterar input, solution ou validation.
Liste evidências favoráveis e contrárias para cada opção; marque o desconhecido como desconhecido,
sem inventar notas ou ganhos de eficiência.
```

| Opção | Custo fixo do primeiro ano | Tempo de implantação | Requisitos obrigatórios |
|---|---:|---:|---|
| A | 600 yuans | 2 dias | Atendidos |
| B | 1.800 yuans | 5 dias | Atendidos |
| C | 3.600 yuans | 10 dias | Custo e prazo não atendidos |

As três afirmam suportar exportação CSV, mas “suportar” não significa que a integridade dos anexos tenha sido testada. A referência deve indicar arquivo e identificador da evidência, por exemplo `input/option-B.md, B-3`; “segundo os materiais” não basta para rastreá-la.

## 2. Escreva recomendação, riscos e condições de suspensão juntos

Continue com `prompts/02-produce.md` do pacote: escreva `memo.md` com recomendação e condições, comparação dos prós e contras das três opções, escolhas, desconhecidos e próximos passos.

As permissões e a manutenção em rodízio de B atendem às preferências da equipe, mas isso não constitui um ganho de produtividade medido. O preço baixo e a implantação rápida de A não podem ser omitidos; as permissões detalhadas de C não compensam orçamento e prazo excedidos. Preservar vantagens reais das opções não escolhidas revela de que condições depende a recomendação.

A referência exige que o papel A teste a exportação de anexos até 2026-06-10 e que o papel B confirme a cotação de renovação antes da compra; não pagar antes disso. Se a exportação de B falhar, suspenda a recomendação, sem presumir que A resolve o problema; se o orçamento cair para 1.000 yuans, B deixa de atender ao requisito, e A também exige nova conferência das permissões necessárias.

O script de referência apenas organiza materiais fixos numa resposta de exemplo; não é um motor genérico de decisão. Com outros materiais, não reutilize automaticamente a recomendação de B.

## 3. Erro de convencimento e reformulação

**Contraexemplo planejado, não uma transcrição de modelo**, em `validation/failures/biased-memo.md`:

> Recomendo B. Permissões e rodízio mostram que é a melhor opção; A tem poucos recursos e C é cara. B certamente aumentará a eficiência; basta pagar diretamente.

O problema não é ter errado todos os números, mas excluir evidências contrárias e transformar desconhecidos em certezas. Mesmo com a tabela de comparação correta, esse texto continua inadequado.

Reformule: “Recomendo B sob condições, preservando as vantagens de preço e implantação de A, explicitando o preço de renovação e os riscos dos anexos de B, sem pagamento antes da validação.” Não basta acrescentar fontes num apêndice enquanto o corpo segue afirmando que B não tem riscos.

## 4. Conferência e recuperação de falhas

Execute no diretório dos materiais:

```sh
python3 validation/check.py --output my-output
```

O validador independente extrai preços e dias das fontes, reavalia os requisitos e verifica matriz, identificadores de fonte e condições necessárias. O teste negativo mantém a matriz correta, substitui o memorando pelo tendencioso e confirma a rejeição. **Ter todos os identificadores não garante imparcialidade semântica**; a verificação automática não substitui a leitura humana.

- [ ] Cada fato importante é rastreável aos três materiais, sem inventar benefícios ou custos de longo prazo.
- [ ] A opção recomendada mantém evidências contrárias; as descartadas mantêm suas vantagens.
- [ ] A diferença de custo é 1.800 − 600 = 1.200 yuans; a de prazo, 5 − 2 = 3 dias.
- [ ] Desconhecidos, responsáveis pela confirmação, prazos e condições de suspensão estão completos.
- [ ] Faça uma leitura inversa: se eu quisesse contestar B, o texto atual apresentaria fielmente as evidências?

Se os requisitos mudarem, preserve a matriz antiga e reavalie, em vez de mudar só a frase de recomendação. Se fontes conflitarem, liste os conflitos e suspenda uma recomendação definitiva; se a validação falhar, corrija somente `my-output/`, sem alterar fontes para adequá-las à conclusão. Continue em [verificar resultados](/pt/guide/quality/) ou volte aos [casos práticos](/pt/cases/).

<a id="verification"></a>

## Registro de execução e escopo

Em 2026-11-30, o autor executou a implementação de referência, `python3 validation/check.py` e `python3 validation/test_failures.py` em Darwin arm64 / Python 3.12.11, todos com saída 0. Saída da conferência independente:

```text
CHECK PASS: A/B eligible; C excluded; evidence IDs and conditions present
```

Os subcomandos de verificação ou execução das amostras de falha saíram com 1 conforme esperado; o script de testes confirmou a rejeição e saiu com 0. Comandos completos, saídas literais e códigos de saída estão no `validation/record.md` dos materiais. O SHA-256 das entradas está em `validation/input-manifest.json`.

Não houve build do site, tarefas num cliente real ou cronometragem com leitores; apresentação visual dos gráficos, julgamentos em linguagem natural e ilustrações aguardam aceitação humana. A aprovação do script cobre apenas os materiais fixos e a estrutura acordada deste exercício.

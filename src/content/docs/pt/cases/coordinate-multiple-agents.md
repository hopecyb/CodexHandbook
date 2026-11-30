---
caseCategory: team
directoryOrder: 115
contentType: case
casePreparation: repository
audiences: [developer]
level: intermediate
estimatedMinutes: 40
outputs: [code, tests, markdown]
title: Coordenar vários Agents — dividir e reunir o trabalho em três arquivos
description: Pratique limites de escrita por arquivo, aceitação individual, verificação de integração e recuperação de conflitos num projeto sintético de etiquetas.
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: O autor executou a amostra fixa — 4 falhas iniciais, 4 aprovações com a alteração de referência e 4 falhas após reverter o patch; o conflito de patches no mesmo arquivo foi rejeitado e a recuperação aprovou os 4 testes. A delegação paralela a modelos não foi testada.
  environment: macOS, Node.js v22.16.0, Python 3.12.11, Git 2.54.0; sem dependências de terceiros.
  evidence:
    - label: Ver código do exercício e registros de execução
      href: https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/multi-agent-split
assets:
  - path: /downloads/multi-agent-split/multi-agent-split-1.0.0.zip
    purpose: Projeto sintético com limites em três arquivos, modelo de divisão de tarefas, amostras de conflito e script de reversão
    license: CC0-1.0
    version: 1.0.0
locale: pt
source_locale: zh-CN
source_revision: '65444d2'
translation_status: draft
translated_at: 2026-11-30
---

Três executores dizerem “concluído” não significa que os resultados funcionem juntos. Neste projeto sintético de etiquetas, formado por três arquivos, pratique a divisão em alterações sem sobreposição e a reunião dos resultados com um único contrato de aceitação.

Ao terminar, você conseguirá elaborar uma tabela de divisão com limites por arquivo e comandos de aceitação, e tratar o conflito de dois Agents que alteram a mesma linha. Os 30–45 minutos são uma estimativa editorial; é necessário saber copiar arquivos e executar Node.js e Python. Uma pessoa pode simular as etapas em sequência, sem depender da delegação automática de um cliente específico.

![Peças em três pistas de trabalho independentes passam por verificações antes de chegar à mesma bancada de montagem](/illustrations/pt/a2-parallel-lanes.webp)

## Conclua primeiro uma tarefa mínima

[Baixar o pacote completo de exercícios v1.0.0 (ZIP)](/downloads/multi-agent-split/multi-agent-split-1.0.0.zip), ou obtenha os materiais completos no [diretório do exercício](https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/multi-agent-split), e execute os comandos Bash abaixo dentro dele. Se `work/` já existir, preserve os registros e use outra cópia do exercício, sem sobrescrever o trabalho existente.

```sh
test ! -e work && cp -R starter work
cp validation/*.test.mjs work/
node --test work/normalize.test.mjs
```

O último comando **deve falhar no estado inicial**. Peça primeiro a um executor para corrigir somente `work/normalize.mjs`; depois que o mesmo teste passar, pratique a divisão entre três pessoas. O resultado verde da referência não é evidência de conclusão do seu próprio trabalho.

## Tarefa completa — fixe a interface antes de trabalhar em paralelo

O projeto limpa `[' B ', 'a', 'b', ' ']` para obter `['b', 'a', 'b']`, conta, ordena e produz duas linhas: `a: 1` e `b: 2`. As repetições devem ser preservadas, senão a contagem perde uma ocorrência. A entrada limita-se a letras ASCII e espaços; não são tratados dados de produção.

Os materiais incluem `brief.md`, `starter/`, `prompts/`, `solution/`, `failures/` e `validation/`, todos sob CC0. Leiam juntos o brief e fixem a interface “array → objeto de contagens → string” antes de começar as alterações.

| Responsável | Único arquivo gravável | Comando de aceitação independente (raiz do exercício) | Resultado esperado |
|---|---|---|---|
| A | `work/normalize.mjs` | `node --test work/normalize.test.mjs` | Remover vazios, converter para minúsculas, preservar repetições; 1 aprovação |
| B | `work/summarize.mjs` | `node --test work/summarize.test.mjs` | Acumular ocorrências; 1 aprovação |
| C | `work/format.mjs` | `node --test work/format.test.mjs` | Ordenar e produzir a saída; 1 aprovação |
| Integrador | Receber as entregas acima arquivo por arquivo | `node --test work/*.test.mjs` | Os 3 testes de módulo e 1 de integração passam |

O modelo está em `prompts/split-template.md`. Ao adaptar para uma tarefa real, preencha a base comum, dependências somente de leitura, condições de bloqueio e aceitação; evite limites vagos como “responsável pelo backend”. O integrador copia os testes antecipadamente; nenhum dos três executores os edita.

### Subtarefa A — limpeza

```text
Leia brief.md e validation/normalize.test.mjs, sem consultar solution.
Altere somente work/normalize.mjs: remova espaços nas pontas, converta para minúsculas,
remova itens vazios e preserve repetições.
Mantenha a interface; leia os outros arquivos sem alterá-los. Não altere testes,
não adicione dependências nem faça commit ou push.
Execute node --test work/normalize.test.mjs.
Entregue o diff do arquivo, saída real, código de saída e itens não verificados;
em caso de conflito de limites, pare e informe.
```

### Subtarefa B — contagem

```text
Leia brief.md e validation/summarize.test.mjs, sem consultar solution.
Altere somente work/summarize.mjs: acumule etiquetas repetidas e retorne um objeto vazio para um array vazio.
Mantenha a interface; os demais arquivos são somente de leitura. Não altere testes,
não adicione dependências nem faça commit ou push.
Execute node --test work/summarize.test.mjs.
Entregue o diff do arquivo, saída real, código de saída e itens não verificados;
em caso de conflito de interface, pare e informe.
```

### Subtarefa C — formatação

```text
Leia brief.md e validation/format.test.mjs, sem consultar solution.
Altere somente work/format.mjs: produza tag: count em ordem ASCII crescente das etiquetas, unindo com quebras de linha.
Para objeto vazio, produza string vazia; mantenha a interface e os demais arquivos somente de leitura.
Não altere testes, não adicione dependências nem faça commit ou push.
Execute node --test work/format.test.mjs.
Entregue o diff do arquivo, saída real, código de saída e itens não verificados;
em caso de conflito de limites, pare e informe.
```

Os três prompts do pacote podem ser copiados separadamente. Se a interface precisar mudar, o integrador deve interromper as tarefas envolvidas, atualizar o contrato comum e delegar novamente, em vez de cada um adaptar uma interface diferente.

## Lista de verificação antes da integração

- [ ] Cada entrega parte do mesmo hash original e contém somente o próprio arquivo.
- [ ] As interfaces dos três módulos e a semântica das repetições não mudaram.
- [ ] Comandos, saídas reais e itens não verificados de cada entrega estão completos.
- [ ] A cópia de integração recebe arquivos individualmente, sem substituir diretórios inteiros e sobrescrever o trabalho alheio.
- [ ] Os 4 testes foram executados na cópia de integração; três aprovações isoladas não foram tratadas como uma conclusão conjunta.
- [ ] O diff foi lido manualmente, sem testes removidos ou alterados, dependências extras ou formatação alheia à tarefa.

## Amostra de falha — dois Agents alteram o mesmo arquivo

**Contraexemplo planejado, não uma conversa real com modelos.** `failures/agent-a.patch` preserva repetições; `agent-b.patch` acrescenta deduplicação na mesma linha. Ambos acreditam ter concluído a “limpeza”, mas B viola o contrato de contagem.

O script do autor aplicou A numa cópia temporária e verificou B com `git apply --check`, que saiu com código 1. B é aplicável à base original, demonstrando que a falha vem da mudança na base da entrega. A possibilidade de mesclar texto também não garante a correção da semântica de negócio.

Etapas de recuperação:

1. Suspenda a escrita no mesmo arquivo e preserve ambos os patches e a saída de falha.
2. Confirme no brief que as repetições devem ser mantidas e atribua exclusividade desse arquivo a A.
3. Numa nova cópia inicial, receba A e as entregas de contagem e formatação originalmente atribuídas a B/C; rejeite o patch de deduplicação.
4. Execute o teste de integração e confirme que a contagem de `b` continua em 2; registre a decisão antes de continuar a integração.

O prompt inadequado “otimizem juntos este diretório; quem terminar primeiro sobrescreve” pode virar: “cada pessoa tem um único arquivo gravável; conflitos na interface comum ficam com o integrador, sem sobrescritas por iniciativa própria”.

## Verificação e recuperação de falhas

Execute na raiz do exercício:

```sh
python3 validation/check.py
```

Resultado real: 4 falhas iniciais → 4 aprovações após a alteração → 4 falhas após rollback noutra cópia; verificação de conflito com saída 1 → 4 aprovações após recuperar a semântica escolhida. O próprio script sai com código 0 e termina com `result: PASS; starter hashes unchanged; rollback restored baseline`.

Os registros estão em `VERIFICATION.txt` e `validation/run-output.json`; os hashes originais, em `validation/input-manifest.json`. Esta é uma autoverificação da amostra fixa; não prova que três modelos trabalharam realmente em paralelo nem verifica seu `work/`. Sua entrega ainda precisa executar os testes de módulo e integração acima.

Se os testes unitários passarem e a integração falhar, confira a interface e a semântica das repetições; se a verificação do patch falhar, confira a base comum, sem forçar a aplicação; se os testes não forem encontrados, confira diretório atual e caminhos de cópia. Preserve o trabalho existente e recupere numa nova cópia, sem alterar testes para eliminar falhas.

Para conceitos e pontos de delegação, leia o [guia de Subagents](/pt/guide/agent-work/subagents/); para transformar a divisão num processo duradouro, leia o [fluxo de colaboração entre vários Agents](/pt/cases/workflows/multi-agent-coordination/). Esta página cobre somente a entrega e a aceitação deste exercício.

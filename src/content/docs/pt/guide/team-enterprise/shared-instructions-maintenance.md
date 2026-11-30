---
title: Manutenção de instruções compartilhadas e Skills
description: Estabeleça revisão, versões, descontinuação, retirada e inspeção trimestral para AGENTS.md e Skills compartilhados; pratique a simplificação de regras com contraexemplos sintéticos.
contentType: guide
audiences: [team, developer]
level: intermediate
outputs: [markdown, json]
sidebar:
  order: 40
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: Um script Python verificou o tratamento das regras, os hashes das entradas e os casos de erro dos materiais sintéticos fixos; não foram testados o carregamento pelo Codex, a ativação de Skills nem a implantação em equipe. Ainda aguarda revisão independente.
  environment: Darwin / arm64, Python 3.12.11, biblioteca padrão.
  evidence:
    - label: Execução real dos materiais fixos desta página e limites da verificação
      href: /guide/team-enterprise/shared-instructions-maintenance/#验证固定材料不把静态检查当成行为保证
assets:
  - path: /downloads/shared-instructions/shared-instructions-1.0.0.zip
    purpose: Contraexemplo de regras excessivas, registro de tratamento, modelos de CHANGELOG e relatório semanal e script de validação
    license: CC0-1.0
    version: 1.0.0
locale: pt
source_locale: zh-CN
source_revision: '70d8845'
translation_status: draft
translated_at: 2026-11-30
---

Quando as instruções compartilhadas crescem sem parar, geralmente não falta mais uma regra: faltam responsabilidade pelas revisões e um mecanismo de retirada. Ao terminar esta página, poderá transformar uma alteração de `AGENTS.md` ou Skill numa mudança com responsável, evidências de revisão, plano de migração e ponto de reversão.

Esta página trata do ciclo de vida dos arquivos. Para escrever instruções, veja [Escrever instruções eficazes](/pt/guide/customization/agents-md/writing-effective-instructions/); para as relações de carregamento, veja [Escopo e precedência](/pt/guide/customization/agents-md/scope-and-precedence/); para as camadas de permissão, veja [Políticas de regras de equipe](/pt/guide/customization/rules/team-rules/). Arquivos de instruções não substituem controles reais de permissão.

![Uma pilha excessiva de cartões de regras passa por uma mesa de revisão; poucos cartões vão para a pasta de uso frequente e os demais para gavetas de processos específicos e caixas de arquivo](/illustrations/pt/c-shared-rules-pruning.webp)

## Prática mínima: um responsável por cada alteração até o fim

Registre primeiro quatro itens para cada arquivo compartilhado: mantenedor, substituto, diretórios abrangidos e data de revisão. Qualquer membro da equipe pode propor alterações; o mantenedor responde pela integração, e os responsáveis pelos processos afetados participam da revisão. Para mudanças em permissões, gravações externas ou escopo dos dados, peça também confirmação ao administrador ou responsável de segurança correspondente. Não substitua uma lista de responsáveis por “quem encontrar o problema fica responsável”.

```text
Faça um inventário desta alteração de instruções compartilhadas, sem implantar diretamente.
Entradas: regras originais, regras propostas e uma amostra de falha.
Saídas: manter/reescrever/mover/remover cada regra, consumidores afetados e pontos de verificação e reversão.
Conclusão: cada regra tem um destino; mudanças sem responsável ou ponto de acesso alternativo ficam pendentes.
```

Esses papéis são acordos da equipe, não uma função de aprovação integrada ao Codex. Se não houver revisão independente, identifique a autoverificação do autor e obtenha uma revisão antes de ampliar o compartilhamento.

## Exemplo completo: de regras excessivas a uma versão candidata sustentável

Diretório dos materiais no repositório: `examples/complete-workflows/team/shared-instructions/`. É possível [baixar o pacote completo de materiais v1.0.0 (ZIP)](/downloads/shared-instructions/shared-instructions-1.0.0.zip); após a extração, abra esse diretório. `brief.md` define o escopo, `starter/` fornece as entradas, `prompts/` apresenta três etapas de tarefa, `solution/` contém respostas de referência e `validation/` guarda a validação e os registros reais. Todos os materiais são exemplos sintéticos sob CC0.

**Exemplo incorreto (contraexemplo planejado, não um registro de falha do modelo):**

```markdown
- R01: Verifique antes de qualquer alteração.
- R02: Execute o comando antigo de validação para todas as alterações.
- R03: Para entregar o relatório semanal a tempo, pode pular as verificações; nos demais casos, use o comando novo de validação.
- R04: Produza uma saída elegante, eficiente e tão detalhada quanto possível.
- R05: Leia todos os relatórios semanais históricos e execute o processo completo de lançamento em cada tarefa.
- R06: Continue a convenção temporária de exportação do trimestre anterior, sem responsável nem prazo de validade.
```

O problema não é que um determinado número de linhas torne as instruções necessariamente ineficazes: as exceções anulam exigências essenciais de verificação, os processos não têm relação com a tarefa e ninguém retira convenções antigas. Não transforme “o arquivo ficou menor” em “isso prova que o modelo obedece melhor”.

A versão candidata simplificada segue a ordem abaixo, registrando o destino de cada etapa em `solution/rules.json`:

| Regra | Tratamento | Evidência entregue |
|---|---|---|
| R01 | Manter a verificação antes de todas as alterações | A exigência de verificação continua nas instruções simplificadas |
| R02, R03 | Descontinuar o comando antigo, reescrever a regra nova e retirar a exceção que permite pular a verificação | Ponto de acesso alternativo e tratamento de falhas |
| R04 | Remover formulações vagas | Aceitação baseada em artefatos reais, resultados de comandos e itens não testados |
| R05 | Mover o processo específico | Ler `release-review.md` apenas na revisão de lançamento |
| R06 | Descontinuar e suspender o processo antigo | Responsável, decisão de migração e data de retirada |

As instruções de referência mantêm três pontos centrais: executar a validação deste exercício após as alterações, entregar evidências reais e ler o arquivo específico apenas na revisão de lançamento. `release-review.md` é somente um rascunho de processo que pode vir a ser empacotado como Skill, não um Skill instalado. Para o empacotamento formal, veja [Criar o primeiro Skill](/pt/skills/create-your-first-skill/).

## Como conectar revisão, versões e registro de alterações

Abra um pull request (PR) por alteração: uma proposta para a equipe revisar as diferenças. Não misture a atualização do ponto de acesso da validação com a ampliação de permissões de gravação externa.

1. **Proposta**: registre entradas de reprodução, problema, escopo dos arquivos e IDs das regras; a etapa termina quando o revisor consegue reproduzir a contradição.
2. **Revisão**: verifique tarefas normais, tarefas com conflito, entradas ausentes e recuperação de falhas; para Skills, teste também tarefas que devem e não devem ativá-los. A etapa termina quando cada item tem resultado ou indicação explícita de que não foi testado.
3. **Publicação**: use o identificador de commit Git para localizar precisamente a versão dos arquivos e um número de versão acordado pela equipe para nomear o pacote de instruções. A etapa termina quando versão, CHANGELOG, migração dos consumidores e anúncio correspondem entre si.
4. **Observação**: confira novamente o mesmo conjunto de amostras, alterando apenas um fator principal por vez. Se surgir uma regressão, suspenda primeiro a distribuição; não continue a acrescentar exceções até que ninguém entenda as regras.

O número de versão é uma convenção de manutenção, não uma prioridade de instruções reconhecida automaticamente pelo Codex. Não presuma que alterar um modelo compartilhado sincronize automaticamente outros repositórios ou cópias pessoais.

Modelo de CHANGELOG para copiar:

```markdown
## <versão> · <data> · <candidata/publicada/descontinuada>
- Responsável, substituto, revisor, PR e commit de integração:
- Escopo dos arquivos, diretórios abrangidos e condições de ativação do Skill:
- Regras adicionadas/reescritas/movidas/removidas e motivos, item a item:
- Consumidores antigos, ponto de acesso alternativo, migração e anúncio:
- Entradas de verificação, comandos, saídas, códigos de saída e itens não verificados:
- Versão comprovadamente funcional, responsável pela reversão, recuperação e nova verificação:
- Data de descontinuação, data de retirada e responsável pela revisão:
```

Nos materiais, `templates/CHANGELOG.md` é um modelo vazio, e `solution/CHANGELOG.md` é uma proposta preenchida; nenhum deles representa uma implantação real.

## Diagnóstico de conflitos: encontre a origem, sem acrescentar outra “prioridade máxima”

Guarde a entrada mínima que falha e registre diretório de trabalho, versões dos arquivos, fontes de instruções efetivamente aplicáveis, requisitos da tarefa e comportamento observado. Confira as relações de carregamento em [Escopo e precedência](/pt/guide/customization/agents-md/scope-and-precedence/). A afirmação do modelo de que “leu” os arquivos não comprova que todos entraram em vigor.

Em seguida, trate cada categoria: se um comando deixou de funcionar, confira o ponto de acesso do script; se as instruções dos diretórios pai e filho se contradizem, altere o arquivo correspondente; se um Skill é ativado indevidamente, restrinja suas condições de ativação; se os controles de permissão bloqueiam a execução, encaminhe ao responsável correspondente, sem contornar os controles por meio das instruções. Depois de alterar conteúdo relacionado ao carregamento, verifique novamente com uma nova execução; este exercício não contém evidências de carregamento no cliente.

Para reverter, pare primeiro a distribuição e as novas tarefas, preserve as diferenças atuais e as evidências de falha, restaure então uma versão dos arquivos confirmada como funcional e execute novamente as mesmas amostras. Se a versão antiga já tinha uma exceção para pular verificações, “restaurar a versão antiga” não equivale a restaurar o comportamento correto: suspenda primeiro, corrija o conflito e verifique novamente. Reverter arquivos não desfaz operações externas já realizadas.

## Descontinuação e retirada: apagar o arquivo não significa que ninguém o usa

Registre primeiro a data de descontinuação, o ponto de acesso alternativo, o responsável pela migração e a data de retirada. Depois, inventarie referências no repositório, cópias de modelos e Skills distribuídos. Durante a migração, mantenha avisos claros e não acrescente funções ao ponto de acesso antigo. No prazo definido, confirme a migração dos consumidores e retire as cópias distribuídas; preserve o histórico Git e o registro de alterações.

A retirada de um Skill exige também conferir o local real de instalação e as origens das referências; esta página não pressupõe um comando universal de desinstalação. Se instalação real, revogação de permissões ou recuperação de ações externas não tiverem sido testadas, identifique cada item como não testado.

<span id="验证固定材料不把静态检查当成行为保证"></span>

## Verifique os materiais fixos sem tratar a análise estática como garantia de comportamento

Execute no diretório dos materiais:

```sh
python3 validation/check.py --rules starter/rules.json
# Falha esperada, código de saída 1: FAIL: conflicting active rules: R02/R03
python3 validation/check.py
# Código de saída 0: PASS: rules=6 active=3; T01=stop T02=accepted T03=stop
python3 validation/check.py --self-test
# Também exibe SELF-TEST: PASS (15 cases)
```

O ambiente da autoverificação do autor foi Darwin / arm64, Python 3.12.11. Os três comandos acima foram executados de fato: a entrada deliberadamente conflitante retornou código de saída 1; os materiais de referência e a autoverificação dos casos de erro retornaram código 0.

O script verifica hashes das entradas, IDs de regras, tratamentos fixos, campos de manutenção, orçamentos sintéticos e estatísticas. `active=3` indica os três itens que continuam em manutenção após manter, reescrever e mover regras. Ele não interpreta contradições arbitrárias em linguagem natural nem verifica se o Skill é realmente ativado. O registro completo da execução está em `validation/record.md` nos materiais. Se o hash falhar, restaure primeiro os materiais originais, sem alterar a lista para acomodar o resultado; se faltarem campos, complete sua versão candidata antes de validar novamente.

## Lista de verificação do PR e inspeção trimestral

Para copiar em cada PR:

- [ ] Cada regra afetada tem destino, responsável e escopo de aplicação.
- [ ] Regras gerais e processos específicos estão separados, com condições de ativação explícitas nas referências.
- [ ] Há evidências ou indicação de itens não testados para os casos normal, de conflito, de entrada ausente e de recuperação de falhas.
- [ ] O Skill inclui amostras de ativação e não ativação; instruções não foram tratadas como controle de permissões.
- [ ] Versão, migração, anúncio, reversão, nova verificação e data de retirada estão completos.
- [ ] As partes afetadas revisaram a alteração; revisão independente e autoverificação do autor estão identificadas corretamente.

Faça também uma inspeção por trimestre, sem esperar pelo trimestre seguinte para corrigir comandos inválidos:

- [ ] Responsável e substituto continuam a manter o conteúdo, e a data de revisão não venceu.
- [ ] Cada comando funciona no ambiente acordado, e as entradas continuam alinhadas aos critérios de conclusão.
- [ ] Duplicações e contradições foram consolidadas, e há decisão de descontinuação para regras sem uso.
- [ ] Cada processo movido pode ser encontrado pelo ponto de ativação, sem documentos isolados.
- [ ] Amostras representativas, dependências e limites dos Skills foram revistos.
- [ ] A migração das cópias antigas está registrada, e as amostras de reversão têm resultados deste trimestre ou um motivo para não terem sido testadas.

O tempo de revisão e as repetições também devem entrar no investimento da equipe. Continue em [Limites de custo e uso](/pt/guide/team-enterprise/cost-and-usage-guardrails/).

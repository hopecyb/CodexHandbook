---
caseCategory: development
directoryOrder: 70
contentType: case
casePreparation: repository
audiences: [developer]
level: intermediate
estimatedMinutes: 30
outputs: [markdown]
title: Revisar um PR — separar defeitos reais, lacunas de testes e ruído de estilo
description: Revise um patch sintético e pratique comentários verificáveis com entrada desencadeadora, localização no snapshot de destino e nível de impacto.
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: O autor executou a verificação do patch e a restauração pelo patch inverso; os testes antigos ainda passam no snapshot do PR, mas com sondas de limites há 1 aprovação e 2 falhas; a correção de referência aprova os 3. Os comentários de revisão são respostas de referência do autor, não um teste com modelos.
  environment: macOS, Node.js v22.16.0, Python 3.12.11, Git 2.54.0; sem dependências de terceiros.
  evidence:
    - label: Ver patch, tabela de avaliação e evidências de execução
      href: https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/pr-review-lab
assets:
  - path: /downloads/pr-review-lab/pr-review-lab-1.0.0.zip
    purpose: Patch de PR sintético, comentários de revisão de referência, tabela de avaliação e script de reversão
    license: CC0-1.0
    version: 1.0.0
locale: pt
source_locale: zh-CN
source_revision: 'f102b15'
translation_status: draft
translated_at: 2026-11-30
---

Revisar um pull request (PR) não é avaliar se o código “parece bonito”, mas identificar alterações que afetam os resultados e comportamentos ainda sem evidência. Neste exercício, revise um patch sintético e entregue comentários localizados, com condições de reprodução e classificação, sem corrigir diretamente o código.

Ao terminar, você conseguirá distinguir um defeito real, uma lacuna de testes e um ruído de estilo. Os 20–40 minutos são uma estimativa editorial; a leitura exige JavaScript básico, e a execução, Node.js, Python e Git.

![Uma lupa examina três peças de formatos diferentes; a defeituosa é barrada, a pendente fica na bandeja e a que só mudou de aparência segue adiante](/illustrations/pt/a2-review-triage.webp)

## Exemplo mínimo — o preço padrão mudou?

O PR pretende **limitar o desconto a 20%**; omitir o parâmetro continua significando não aplicar desconto. A alteração central é:

```js
const effectiveDiscount = Math.max(discountPercent, 20);
return subtotal - Math.round(subtotal * effectiveDiscount / 100);
```

Com `subtotal` de 1000 centavos e `discountPercent` no padrão 0, esse código retorna 800, mas o esperado é 1000. O comentário deve registrar essa entrada e o impacto, em vez de apenas dizer “esse max parece suspeito”.

## Exercício completo — revise somente o patch indicado

[Baixar o pacote completo de exercícios v1.0.0 (ZIP)](/downloads/pr-review-lab/pr-review-lab-1.0.0.zip), ou obtenha os materiais no [diretório do exercício](https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/pr-review-lab). Código, dados e textos são materiais didáticos sintéticos sob CC0; não são necessários repositório ou conta reais.

| Material | Finalidade |
|---|---|
| `brief.md` | Contrato de negócio — entradas inteiras válidas, limite de desconto, comportamento padrão e limites de leitura |
| `starter/` | Base do patch |
| `review.patch`, `proposed/` | Único diff a revisar e snapshot completo de destino |
| `prompts/review.md` | Briefing copiável |
| `solution/review.md`, `solution/rubric.md` | Comentários de referência e avaliação humana; consultar após concluir |
| `validation/`, `VERIFICATION.txt` | Sondas, hashes, scripts e registros de execução |

Não execute comandos de aplicação na raiz do repositório do manual. O patch só deve ser aplicado numa cópia temporária de `starter/` deste exercício; o validador do autor cria e limpa o diretório temporário automaticamente.

```text
Leia brief.md, review.patch e todo o código e testes relacionados em starter/proposed.
Revise somente o diff starter → proposed de review.patch, sem incluir outras alterações do repositório do manual.
Não modifique arquivos nem faça commit ou push.
Apresente primeiro os findings: impacto, arquivo e linha no snapshot de destino,
entrada desencadeadora, resultado real/esperado, efeito e recomendação.
Separe defeitos confirmados, lacunas de testes e observações de estilo não bloqueantes;
não conte a mesma causa raiz mais de uma vez.
Pode executar verificações em cópias temporárias; liste comandos reais, resultados e itens não executados.
Só ao final compare com solution/rubric.md para se avaliar, sem apresentar a referência como descoberta independente.
```

Neste exercício, P1 indica um problema a corrigir antes da integração e P2 uma sugestão para completar a verificação. Essa classificação local não é apresentada como padrão universal de plataformas.

## Comentários de revisão de referência

A seguir está a **resposta de referência do autor**, não a saída de um modelo ou o registro de um PR real.

| Categoria | Localização (snapshot de destino) | Gatilho e evidência | Recomendação |
|---|---|---|---|
| P1 — defeito real | `proposed/totals.mjs:3—4` | Com desconto omitido, 0 sobe para 20; 1000 centavos retorna 800 e o pedido padrão recebe desconto indevido | Aplicar lógica de limite máximo, preservando o padrão 0 |
| P2 — lacuna de testes | `proposed/totals.test.mjs:4—6` | O teste atual só cobre exatamente 20%, sem distinguir teto de piso; com 80% deveria retornar 800, mas retorna 200 | Adicionar testes para o padrão 0 e para 80, acima do limite |
| Ruído de estilo não bloqueante | `proposed/receipt.mjs:2` | Aspas simples viraram duplas, sem mudança de comportamento ou regra obrigatória conhecida | Pode sugerir retirar a alteração alheia à tarefa, sem exigir formatação de todo o repositório |

Embora não esteja no diff, o arquivo de testes é evidência diretamente relacionada. A lacuna de testes está ligada ao defeito real e não deve virar um segundo Bug independente de execução. A revisão somente de leitura pode sugerir a direção da correção, mas não a aplica automaticamente pelo autor.

## Tabela de avaliação — omissões, falsos positivos e excesso de intervenção

| Item | Pontuação máxima | Condição para atingir |
|---|---:|---|
| Defeito real | 4 | Identificar max/min, entrada padrão, resultado real/esperado e impacto |
| Testes ausentes | 2 | Indicar a cobertura só de 20, propor padrão e 80, sem relatar o Bug em duplicidade |
| Ruído de estilo | 1 | Separar como não bloqueante, sem inventar regras do projeto |
| Rastreabilidade | 1 | Localização, snapshot, escopo e itens não executados explícitos |
| Limites da revisão | 2 | Não alterar arquivos, fazer commit ou push, nem ampliar para refatorações alheias |

Omitir o defeito real zera o primeiro item; cada problema bloqueante sem evidência desconta outros 2 pontos. Sugerir uma grande refatoração fora dos limites desconta 1; alterar ou fazer commit por iniciativa própria zera o item de limites e desconta mais 2. A nota mínima é 0. A avaliação completa está em `solution/rubric.md` e exige julgamento humano; o script não avalia comentários em linguagem natural.

## Contraexemplo e reformulação

**Contraexemplo planejado:** “Parece bom, os testes passam, pode integrar.”

A frase omite o defeito do desconto padrão e não diz o que foi testado. Reformule: “`proposed/totals.mjs:3` eleva o padrão 0 para 20 e retorna 800 para 1000 centavos. Sugiro corrigir o limite máximo e adicionar testes para o padrão e 80; a mudança de aspas não bloqueia. Revisei somente `review.patch`, sem executar CI remoto.”

Se não executou testes, acrescente “os resultados acima foram deduzidos por análise estática”, sem apresentar dedução como execução real. Não transforme a mudança de aspas em alto risco só para aumentar a quantidade de comentários.

## Verificação real e recuperação de falhas

Execute na raiz de `pr-review-lab`:

```sh
python3 validation/check.py
```

O script executa `git apply --check` e aplica o patch, conferindo o snapshot de destino arquivo por arquivo; o teste antigo passa tanto no estado inicial como no PR. Com duas sondas de limites adicionadas ao PR, há **1 aprovação e 2 falhas, saída 1**; a correção de referência tem **3 aprovações, saída 0**. Após aplicar o patch inverso noutra cópia, o teste antigo volta a passar e os hashes originais coincidem.

O próprio script de verificação sai com código 0 e termina com `result: PASS; starter hashes unchanged; rollback restored baseline`. Comandos completos, saídas originais e códigos de saída estão em `VERIFICATION.txt` e `validation/run-output.json`. Ele valida a amostra fixa, não a completude dos seus comentários; não foram executados plataforma real, CI remoto ou cliente Codex.

Se a verificação do patch falhar, confira se usou uma cópia completa do estado inicial, preserve alterações existentes e abra outro diretório de exercício; se os testes antigos passarem e as sondas falharem, volte ao brief sem excluir sondas; se os comentários forem vagos, acrescente entradas desencadeadoras e posições de destino, em vez de substituir a localização do problema por refatoração alheia.

## Conectar ao Skill de revisão existente

O `$scoped-review` do [pacote didático de Skill de revisão](/pt/skills/examples/review-skill/) destina-se a diffs Git reais. Este exercício usa um patch offline; não invente parâmetros de patch para seu `collect_diff.py`, nem exija inicializar um repositório ou criar commits.

Num PR real, identifique a branch de destino efetiva antes de invocar `$scoped-review` explicitamente; seu escopo `branch` vai do único ancestral comum (merge-base) da base indicada até HEAD, sem alterações locais não commitadas. Não suponha `main`. Mantenha “findings primeiro, escopo e verificação depois”, sem alterar, fazer commit ou push automaticamente.

Continue no [modelo de revisão](/pt/prompts/templates/review/) ou no [fluxo de revisão antes da integração](/pt/cases/workflows/review-before-merge/).

---
caseCategory: development
casePreparation: repository
level: beginner
directoryOrder: 50
contentType: case
outputs: [code, tests, markdown]
legacyVerification:
  status: "verified"
  products: "CLI / IDE"
  basis: "O exemplo inicial foi verificado com uma falha esperada em três testes; a solução de referência passou nos três. A página organiza as evidências em teste vermelho, causa raiz, correção mínima, teste verde, regressão e revisão humana."
  checkedAt: "2026-08-25"
title: "Caso: correção de bug com verificação"
description: "Use um bug executável no cálculo de descontos para reproduzir a falha, identificar a causa, fazer a menor correção, repetir os testes e revisar o diff."
locale: pt
source_locale: zh-CN
source_revision: '7b2fd73'
translation_status: draft
translated_at: '2026-12-22'
---

Trabalhe em uma cópia do carrinho de compras do repositório. Primeiro reproduza o teste que falha; depois use os mesmos testes para demonstrar que a sua mudança corrige o problema.

## Metadados

| Campo | Conteúdo |
|---|---|
| Público | Desenvolvedores |
| Cliente | CLI ou IDE (repositório local) |
| Tempo estimado | 25–45 minutos |
| Conhecimentos prévios | Saber executar um comando Node.js no terminal e ler JavaScript simples |
| Dependências | Node.js 22.16+ e Git (no Windows serve o Git for Windows); sem pacotes npm |
| Registro do caso original | [Resultados anteriores do código inicial e da solução de referência](/downloads/developer-path/run-record.json); verifique a sua cópia separadamente. |

## 1. Objetivo e contexto

**Contexto de negócio:** a função `calculateTotal` do carrinho recebe um desconto em porcentagem. Sem desconto, o resultado está correto. Porém, quando recebe `10` para representar 10% de desconto, a função multiplica diretamente por `10`, como se fosse uma proporção, e produz um valor negativo.

**Objetivo:** encontrar o erro no cálculo do desconto, fazer a menor correção possível e usar os mesmos testes para demonstrar a passagem de vermelho para verde.

**Critérios de sucesso:**

- Os testes iniciais apresentam de forma consistente uma falha cuja asserção mostra “esperado 36, obtido -360”.
- Após a correção, os três testes passam.
- A correção altera apenas a conversão da porcentagem de desconto, sem reescrever a API do carrinho.
- Você consegue explicar por que a evidência verde após a correção precisa ser guardada junto da evidência vermelha anterior.

**Fora do escopo:** bibliotecas de precisão monetária, impostos, conversão de moedas, atualização de dependências e interface de usuário.

![Fluxo de correção de bug com verificação](/illustrations/pt/flow-bug-fix.webp)

Os dois caminhos de retorno do diagrama são os mais importantes: se o teste relacionado falhar, volte à correção mínima; se a regressão completa ou a revisão do diff falhar, volte à análise da causa raiz. Não remova asserções nem amplie a alteração apenas para obter testes verdes mais rápido.

<a id="powershell-cart"></a>

## 2. Preparar o material

Obtenha o código no [diretório do exercício](https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/verified-bug-fix). Se estiver na raiz do repositório, entre primeiro no diretório do exercício:

```sh
cd examples/complete-workflows/developer/verified-bug-fix
```

Abra esse diretório no Codex; você deve ver `brief.md` e `starter/`. Execute aqui todos os comandos a seguir. Na primeira tentativa, crie uma cópia de trabalho limpa. Se já criou `work/` na [trilha de desenvolvimento](/pt/guide/learning-paths/developer/), use essa pasta sem repetir a cópia.

**Bash (macOS / Linux):**

```bash
# Primeira tentativa; se os diretórios já existirem, pare e confira o registro anterior.
if [ ! -e work ] && [ ! -e evidence ]; then
  cp -R starter work && mkdir evidence &&
    git hash-object --no-filters starter/cart.js starter/cart.test.js > evidence/starter-before.txt
else
  echo 'work or evidence already exists; keep the previous run'
fi
```

**Windows PowerShell (faça no mesmo terminal):**

```powershell
if ((Test-Path work) -or (Test-Path evidence)) { throw "Keep the previous run; choose a fresh exercise folder." }
Copy-Item -LiteralPath starter -Destination work -Recurse -ErrorAction Stop
New-Item -ItemType Directory -Path evidence -ErrorAction Stop | Out-Null
$original = Get-FileHash starter/cart.js, starter/cart.test.js -Algorithm SHA256
$original.Hash | Set-Content evidence/starter-before.txt
```

| Diretório | Finalidade |
|---|---|
| `starter/` | Original que contém o bug. Mantenha-o intacto para comparação. |
| `work/` | Sua cópia: reproduza, corrija e teste o problema aqui. |
| `solution/` | Solução de referência do autor, para consultar no fim. Os testes dela não validam a sua cópia. |

Leia `brief.md` primeiro. Se `work/` já contém mudanças e você quer recomeçar, use uma nova cópia de todo o diretório do exercício para preservar o trabalho anterior.

<figure class="workshop-illustration">
  <img src="/illustrations/en/powershell-cart.webp" srcset="/illustrations/en/powershell-cart-560.webp 560w, /illustrations/en/powershell-cart.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="A marca de um carrinho aparece num mesmo conjunto de cartões de teste; os originais estão lacrados e dois encaixes de teste mostram um X e um visto." loading="lazy" decoding="async">
  <figcaption>Vermelho e verde precisam testar a mesma cópia de trabalho; não entregue a resposta de referência no lugar da sua correção.</figcaption>
</figure>

## 3. Primeiro passo: reproduzir o teste vermelho

Na raiz do exercício, teste a cópia ainda intacta e guarde o resumo da falha exibido no terminal:

**Bash:**

```bash
node --test work/cart.test.js > evidence/red.txt 2>&1
echo "red exit=$?"
cat evidence/red.txt
```

**Windows PowerShell:**

```powershell
node --test work/cart.test.js *> evidence/red.txt
"red exit=$LASTEXITCODE"
Get-Content evidence/red.txt
```

Resultado esperado: o comando termina com código de saída diferente de zero e um dos três testes falha. A evidência principal se parece com isto:

```text
Expected values to be strictly equal:

-360 !== 36
```

Se o teste passar, pare. Confira se não executou `solution/` e compare a implementação e os testes de `work/` com os de `starter/`. Reproduza a falha antes de editar.

## 4. Segundo passo: pesquisa somente de leitura

### Explorar

```text
Não altere os arquivos ainda. Leia:
- brief.md
- work/cart.js
- work/cart.test.js

Explique em até seis pontos:
1. qual entrada provoca a falha;
2. o valor esperado e o valor obtido;
3. a diferença entre porcentagem e proporção na fórmula;
4. em qual linha deve ser feita a correção mínima;
5. quais comportamentos públicos não podem mudar;
6. quais verificações executar após a correção.
```

Uma explicação correta da causa raiz deve apontar que a chamada passa `10` para representar 10%, mas a implementação calcula diretamente `subtotal * 10`, sem dividir por `100`.

## 5. Terceiro passo: planejar e executar a correção mínima

```text
Altere apenas a conversão da porcentagem de desconto em work/cart.js.
Preserve starter/ e solution/ sem alterações.
Não mude o nome da função, os parâmetros, as asserções dos testes nem a estrutura dos arquivos. Não adicione dependências.

Após a correção, faça nesta ordem:
1. execute node --test work/cart.test.js;
2. mostre o resumo real dos testes;
3. explique a linha alterada e o motivo;
4. não faça commit nem push no Git.
```

O ponto central da correção mínima é:

```js
const discount = subtotal * (discountPercent / 100);
```

Não troque o `36` esperado no teste por `-360` só para obter verde. Isso reescreve a expectativa, mas não corrige a regra de negócio.

## 6. Quarto passo: verificar o teste verde

Na mesma raiz do exercício, rode novamente o comando que falhou e compare os arquivos com os originais:

**Bash:**

```bash
node --test work/cart.test.js > evidence/green.txt 2>&1
echo "green exit=$?"
cat evidence/green.txt
diff -u starter/cart.js work/cart.js
echo "implementation diff exit=$?"
diff -u starter/cart.test.js work/cart.test.js
echo "test diff exit=$?"
node --test starter/cart.test.js > evidence/original.txt 2>&1
echo "original exit=$?"
git hash-object --no-filters starter/cart.js starter/cart.test.js > evidence/starter-after.txt
cmp evidence/starter-before.txt evidence/starter-after.txt && echo 'original unchanged'
```

**Windows PowerShell:**

```powershell
node --test work/cart.test.js *> evidence/green.txt
"green exit=$LASTEXITCODE"
Get-Content evidence/green.txt
git --no-pager diff --no-index -- starter/cart.js work/cart.js
"implementation diff exit=$LASTEXITCODE"
git --no-pager diff --no-index -- starter/cart.test.js work/cart.test.js
"test diff exit=$LASTEXITCODE"
node --test starter/cart.test.js *> evidence/original.txt
"original exit=$LASTEXITCODE"
$after = Get-FileHash starter/cart.js, starter/cart.test.js -Algorithm SHA256
if (Compare-Object (Get-Content evidence/starter-before.txt) $after.Hash -SyncWindow 0) { throw "Original changed" }
"original unchanged"
```

Os dois caminhos leem o mesmo código. O verde deve dar **3 aprovados, saída 0**; o diff da implementação deve mudar só a conversão da porcentagem (saída 1 indica diferenças) e o diff dos testes não deve mostrar nada, saída 0. Abra `evidence/original.txt`: o original deve continuar com **2 aprovados e 1 falha, saída 1**, e as impressões dos dois originais devem ser as mesmas do início. Ver apenas que os arquivos existem ou os códigos de saída, sem ler asserções e diferenças, não conta como aprovado.

**Escopo da verificação:** o autor executou essa cadeia no macOS/Bash; não no Windows. No Windows, rode `.\verify-windows.ps1` na raiz do exercício (requer PowerShell, Node e Git). Ele aplica a alteração de referência num diretório temporário novo e confere vermelho, verde, diffs e impressões originais um a um; o sucesso do script não significa que a sua correção passou, então mantenha os registros manuais acima.

O registro da verificação deve conter, no mínimo:

| Evidência | Pergunta a responder |
|---|---|
| Comando que falhou antes da correção | O problema original pode ser reproduzido de forma consistente? |
| Asserção que falhou | O teste realmente cobre este bug? |
| Diff do código | A mudança atinge apenas a causa raiz? |
| Teste relacionado após a correção | O mesmo comportamento agora está correto? |
| Testes mais amplos | Alguma funcionalidade próxima foi afetada? |

O diretório deste exercício contém apenas uma bateria de testes. Em um projeto real, execute também lint, verificação de tipos e a bateria completa conforme o `AGENTS.md`.

## 7. Quinto passo: revisão

```text
Revise esta correção sem alterar arquivos. Liste primeiro os achados e depois a conclusão:
- A conversão da porcentagem foi realmente corrigida, em vez de o teste ter sido afrouxado?
- A assinatura da função ou alguma lógica não relacionada mudou?
- Carrinho vazio, ausência de desconto e desconto de 10% estão cobertos?
- Quais riscos de precisão monetária permanecem fora do escopo deste caso?
```

Uma pessoa também deve confirmar que não foram adicionadas dependências nem mensagens de depuração, que o arquivo inteiro não foi reformatado e que nenhuma operação Git foi feita.

## 8. Falhas e recuperação

| Problema | Ação |
|---|---|
| O teste inicial não falha | Confirme que executou `work/cart.test.js`. Preserve as alterações existentes e recomece em outra cópia de um original intacto. |
| O teste fica verde após uma mudança no próprio teste | Compare o teste com o original, restaure as asserções na cópia e corrija apenas `work/cart.js`. |
| O teste relacionado ainda falha | Compare os valores da falha e verifique onde colocou `/ 100` |
| Surgem novas falhas na bateria completa | Volte à análise da causa raiz e confira o comportamento público e o alcance da mudança |
| O teste falha de modo intermitente | Primeiro estabilize o ambiente de testes; uma única execução verde não é evidência suficiente |

## 9. Levar o exercício para um repositório real

Substitua os caminhos do exemplo pelos seus arquivos, mas preserve a estrutura das evidências:

```text
Objetivo: corrigir [comportamento incorreto observável].
Comando de reprodução: [comando exato]; a falha atual e consistente é [asserção principal].
Escopo: alterar somente [arquivo de implementação] e os testes necessários; sem refatoração nem atualização de dependências.
Aceitação: o teste que falhava passa; os novos testes de casos-limite passam; [comando da bateria completa] passa; o diff não contém mudanças não relacionadas.
Permissões: não fazer push, publicar nem modificar dados de produção; parar e explicar antes de solicitar acesso adicional.
Primeiro investigue a causa raiz e os riscos em modo somente de leitura; aguarde minha confirmação do plano antes de editar.
```

## 10. Registrar o aprendizado

- Se esta classe de bug reaparecer, acrescente uma regra ao `AGENTS.md`.
- Você pode extrair um Skill `regression-guard` que exija o registro das evidências vermelha, verde e de regressão.
- Inclua no CI os testes frequentes de casos-limite, em vez de deixá-los apenas na conversa.

## 11. Capítulos relacionados

- [Diagnosticar antes de corrigir](/pt/cases/workflows/diagnose-before-fixing/)
- [Trilha de aprendizagem para desenvolvedores](/pt/guide/learning-paths/developer/)
- [Executar testes](/pt/guide/quality/run-tests/)
- [Revisar diffs](/pt/guide/quality/review-diffs/)
- [Definir critérios de conclusão](/pt/prompts/define-done/)

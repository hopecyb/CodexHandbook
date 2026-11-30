---
caseCategory: development
directoryOrder: 60
contentType: case
title: 'Compreender um código-base: mapear o caminho principal de uma requisição com evidências'
description: Explore em modo somente de leitura um projeto Python sintético com 20 arquivos e valide o mapa da requisição à resposta usando arquivos e linhas, entradas e saídas e correções baseadas em contraexemplos.
audiences: [developer, beginner]
task: codebase-tour
casePreparation: repository
level: beginner
estimatedMinutes: 60
outputs: [markdown]
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: O projeto sintético com 20 arquivos, o mapa de referência, as 3 referências obrigatórias e 8 testes de requisição foram conferidos localmente; repositórios reais, implantação em rede e taxa de sucesso da compreensão do modelo não foram verificados.
  environment: Darwin / arm64, Python 3.12.11; simulação de requisições offline com a biblioteca padrão, sem dependências de terceiros.
  evidence:
    - label: Ver o registro de execução real desta página
      href: "#实际运行记录"
prev:
  link: /pt/cases/
  label: Escolher tarefa prática
next:
  link: /pt/cases/workflows/explore-plan-execute-verify/
  label: Explorar—Planejar—Executar—Verificar
assets:
  - path: /downloads/codebase-tour/codebase-tour-1.0.0.zip
    purpose: Projeto sintético com 20 arquivos, mapa de caminhos de referência, script de verificação de referências e contraexemplos
    license: CC0-1.0
    version: 1.0.0
locale: pt
source_locale: zh-CN
source_revision: '30b5b78'
translation_status: draft
translated_at: 2026-11-30
---

Ao assumir um projeto pela primeira vez, a árvore de diretórios mostra “quais arquivos existem”, mas não comprova “por quais arquivos passa uma requisição”. Nesta página, um pequeno projeto sintético com 20 arquivos serve para praticar a exploração somente de leitura e entregar um mapa do caminho principal da requisição à resposta. Assim, outras pessoas podem conferir o percurso no código, em vez de confiar numa descrição de arquitetura que apenas parece plausível.

O público-alvo são desenvolvedores que conseguem ler um pouco de Python, mas ainda não conhecem este projeto. A estimativa editorial é de 45–75 minutos, ainda sem cronometragem com leitores. Executar os comandos de referência exige Python 3.10+; não é necessário instalar dependências, conectar-se à rede nem compreender primeiro todos os arquivos.

![Uma lupa acompanha o percurso de uma pequena bola entre módulos conectados; os módulos sem conexão ao lado permanecem escuros](/illustrations/pt/a1-codebase-path.webp)

## Exemplo mínimo

Abra `examples/complete-workflows/developer/codebase-tour/starter/mini-service/` e execute nesse diretório:

```sh
printf '%s\n' '{"method":"GET","path":"/tasks","query":{"owner":"team-a"}}' | PYTHONDONTWRITEBYTECODE=1 python3 -m app
```

O comando simula uma requisição de consulta de tarefas. A entrada vem da entrada padrão, e a saída é uma linha JSON cujo corpo deve conter `T01` “检查灯塔” e `T04` “整理索引”; o status de negócio `status` é `200`, e o processo termina com código `0`. O comando não abre um navegador, não escuta numa porta nem inicia um serviço HTTP real.

`PYTHONDONTWRITEBYTECODE=1` evita que o Python grave cache de bytecode no projeto de entrada. Aqui, “somente de leitura” não significa apenas deixar as funções intactas: também exclui adicionar configurações, instalar dependências ou gerar arquivos temporários no projeto original. Grave seu mapa em `my-output/` no pacote do exercício, não em `starter/`.

A pergunta mínima deste exercício é: por que `team-a` recebe T01 e T04, mas não T02 e T03? Responder apenas “porque a camada de serviço faz o processamento” não basta para orientar uma alteração. Uma resposta adequada deve apontar a expressão de filtragem, a origem dos dados, quem faz a chamada e o local onde a saída é retornada.

## Materiais e entregáveis

[Ver o README dos materiais](https://github.com/hopecyb/CodexHandbook/blob/main/examples/complete-workflows/developer/codebase-tour/README.md). Também é possível [baixar o pacote completo de exercícios v1.0.0 (ZIP)](/downloads/codebase-tour/codebase-tour-1.0.0.zip). Todas as requisições, os títulos das tarefas e os módulos são sintéticos e didáticos; a licença está em `LICENSE.md` nos materiais.

```text
codebase-tour/
├── README.md、LICENSE.md、brief.md
├── starter/mini-service/       # Exatamente 20 arquivos de projeto
│   ├── app/                   # Entrada, rotas, handlers, negócio e acesso a dados
│   ├── data/tasks.json
│   ├── tests/test_flow.py
│   └── README.md
├── prompts/01-explore.md、02-map.md、03-verify.md、04-correct.md
├── solution/map.md、wrong-map.md
└── validation/check.py、anchors.json、input-manifest.json、record.md
```

`starter/mini-service/` delimita o repositório desconhecido; não trate `solution/` dos materiais didáticos como implementação do projeto. Conclua seu próprio mapa antes de ler a resposta de referência. Confirme o diretório atual ao executar comandos: os comandos internos do projeto diferem dos comandos de verificação na raiz do pacote.

Entregue `my-output/map.md` com o ponto de entrada, um caminho principal de cerca de sete etapas, arquivos e linhas, filtragem de dados, ramos de falha, caminhos secundários e questões não confirmadas. Os números de linha são relativos a `starter/mini-service/`, por exemplo, `app/router.py:10`. Não use referências de linha como enfeite: cada transição importante deve localizar uma chamada ou importação real.

## Exercício completo

### 1. Encontre o ponto de entrada pelo modo de execução, não pelo nome dos diretórios

Forneça `prompts/01-explore.md` ao Codex ou use este prompt curto:

```text
Leia apenas starter/mini-service, sem ler solution, e liste primeiro os 20 arquivos.
Encontre a entrada real a partir de python3 -m app no README e acompanhe a requisição fornecida até a resposta JSON.
Apresente primeiro a ordem de leitura e depois um caminho principal com no máximo 8 etapas; cada ligação de chamada deve incluir arquivo:linha e um trecho curto de código.
Se não encontrar uma chamada, marque-a como pendente de confirmação; não crie ligações com base nos nomes handler, memory ou audit.
Não altere o código-fonte, instale dependências nem inicie serviços de rede; escreva o mapa apenas em my-output.
```

Neste exemplo, a execução usa `python3 -m app`. O ponto de entrada do módulo, `app/__main__.py:1`, importa `cli.main`, e a linha 3 executa `raise SystemExit(main())`. Esse fato é mais relevante para decidir por onde começar a exploração do que “o projeto contém um arquivo chamado handler”.

Leia depois `app/cli.py`: ele lê JSON da entrada padrão, chama `parse_request`, depois `dispatch` e, por fim, serializa a resposta. Encontrar uma definição de função não confirma o caminho principal; é preciso voltar ao local da chamada para conferir argumentos e valores retornados. Caso contrário, o mapa pode incluir código antigo que apenas está no mesmo diretório.

Ler os diretórios ajuda a localizar arquivos, mas não é preciso resumir cada arquivo na primeira rodada. Restrinja a investigação à entrada fornecida, siga primeiro o percurso realmente executado e só depois acrescente os ramos de exceção. Isso reduz o risco de apresentar “componentes que poderão ser usados no futuro” como “componentes já executados agora”.

### 2. Entregue um mapa cujas ligações possam ser conferidas uma a uma

Continue com `prompts/02-map.md`:

```text
Escreva em my-output/map.md o caminho principal da requisição fornecida, sem alterar o projeto de entrada.
Cubra entrada, análise, despacho, validação de owner, filtragem de negócio, leitura dos dados, montagem da resposta e serialização.
Para cada ligação de chamada, registre arquivo:linha, trecho curto, entrada e saída; limite o caminho principal a 8 etapas.
Explique por que T01/T04 são mantidos e T02/T03 são excluídos, e descreva ao menos dois ramos de falha.
Separe fatos lidos, inferências e itens a confirmar; verifique se legacy_handler e audit são realmente chamados.
```

O caminho principal de referência tem sete etapas. A tabela abaixo não descreve responsabilidades de diretórios: sua estrutura são os pontos pelos quais esta requisição realmente passa:

| Etapa | Local da evidência | Como a entrada ou o estado muda |
|---|---|---|
| Entrada | `app/__main__.py:3` | Chama `main()`, que ao final retorna o código de saída do processo |
| Análise | `app/cli.py:11`、`app/http.py:12` | O texto JSON torna-se um objeto `Request` |
| Despacho | `app/cli.py:15`、`app/router.py:10` | Após validar caminho e método, entra em `list_tasks` |
| Validação de campos | `app/handlers/tasks.py:8`、`app/validation.py:5` | O owner da query fica limitado a dois valores conhecidos |
| Leitura dos dados | `app/services/task_service.py:5`、`app/repositories/memory.py:7` | Lê a lista de tarefas do JSON local indicado pela configuração |
| Filtragem e projeção | `app/services/task_service.py:6`、`:7` | Exclui outros owners e itens arquivados, ordena por ID e mantém apenas id/title |
| Saída | `app/responses.py:2`、`app/cli.py:16` | Um dicionário reúne status e corpo, depois é serializado na saída padrão |

Diferencie especialmente os dois níveis de retorno: `responses.response` retorna um dicionário Python, e só `cli.main` o converte numa string JSON. Descrever “retorna um dicionário” como “já enviou uma resposta pela rede” exagera o que este exemplo realmente implementa.

O mapa completo de referência, `solution/map.md`, acrescenta trechos de chamadas e suas origens a cada etapa. O objetivo não é copiá-lo palavra por palavra, mas mostrar a densidade de evidências esperada: outra pessoa deve conseguir seguir os argumentos pelo mapa, sem precisar imaginar conexões entre alguns nomes de módulos.

### 3. Explique as regras de negócio com registros concretos

`data/tasks.json` contém quatro tarefas sintéticas: T01 e T04 pertencem a `team-a` e não estão arquivadas; T02 também pertence a `team-a`, mas está arquivada; T03 pertence a `team-b` e não está arquivada.

A expressão central do caminho principal está em `app/services/task_service.py:6`:

```python
visible = [task for task in tasks if task["owner"] == owner and not task["archived"]]
```

Nesta requisição, `owner` é `team-a`; portanto, T02 é excluída por estar arquivada, e T03, por ter outro owner. A linha seguinte ordena o resultado por ID e o projeta nos campos id/title; aqui, “projeção” significa manter apenas os campos entregues a quem chamou, sem retornar todos os campos originais sem alterações.

Embora o módulo de acesso a dados se chame `memory.py`, ele lê o JSON a cada chamada com `DATA_FILE.read_text`. `app/config.py:3` define a localização do arquivo; a ausência de “database” num nome não comprova ausência de banco de dados, assim como “memory” não comprova a existência de cache. É preciso ler a implementação real.

### 4. Acrescente os ramos de erro que mudam o percurso

Um mapa apenas do caminho de sucesso serve como ponto de partida, mas não basta para indicar onde começar o diagnóstico. Neste projeto, é necessário distinguir pelo menos estas situações:

| Entrada | Ponto de decisão no código | Status de negócio / código de saída do processo |
|---|---|---|
| JSON inválido ou query que não é um objeto | Ramo de exceção em `app/cli.py:12` | `400` / `2` |
| owner ausente ou com valor inválido | Ramo de exceção em `app/handlers/tasks.py:9` | `400` / `0` |
| Caminho diferente de `/tasks` | `app/router.py:6–7` | `404` / `0` |
| Método diferente de GET em `/tasks` | `app/router.py:8–9` | `405` / `0` |

O status de negócio expressa o resultado da requisição; o código de saída do processo indica se esta execução do simulador tratou normalmente a estrutura de entrada. Nem todo `400` significa que o programa terminou com código `2`. Isso também mostra por que “a execução não apresentou erros” não comprova sucesso de negócio.

Falhas na leitura dos dados ainda não recebem tratamento amigável. Se o arquivo de dados estiver corrompido, a implementação atual pode terminar com uma exceção; o mapa de referência registra isso como questão de robustez a confirmar, sem inventar um handler de resposta `500` inexistente. Ao encontrar lacunas na etapa de compreensão, apenas registre-as, sem aproveitar esta tarefa para refatorar.

## Exemplo incorreto e reformulação

`solution/wrong-map.md` é um contraexemplo planejado pelo autor, não uma conversa real com o modelo:

> O comando entra primeiro em legacy_handler, depois grava logs por audit; memory lê tarefas do banco de dados, e router retorna tarefas de todos os owners.

O problema dessa descrição não é a “falta de detalhes”, mas a ausência de evidências no código-fonte para as conexões centrais. `legacy_handler.py` define um handler antigo, mas `router.py` importa `handlers.tasks.list_tasks`. `audit.py` contém uma função de formatação, mas ela não está integrada ao caminho principal atual. A leitura do código-fonte também não revela conexão com banco de dados.

| Afirmação incorreta | Evidência a consultar | Correção |
|---|---|---|
| legacy_handler é o ponto de entrada | Importações e chamadas em `__main__.py` e `cli.py` | A entrada chama `cli.main` |
| Toda requisição grava um log de auditoria | Definição de audit e referências no projeto | O arquivo existe, mas o caminho principal atual não o chama |
| memory lê um banco de dados | `repositories/memory.py:7` e `config.py:3` | Na prática, lê um JSON local |
| Retorna tarefas de todos os owners | `services/task_service.py:6` | Filtra simultaneamente por owner e archived |

O prompt de correção está em `prompts/04-correct.md`; a ideia central é voltar às evidências de chamadas, não pedir que o modelo improvise outra explicação:

```text
Este mapa tratou nomes de arquivos como relações de execução. Refaça o percurso a partir de app/__main__.py, seguindo as chamadas reais.
Busque evidências para cada uma das quatro afirmações sobre legacy_handler, audit, banco de dados e “todos os owners”.
Apresente “afirmação anterior / arquivo:linha e trecho curto / correção”; retire afirmações sem evidência ou marque-as como pendentes de confirmação.
Reescreva apenas my-output/map.md, sem acrescentar código-fonte para tornar correto o mapa anterior; preserve o exemplo incorreto.
```

Excluir “arquivos inúteis” seria outra tarefa de alteração. Esta página pede apenas que você indique que este percurso não passa por eles; a ausência de uma chamada numa requisição não permite concluir que eles sejam irrelevantes para todos os usos futuros.

## Como verificar

Comece conferindo três referências de linha específicas, em vez de perguntar genericamente ao Codex “este mapa está correto?”:

1. Abra `app/__main__.py:3`, confira `raise SystemExit(main())` e confirme acima que main é importado de `cli`. Isso verifica o ponto de entrada e a origem do código de saída do processo.
2. Abra `app/router.py:10`, confira `return list_tasks(request)` e confirme que o destino da importação é mesmo `handlers.tasks`. Isso verifica uma ligação de chamada real do mapa.
3. Abra `app/services/task_service.py:6`, confira a condição conjunta completa e examine também a origem dos dados na linha 5 e a projeção retornada na linha 7. Isso verifica a regra de filtragem, não apenas o nome da função.

Use `prompts/03-verify.md` e execute em `starter/mini-service/`:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
```

Os 8 testes cobrem o caminho de sucesso de team-a, team-b, owner ausente, owner desconhecido, campos adicionais na query, erros de rota e método, JSON inválido e estrutura de requisição inválida. Rota e método são exercitados com uma requisição cada no mesmo teste; a quantidade de testes não é a quantidade de requisições.

Volte à raiz do pacote do exercício e execute:

```sh
python3 validation/check.py
python3 validation/check.py --map my-output/map.md
```

O primeiro comando confere o mapa de referência; o segundo verifica se o seu mapa contém três âncoras obrigatórias e trechos de código, se todas as referências encontradas apontam para linhas existentes nos arquivos, executa novamente a requisição fixa e os testes e confere os hashes dos 20 arquivos.

Esse verificador não julga a compreensão da linguagem natural. Ele não comprova que a seta entre duas referências corretas esteja certa, nem detecta toda afirmação incorreta sem referência. Mesmo após a aprovação, é preciso ler manualmente cada local de chamada e mover conclusões sem evidência sobre “cache, autenticação ou implantação” para a seção de itens a confirmar.

## Recuperação de falhas

| Sintoma | Confira primeiro | Próxima ação |
|---|---|---|
| `No module named app` | O diretório atual é `starter/mini-service/`? | Corrija o diretório atual antes de instalar pacotes de terceiros |
| `400` com saída `0` | O erro é num campo de negócio ou na estrutura JSON? | Compare o ramo do handler, sem alterar arbitrariamente o código de saída |
| Números de linha não correspondem | Você leu outra versão ou um arquivo com o mesmo nome noutro diretório? | Volte ao código-fonte do pacote, localize novamente e atualize seu mapa |
| Hash da entrada mudou | O código-fonte foi alterado, arquivos foram acrescentados ou cache foi gerado? | Compare as diferenças; remova da cópia do exercício os arquivos que você gerou e releia os materiais originais |
| A verificação do mapa incorreto falha | Faltam as âncoras de entrada, rota ou filtragem? | Use o prompt de correção para refazer o percurso, sem colar mecanicamente três trechos de código na resposta |
| Exceção após corromper o arquivo de dados | A implementação realmente captura essa exceção? | Registre como ramo não tratado, sem inventar um mecanismo de recuperação no mapa |

Se o mapa estiver errado, preserve a versão anterior e o registro de correção e redesenhe-o num novo artefato; mantenha o projeto-fonte intacto. Se já tiver alterado o projeto-fonte por engano, confirme primeiro as diferenças e restaure os arquivos deste exercício a partir de uma cópia limpa dos materiais, sem executar comandos de reset do repositório inteiro que afetem outros trabalhos.

<span id="实际运行记录"></span>

## Registro de execução real

Em 30/11/2026, a requisição válida, 8 testes unittest e a verificação independente foram realmente executados em Darwin / arm64, Python 3.12.11. Saída da verificação de referência:

```text
result: PASS (20 files; 3 anchors; 32 citations in range; 8 tests; source hashes unchanged)
```

O processo terminou com código `0`. A requisição válida retornou T01 e T04; os hashes dos 20 arquivos do projeto de entrada permaneceram iguais antes e depois da execução. O registro e a saída capturada automaticamente estão em `validation/record.md` e `validation/run-output.json` nos materiais.

As três linhas centrais do mapa de referência e as chamadas adjacentes foram conferidas no código-fonte; o contraexemplo serve para ensinar a correção, não representa uma falha real de determinado modelo. Não foram testados servidor de rede, banco de dados, concorrência, autenticação real nem taxa de conclusão por leitores comuns; uma execução bem-sucedida do script não substitui essas conclusões.

## Condições de conclusão e próximos passos

- O mapa começa no ponto de entrada realmente executado, e cada ligação de chamada importante tem um local que pode ser conferido.
- Você consegue explicar os dois registros mantidos e os dois excluídos e distinguir status de negócio de código de saída do processo.
- Os caminhos secundários são identificados explicitamente como não percorridos, sem tratar nomes de arquivos como evidência de execução.
- As três referências, uma requisição bem-sucedida e os ramos de erro foram conferidos, sem alteração dos hashes da entrada.
- Fatos lidos, execução real, inferências e itens a confirmar estão separados, sem inventar capacidades do sistema.

Guarde seu `map.md`; antes da próxima alteração, atualize os percursos relevantes e restrinja o trabalho a uma mudança verificável. Continue no [modelo de compreensão](/pt/prompts/templates/understand/) ou em [Explorar—Planejar—Executar—Verificar](/pt/cases/workflows/explore-plan-execute-verify/), usando o mapa de compreensão como evidência para o plano, em vez de pular a exploração e começar diretamente a alterar código.

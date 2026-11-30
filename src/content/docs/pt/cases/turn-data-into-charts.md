---
caseCategory: office
directoryOrder: 70
title: Transformar dados mensais num gráfico e numa conclusão de uma frase
description: Evite gráficos e conclusões que induzem a erro mesmo quando os cálculos estão corretos.
contentType: case
audiences: [creator, beginner]
casePreparation: repository
level: beginner
estimatedMinutes: 35
outputs: [markdown, csv, svg]
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: A implementação de referência da biblioteca padrão, a verificação independente e as amostras planejadas de falha foram executadas; não houve teste com leitores, segunda revisão humana ou aceitação visual no navegador.
  environment: Darwin arm64 / Python 3.12.11; biblioteca padrão offline, sem depender de um cliente Codex específico.
  evidence:
    - label: Resumo de execução desta página e registros nos materiais
      href: /cases/turn-data-into-charts/#verification
assets:
  - path: /downloads/turn-data-into-charts/turn-data-into-charts-1.0.0.zip
    purpose: Dados mensais sintéticos, gráficos de referência, script de verificação independente e amostras de falha
    license: CC0-1.0
    version: 1.0.0
locale: pt
source_locale: zh-CN
source_revision: '5fac425'
translation_status: draft
translated_at: 2026-11-30
---

Esta página trata do problema de acertar os números, mas induzir a erro com o gráfico e a conclusão. Ao terminar, você conseguirá transformar seis meses de dados sintéticos num gráfico e numa conclusão verificável de uma frase, sem confundir ocorrências com pessoas nem apresentar mudanças correlacionadas como causas.

É necessário saber fornecer materiais locais ao Codex; leitura e conferência manual não exigem programação, mas os scripts de referência do pacote exigem Python 3.10+. O tempo indicado é uma estimativa editorial, não cronometrada com leitores.

![Seis barras partem da mesma linha de base zero; uma lupa compara a altura de cada barra com os dados originais](/illustrations/pt/b-chart-zero-baseline.webp)

## Veja primeiro o resultado mínimo

A entrada cobre seis meses civis completos, com 1.200, 1.500, 1.350, 1.800, 1.650 e 2.100 visualizações, respectivamente. A conclusão mínima é:

> Em junho de 2026 houve 2.100 visualizações, 900 a mais que em janeiro (75%); o período não apresentou crescimento em todos os meses.

Não se trata do total de seis meses nem do desempenho por conteúdo. O dicionário esclarece: o total mensal pode incluir visualizações de conteúdos antigos, portanto dividi-lo pela quantidade de publicações do mês não avalia a qualidade de cada conteúdo.

## Materiais e entrega

Diretório dos materiais: `examples/complete-workflows/creator/turn-data-into-charts/`. Abra-o e leia `README.md` e `brief.md`. Todos os dados são sintéticos e os materiais são publicados sob CC0 1.0; [Baixar o pacote completo de exercícios v1.0.0 (ZIP)](/downloads/turn-data-into-charts/turn-data-into-charts-1.0.0.zip), ou consulte apenas o [README](/downloads/turn-data-into-charts/README.md).

| Diretório ou arquivo | Finalidade |
|---|---|
| `input/monthly.csv`, `input/data-dictionary.md` | Tabela original de seis meses, critérios e restrições do gráfico |
| `prompts/01-inspect.md` a `03-verify.md` | Três etapas — leitura, produção e conferência independente |
| `solution/` | Gerador da biblioteca padrão, gráfico de referência, CSV de dados e página de relatório |
| `validation/` | Validação independente, testes de falha, hashes de entrada, lista humana e registros de execução |

Os resultados finais são `my-output/chart.svg`, `chart-data.csv` e `report.md`. SVG é um gráfico vetorial que pode ser aberto offline no navegador; este exemplo não instala bibliotecas de gráficos nem acessa a rede. Meses e valores do gráfico são gerados com precisão para ensino, não são uma ilustração conceitual.

## 1. Escolha o gráfico antes de definir os eixos

Uma série única de totais mensais permite comparar alturas com barras; linhas também representam tendências no tempo. Este exercício padroniza barras para facilitar a conferência individual. Meses não são parcelas de um todo: não use gráfico de setores. Quantidade de publicações e visualizações têm unidades diferentes; não devem compartilhar o mesmo eixo vertical nem ter a associação ampliada por dois eixos.

O eixo vertical vai de 0 a 2.400 visualizações, com intervalos de 600; o horizontal segue janeiro a junho. Cada barra mostra o valor original no topo e o título informa período e critério. Esse limite serve para a amostra atual; com outros dados, confira novamente se excedem a área do gráfico.

Passe a tarefa mínima ao Codex:

```text
Leia brief.md, input/monthly.csv e input/data-dictionary.md, sem consultar solution.
Liste primeiro meses, unidades e verificações de ausências e duplicatas; explique a escolha de barras.
Grave num novo my-output/: chart.svg, chart-data.csv e report.md.
Comece o eixo vertical em 0, com limite 2400 e intervalo 600; rotule cada barra com o valor original.
Escreva só uma frase de conclusão sustentada pelos dados, com fonte e critérios, sem causas do crescimento.
Não altere input, solution ou validation; informe conflitos antes de prosseguir.
```

Use os três prompts de `prompts/` para o processo completo. Peça primeiro confirmação da leitura das seis linhas e só depois gere o gráfico; não entregue uma conclusão para que ele procure “provas”.

## 2. Confira gráfico, tabela e conclusão de forma independente

Execute no diretório dos materiais:

```sh
python3 validation/check.py --output my-output
```

O validador não importa funções de geração: lê a tabela original de forma independente, confere o CSV, analisa alturas e linha de base no SVG e verifica os números principais da conclusão. Ele foi feito para o formato fixo deste exercício, não é um revisor genérico de qualquer SVG.

Refaça manualmente: 2.100 − 1.200 = 900; 900 ÷ 1.200 = 75%. Março tem 150 a menos que fevereiro, e maio tem 150 a menos que abril; portanto não houve “crescimento contínuo”. Visualizações não equivalem a pessoas únicas, e os dados não explicam as causas das mudanças.

## 3. Exemplo de erro e reformulação

**Contraexemplo planejado, não uma transcrição de modelo:** “Comece as barras em 600 para destacar o crescimento; conclua que há crescimento contínuo mensal, provando a melhora da qualidade do conteúdo.”

Reformule: “Restaure a linha de base em 0 e preserve todos os meses; compare apenas o primeiro e o último, explicitando as quedas intermediárias, sem explicar causas.” O teste negativo subtraiu das alturas das barras, numa cópia temporária, o comprimento correspondente a 600 visualizações e confirmou a rejeição pelo validador. Veja `validation/failure.md`.

## 4. Recuperação de falhas e lista de entrega

| Sintoma | Recuperação |
|---|---|
| Entrada não encontrada | Volte ao diretório dos materiais e confirme os arquivos; não deixe o modelo inventar seis meses de dados |
| Chinês corrompido ou imagem cortada | Abra o SVG no navegador e confira fontes locais e posições dos rótulos; corrija só a cópia gerada |
| Números iguais, mas gráfico enganoso | Confira juntos linha de base zero, alturas, escala e rótulos; gere novamente |
| Validação falha | Corrija my-output conforme o erro, sem alterar tabela original ou validador |

- [ ] Os seis meses estão completos e o CSV do gráfico corresponde item por item à tabela original.
- [ ] As barras partem de zero, a unidade é quantidade de visualizações e o gráfico é legível no navegador.
- [ ] A conclusão inclui o período-base e não afirma crescimento contínuo, pessoas únicas ou causas.
- [ ] Registros de execução e revisão humana são guardados separadamente; o hash original permanece igual.

Se precisar refazer, preserve o antigo `my-output/` como comparação e gere noutro diretório, sem sobrescrever a tabela original. Continue no [caso do relatório semanal de vendas](/pt/cases/analyze-a-spreadsheet/) para entender limpeza e agregação; esta página foca a comunicação por gráficos, sem repetir o processo de limpeza de transações.

<a id="verification"></a>

## Registro de execução e escopo

Em 2026-11-30, o autor executou a implementação de referência, `python3 validation/check.py` e `python3 validation/test_failures.py` em Darwin arm64 / Python 3.12.11, todos com saída 0. Saída da conferência independente:

```text
CHECK PASS: 6 bars; zero baseline; 900 / 1200 = 75%
```

Os subcomandos de verificação ou execução das amostras de falha saíram com 1 conforme esperado; o script de testes confirmou a rejeição e saiu com 0. Comandos completos, saídas literais e códigos de saída estão no `validation/record.md` dos materiais. O SHA-256 das entradas está em `validation/input-manifest.json`.

Não houve build do site, tarefas num cliente real ou cronometragem com leitores; apresentação visual dos gráficos, julgamentos em linguagem natural e ilustrações aguardam aceitação humana. A aprovação do script cobre apenas os materiais fixos e a estrutura acordada deste exercício.

---
title: Regras de permitir e negar
description: Controle, com o prefix_rule experimental, que comandos podem rodar fora do sandbox, quais precisam de aprovação e quais são proibidos.
locale: pt
source_locale: zh-CN
source_revision: '4d26d48'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 10
legacyVerification: {"status": "verified", "products": "CLI / App", "basis": "Conferido com a documentação atual das Rules experimentais: `.rules`, `prefix_rule`, as três decisions, as camadas de configuração ativas e `codex execpolicy check`; caminhos e rede já não são descritos por engano como capacidades das Rules.", "checkedAt": "2026-11-19"}
---

As **Rules (regras)** são uma estratégia experimental atual para comandos que saem do sandbox. Um arquivo `.rules` usa `prefix_rule` para decidir se um comando, ao pedir para rodar fora do sandbox, deve ser `allow`, `prompt` ou `forbidden`. Não é um sistema geral de allow/deny para caminhos, rede ou quaisquer ferramentas.

## Conteúdo

- Como funcionam `allow` / `prompt` / `forbidden`
- Relação com sandbox, pop-ups de aprovação e `AGENTS.md`
- Exemplos de regras de equipe

## O que as regras fazem de fato

Pode-se entender as regras assim: quando o Codex quer que um comando saia do sandbox atual, decide-se de antemão se ele é permitido diretamente, se pergunta a cada vez ou se é bloqueado.

O valor principal é de dois tipos:

- Reduzir operações de baixo risco que ocorrem todos os dias e que, mesmo assim, pedem confirmação repetida
- Barrar de antemão operações de alto risco que não devem ocorrer automaticamente

## Tipos de regras (conceito)

| decision | Comportamento |
|---|---|
| `allow` | O comando correspondente pode rodar fora do sandbox, sem novo aviso |
| `prompt` | Cada correspondência pede aprovação |
| `forbidden` | Bloqueia diretamente, sem pop-up de aprovação |

As regras só comparam o prefixo dos argumentos do comando. O alcance de leitura e escrita por caminho é controlado pelo sandbox; a rede, pelo sandbox, pela aprovação ou pela política da organização; MCP e outras ferramentas têm suas próprias permissões. Ao comparar com a [matriz de permissões](/pt/guide/reference/permission-matrix/), não junte essas camadas num único mecanismo.

## Camadas recomendadas

```text
Política gerenciada pela organização (não sobrescrevível)
    ↓
rules das camadas de configuração ativas + AGENTS.md (funções diferentes)
    ↓
rules da camada do usuário (por exemplo ~/.codex/rules/default.rules)
    ↓
Restrições do prompt da tarefa única
```

## Mal-entendidos comuns

### As regras não servem só para ter menos pop-ups

Muita gente, ao ouvir falar em allowlist pela primeira vez, imagina que o objetivo é ter menos pop-ups e menos interrupções.

Menos pop-ups é só uma parte; o mais importante é deixar passar as ações de baixo risco e barrar as de alto risco.

### Regras não são o mesmo que sandbox

O sandbox limita «até onde se pode chegar»; as Rules só decidem se o comando correspondente pode sair do sandbox. As fronteiras de caminho e rede continuam a ser definidas no sandbox, em permissions e em managed config.

O ideal é usar os dois juntos, não escolher um no lugar do outro.

### O piso da equipe não pode ficar só na máquina de uma pessoa

Se só as regras da sua máquina sabem «proibir push» e «proibir mexer em `.env`», os outros ainda podem cair na armadilha.

O piso da equipe deve ficar em configuração gerenciada ou na configuração de um projeto confiável, e passar por review. O `<repo>/.codex/rules/` dentro do projeto só é carregado quando essa camada de configuração do projeto é confiável.

## Exemplo de equipe (ilustrativo, não é para copiar e usar)

**Permitir:**

- Instalação pelo gerenciador de pacotes de dependências **dentro do projeto**
- Execução dos scripts de teste da documentação

**Negar:**

- `git push`, `git reset --hard`
- Leitura e escrita de `.env*` (salvo tarefa explícita)
- POST para a internet pública com conteúdo do repositório

As regras devem estar em arquivos que a equipe possa revisar, e não apenas num combinado oral; a sintaxe real está em [regras de comandos](/pt/guide/customization/rules/command-rules/).

## Erros comuns

- Allowlist ampla demais (corresponder diretamente a um shell wrapper pode ampliar o risco)
- Só deny, sem allow; continua havendo aprovações demais
- Regras em contradição com `AGENTS.md`
- Usar Rules no lugar da configuração de permissões de caminho, rede ou MCP

## Sugestão para começar

Ao começar a organizar regras, não é preciso montar de cara uma estratégia completa. Estes dois passos já bastam:

1. Liste de 3 a 5 comandos de baixo risco que você roda todos os dias
2. Liste algumas ações de alto risco que você absolutamente não quer que sejam executadas automaticamente

Primeiro estabilize a fronteira mínima e depois refine aos poucos.

## Limites de segurança

- As regras **não substituem** o code review nem a proteção de branches
- As Rules ainda são experimentais; depois de atualizar, rode de novo os testes das regras
- Um prompt malicioso pode induzir o Agent a tentar contornar as regras — mantenha o sandbox estrito por padrão
- Mudanças de regras passam por PR, tratadas como mudanças de CI

Uma boa regra allow/deny deixa claro de antemão quais ações são razoáveis e quais não devem acontecer.

## Fontes oficiais

- [OpenAI: Rules](https://learn.chatgpt.com/docs/agent-configuration/rules)

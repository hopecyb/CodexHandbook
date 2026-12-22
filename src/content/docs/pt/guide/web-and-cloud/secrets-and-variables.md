---
legacyVerification: {"status": "verified", "products": "Cloud", "checkedAt": "2026-11-19"}
title: Secrets e variáveis de ambiente
description: Distinga, no Cloud, variáveis de ambiente diretas de network secrets e entenda a visibilidade do valor original, a substituição pelo proxy e os limites de rede.
sidebar:
  order: 30
locale: pt
source_locale: zh-CN
source_revision: 'dbcba7c'
translation_status: draft
translated_at: '2026-12-22'
---

O Cloud distingue atualmente as environment variables diretas dos network secrets. A questão principal já não é «apagar tudo depois do setup», e sim se os programas da tarefa conseguem ler o valor original, quando o proxy o substitui e para onde as requisições podem ser enviadas.

| Tipo | O que o Agent/programa vê | Fases | Conteúdo adequado |
|---|---|---|---|
| Environment variable | Os programas dentro do ambiente podem ler o valor original | Setup e fase da tarefa, conforme a configuração do ambiente | Configuração não sensível; ou credenciais temporárias de permissão muito pequena quando é realmente preciso ler o valor original |
| Network secret | O Agent vê um placeholder; o proxy de rede substitui pelo valor real nas requisições correspondentes | Pode ser usado no setup e na fase da tarefa | Requisições HTTPS autenticadas enviadas a domínios explicitamente permitidos |

Um network secret não é algo que «não existe na fase da tarefa», nem uma variável cujo valor original qualquer programa lê diretamente. O proxy só substitui o placeholder em requisições HTTPS para destinos permitidos; ainda assim, reduza ao mínimo domínios, portas, métodos e permissões da credencial.

## Exemplo: acessar um repositório de pacotes privado

Avalie primeiro o network secret: permita apenas o domínio do registry privado e deixe o proxy substituir o placeholder quando o gerenciador de pacotes enviar a requisição a esse destino HTTPS. Não imprima a variável nos logs e não libere domínios sem relação.

Só se a ferramenta precisar ler o valor original do token dentro do processo e não puder passar pelo proxy de rede, considere uma direct environment variable, com credenciais somente de leitura, de curta duração e de escopo mínimo. Nesse caso, deixe claro que programas e subprocessos da tarefa podem ter contato com o valor original; não descreva isso como algo que desaparece automaticamente antes do Agent.

## Exemplo incorreto

```text
Configure a API_KEY de produção como variável de ambiente comum
e depois peça ao Agent para usar curl numa API externa e validar pedidos reais.
```

Isso permite que os programas da tarefa leiam o valor sensível e, com a rede aberta, cria risco de vazamento ou de operação indevida. Use em vez disso fixtures de teste, mocks ou credenciais temporárias de permissão mínima; se for apenas para autenticar num serviço HTTPS fixo, prefira um network secret com restrição de domínio.

## Verificar a configuração

1. Liste os valores realmente necessários em cada fase, setup e tarefa;
2. Quando for só para autenticar num destino HTTPS fixo, prefira network secret;
3. Use direct environment variable apenas quando o programa precisar ler o valor original, e reduza as permissões da credencial;
4. Não escreva valores em prompts, issues, PRs, no repositório nem em `AGENTS.md`;
5. Rode um secret scanner e revise os logs do setup;
6. Faça rotação periódica e exclua as credenciais que já não são usadas.

O setup roda numa sessão Bash independente, e um `export` temporário no script não vira automaticamente configuração do ambiente. Os valores que precisarem ser usados em tarefas posteriores devem ser declarados na configuração do ambiente; não dependa do estado temporário de uma shell do setup.

## Relação com CI

GitHub Actions Secrets e Codex Cloud Secrets são sistemas de armazenamento diferentes e não se sincronizam automaticamente. Você pode padronizar os **nomes** das variáveis para facilitar a documentação, mas não copie o mesmo token de produção com permissões além das que a tarefa precisa.

## O que fazer após um vazamento

Revogue ou faça a rotação das credenciais imediatamente e depois limpe o que ficou exposto em logs, conversas, issues e histórico do Git. Excluir apenas o arquivo atual não basta para recolher um Secret que já se espalhou.

## Fonte oficial

- [Cloud environments: variables and secrets](https://learn.chatgpt.com/docs/environments/cloud-environments)

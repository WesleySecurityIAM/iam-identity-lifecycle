# CIAM-001 · Recuperação de acesso após troca de aparelho

**Status:** planejado. Laboratório de clientes PJ com organizações, contas e eventos fictícios.

## Problema e hipótese

Um operador troca de aparelho e precisa recuperar acesso à empresa. A hipótese é que explicar a pendência e indicar a próxima ação aumenta a conclusão da recuperação preservando a verificação. [Reinstalação do iToken](https://www.itau.com.br/atendimento-itau/para-empresas/itoken/quais-sao-os-tipos-de-itoken-e-como-faco-o-cadastro) · [Perfis de acesso](https://www.itau.com.br/atendimento-itau/para-empresas/acessos/quais-as-diferencas-do-acesso-basico-e-completo-no-login-itau)

## Critérios de aceite e provas

| Etapa da jornada | Resultado esperado e prova |
|---|---|
| **1. Iniciar e entrar** | Diagrama do login OIDC com Authorization Code e PKCE no provedor de clientes. Guardar um resultado de entrada bem-sucedida. |
| **2. Recuperar o acesso, quando necessário** | No protótipo, a assistência começa na tela bloqueada. A verificação concluída permite retomar o fluxo. Pendência ou cancelamento mantém o recurso protegido. A troca de aparelho é simulada. Se houver MFA executado, guardar o evento de conclusão do desafio. |
| **3. Consultar o recurso da empresa** | A API valida assinatura, emissor, audiência e validade do access token. Associa `iss` + `sub` à identidade interna e confere no servidor empresa, vínculo ativo e permissão. Registrar quatro testes: própria empresa `200`, outra empresa com o mesmo papel negada, vínculo inativo negado com o token ainda válido e credencial inválida ou ausente `401`. Se houver uma segunda permissão, testar papel insuficiente na própria empresa. |

## Indicadores da jornada

Preparar um CSV de 12–20 tentativas sintéticas. Registrar `event_id`, `attempt_id`, horário UTC, aparelho no início, etapa, resultado e motivo. Deduplicar por `event_id` e medir por `attempt_id`, com um ID novo por tentativa. Incluir início antes do login, falha, abandono e janela ainda aberta. Se houver vários desafios na mesma tentativa, usar `challenge_id`.

| Medida | Denominador e leitura |
|---|---|
| Conclusão do login | Tentativas que concluíram no prazo ÷ tentativas que iniciaram o login e têm janela completa. |
| Conclusão da recuperação | Mesma regra para quem iniciou recuperação. Declarar janela e data de corte. Comparar por aparelho com numerador e denominador e marcar taxa indisponível quando o denominador for zero. |

Mostrar falha, pendência e abandono separadamente. O bloqueio entre empresas pertence à matriz de segurança. Medir desafio MFA somente se os eventos de início e conclusão estiverem disponíveis.

## Roteiro das provas

**Fechamento previsto.** Entregar diagrama, telas essenciais, matriz com saídas sanitizadas e passos de reprodução. Conferir manualmente um recorte do CSV e obter os mesmos totais no Excel e no SQLite. Resumir em três slides de PowerPoint a jornada, o achado e o próximo teste. Registrar um item de backlog com hipótese e aceite. Usar IA generativa para rascunhar a mensagem de pendência e conferir manualmente a proposta com os dados e o protótipo.

O [IAM-006](../evidencias/sanitizadas/IAM-006/README.md#linha-do-tempo) inspira a linha do tempo da investigação, o [IAM-007](../evidencias/sanitizadas/IAM-007/README.md) mostra como documentar uso de MFA e o [IAM-009](../evidencias/sanitizadas/IAM-009/README.md#reconexao) motiva o reteste após mudança de permissão.

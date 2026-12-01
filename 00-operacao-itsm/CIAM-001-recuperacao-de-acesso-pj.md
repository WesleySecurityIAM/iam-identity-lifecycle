# CIAM-001 · Recuperação de acesso após troca de aparelho

**Status:** planejado. Laboratório de clientes PJ com organizações, contas e eventos fictícios.

## Problema e hipótese

Um operador troca de aparelho e precisa recuperar acesso à empresa. A hipótese é que explicar a pendência e indicar a próxima ação aumenta a conclusão da recuperação preservando a verificação. [Reinstalação do iToken](https://www.itau.com.br/atendimento-itau/para-empresas/itoken/quais-sao-os-tipos-de-itoken-e-como-faco-o-cadastro) · [Perfis de acesso](https://www.itau.com.br/atendimento-itau/para-empresas/acessos/quais-as-diferencas-do-acesso-basico-e-completo-no-login-itau)

## Critérios de aceite e provas

| Etapa da jornada | Resultado esperado e prova |
|---|---|
| **1. Iniciar e entrar** | Diagramar o login OIDC com Authorization Code e PKCE no provedor de clientes. Guardar uma entrada bem-sucedida e confirmar que, após o logout local, a página protegida volta a exigir autenticação. |
| **2. Recuperar o acesso, quando necessário** | Na troca simulada de aparelho, a assistência começa na tela bloqueada. O estado **“Aguardando liberação do representante”** informa quem age e como retomar. Pendência ou cancelamento mantém o recurso protegido. Se houver desafio MFA executado, guardar o resultado. |
| **3. Consultar o recurso da empresa** | No servidor, associar `iss` + `sub` ao operador interno e conferir empresa, vínculo ativo e permissão. Na matriz esperado × observado, registrar A→A e B→B permitidos, A→B negado com o mesmo papel e acesso de A à própria empresa negado após inativar o vínculo, com a sessão ou o token ainda válido. Usar em B→B o mesmo recurso testado em A→B. |

**API, se executada.** Registrar como a API valida assinatura, emissor, audiência, validade e escopo de leitura do access token conforme o contrato. Conferir `200` para acesso permitido, `401` para credencial ausente ou inválida e a negativa de autorização prevista para uma credencial válida. Guardar os resultados sanitizados.

## Indicadores da jornada

Preparar um CSV com alvo de 20–30 tentativas sintéticas. Registrar `event_id`, `attempt_id`, horário UTC, aparelho no início, etapa, resultado e motivo. Deduplicar por `event_id` e medir por `attempt_id`, com um ID novo por tentativa. Registrar o início antes do login. Se houver vários desafios na mesma tentativa, usar `challenge_id`.

| Medida | Denominador e leitura |
|---|---|
| Conclusão do login | Tentativas que concluíram no prazo ÷ tentativas que iniciaram o login e têm janela completa. |
| Conclusão da recuperação | Mesma regra para quem iniciou recuperação. Declarar janela e data de corte. Comparar por aparelho com numerador e denominador e marcar taxa indisponível quando o denominador for zero. |

Mostrar separadamente falha, pendência do representante, abandono registrado, janela aberta e tentativa sem desfecho observado após a janela. O bloqueio entre empresas pertence à matriz de segurança. Medir desafio MFA somente se os eventos de início e conclusão estiverem disponíveis.

## Roteiro das provas

**Fechamento previsto.** Entregar diagrama, tela de pendência, matriz com saídas sanitizadas e passos de reprodução. Revisar a mensagem de pendência com apoio de IA e registrar a decisão humana. Validar um recorte do CSV à mão e reproduzir as duas taxas no Excel e no SQLite. Resumir em três slides a jornada, o achado e o próximo teste. Registrar um item de backlog com hipótese e critério de aceite que preserve a verificação. Identificar quais provas foram executadas e quais etapas ficaram modeladas.

O [IAM-006](../evidencias/sanitizadas/IAM-006/README.md#linha-do-tempo) inspira a linha do tempo da investigação, o [IAM-007](../evidencias/sanitizadas/IAM-007/README.md) mostra como documentar uso de MFA e o [IAM-009](../evidencias/sanitizadas/IAM-009/README.md#reconexao) motiva o reteste após mudança de permissão.

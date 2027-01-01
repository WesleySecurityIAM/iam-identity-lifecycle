# REQ-GUEST-001 — Convidado externo de laboratório

Um colaborador externo precisa de acesso temporário. Acompanhe quem ficou responsável pelo convite, o que mudou com o aceite e quais registros permitem encerrar a colaboração.

- Ambiente: Microsoft Entra ID — laboratório fictício
- Tipo: requisição de colaboração B2B, complementar à fila IAM
- Abertura: 2026-09-22
- Status: **Fechado em 2026-09-25** — conta desabilitada, revogação auditada e estado final conferido
- Solicitante e responsável: Wesley
- Nome de exibição: Convidado LAB 01
- Encerramento previsto: 2026-09-25, após validação

## Contexto e objetivo

Demonstrar convite e aceite de uma identidade externa B2B com finalidade, responsável e prazo documentados. Usar endereço externo controlado pelo operador, diferente da conta administrativa do tenant. O recorte público usa aliases. Capturas originais, JSON bruto, tokens e dados de sessão ficam privados.

## Estado anterior

Antes desta execução, convite pendente no registro. Em 22/09, a criação foi comprovada por Add user, com Guest, Invitation e PendingAcceptance. Endereço externo controlado pelo operador.

## Aprovação e fundamento

Preparação solicitada por Wesley em 22/09/2026 para o próprio laboratório. Finalidade restrita ao teste de convite e aceite. Sem aprovação corporativa real. Nenhum grupo financeiro, papel administrativo ou aplicação está previsto nesta etapa.

## Ações e validação

- **Concluído:** registrar finalidade, responsável, início e prazo de encerramento.
- **Concluído:** criar a identidade externa e processar o convite às 14:09:48 de 22/09 (UTC−03:00).
- **Concluído:** registrar Guest e PendingAcceptance (01); ADMIN-LAB-001 associado como sponsor às 14:09:49 (03). Wesley responde pelo ciclo de vida e a conta administrativa é o executor técnico.
- **Concluído:** aceite comprovado pela captura Accepted e pelos eventos Update user / Redeem external user invite às 14:17:23 (02–03).
- **Concluído:** preservar auditoria complementar e capturas na área privada. A evidência pública usa recortes textuais e extratos minimizados.
- **Concluído — 25/09:** bloquear entrada às 11:38:41 e executar revogação às 11:40:20 (UTC−03:00), com auditoria success e alterações AccountEnabled / StsRefreshTokensValidFrom.
- **Concluído:** conferir Disabled e contadores de grupos, aplicações e papéis iguais a zero no resumo do portal. Objeto preservado. Não houve novo CSV ou teste de entrada/aplicação; o fechamento se apoia no estado individual e na auditoria.

## Evidências

[Roteiro completo do convidado](../evidencias/sanitizadas/REQ-GUEST-001/README.md): convite e aceite em 22/09, encerramento em 25/09. As provas abaixo pertencem à mesma identidade externa.

| Ordem / data | O que acompanhar |
|---|---|
| 1 — 22/09, 14:09 | Convite, sponsor e estado pendente<br>**Abrir somente essa etapa:** [Eventos do convite](../evidencias/sanitizadas/REQ-GUEST-001/03-auditoria-convite-aceite.md#convite) e [01 — estado pendente](../evidencias/sanitizadas/REQ-GUEST-001/01-estado-pendente.md). |
| 2 — 22/09, 14:17 | Resgate e estado aceito<br>**Abrir somente essa etapa:** [Eventos de aceite](../evidencias/sanitizadas/REQ-GUEST-001/03-auditoria-convite-aceite.md#aceite) e [02 — estado aceito](../evidencias/sanitizadas/REQ-GUEST-001/02-estado-aceito.md). |
| 3 — 25/09 | Bloqueio/revogação e consulta final<br>**Abrir somente essa etapa:** [04–06 — encerramento](../evidencias/sanitizadas/REQ-GUEST-001/06-encerramento.md). Sem novo teste de entrada. |

## Riscos, limites e reversão

O prazo é controle documental/manual; não configura expiração automática no Entra. O aceite comprova resgate do convite, não acesso a aplicação. Se o convite for enviado à identidade errada, interromper o teste e remover o objeto indevido após conferir as dependências. Não registrar senhas ou links de resgate no Git.

## Fechamento

**Fechado em 25/09/2026:** convite, sponsor e aceite registrados em 22/09; conta desabilitada, ação de revogação auditada e ausência de grupos/aplicações/papéis indicada no portal em 25/09. Prazo manual cumprido, sem exclusão do objeto. A ação de revogação não comprova término imediato de toda sessão de aplicação ou do provedor externo. Sem nova tentativa de entrada; conclusão limitada ao escopo comprovado.

[Voltar à fila](fila-de-tickets.md).

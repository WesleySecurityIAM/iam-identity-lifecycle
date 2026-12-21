# Guest — encerramento em 25/09/2026

Ao fim da colaboração, que acesso ainda poderia permanecer? Confira o estado da conta, o registro da revogação e as associações visíveis na consulta final.

**Resultado:** conta desabilitada, ação de revogação auditada e zero associações/atribuições nos contadores de grupos, aplicações e papéis do portal. Objeto mantido para rastreabilidade. REQ-GUEST-001 fechado no escopo do laboratório.

| Prova | Resultado |
|---|---|
| [05 — Auditoria selecionada](05-auditoria-encerramento.json) | Disable account / Update user às 11:38:41; Update StsRefreshTokenValidFrom Timestamp / Update user às 11:40:20, todos success. |
| 04 — Recorte textual do estado final | GUEST-LAB-01, Guest, Disabled. Groups = 0, Applications = 0, Assigned roles = 0. Relógio da captura original: 25/09, 11:40. |

Horários de Brasília (UTC−03:00). Em UTC, **14:38:41Z** e **14:40:20Z**. Os eventos foram correlacionados ao mesmo convidado, GUEST-LAB-01. O executor é ADMIN-LAB-001.

## Propriedades que confirmam as ações

**Revogação:** `Update StsRefreshTokenValidFrom Timestamp`, success; `StsRefreshTokensValidFrom` mudou de `2026-09-22T17:09:48Z` para `2026-09-25T14:40:20Z`, também registrado no Update user associado. **Bloqueio:** Disable account, com `AccountEnabled` de true para false.

## Limites e origem

O evento comprova a ação administrativa e a atualização do marco de validade dos tokens; não demonstra encerramento imediato de toda sessão de aplicação nem da sessão no provedor externo do Guest. Não foi realizado novo teste de entrada ou de aplicação nesta conclusão. Os contadores evidenciam o escopo exibido no portal, não uma auditoria de Azure RBAC, compartilhamentos ou permissões internas de serviços.

O prazo foi executado manualmente, sem expiração automática. Accepted permanece como histórico do aceite após o bloqueio. O objeto foi preservado. A captura original e o JSON integral ficam em área privada. O extrato usa aliases estáveis e mantém o SHA-256 da fonte.

[Solicitação e ciclo completo](../../../00-operacao-itsm/REQ-GUEST-001.md).

[Voltar à sequência de evidências](README.md).

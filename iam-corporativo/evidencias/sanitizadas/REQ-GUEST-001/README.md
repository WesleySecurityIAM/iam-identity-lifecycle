# O convidado perde o acesso no encerramento?

**A conta foi bloqueada, e a revogação das sessões ficou registrada na auditoria.** As duas ações foram manuais, em 25/09. Depois delas, não houve nova tentativa de entrada, então a prova cobre o estado da conta, e não uma recusa.

**O que este caso acompanha.** O convite, o aceite e o encerramento de uma identidade externa, com responsável e prazo definidos. Nenhum grupo, papel administrativo ou aplicação fazia parte do pedido.

REQ-GUEST-001 · Microsoft Entra ID · **22 a 25/09/2026** · [requisição](../../../operacao-itsm/REQ-GUEST-001.md)

## Sequência das provas

| Ordem / data | Provas necessárias |
|---|---|
| 1 — Convite, 22/09 às 14:09 | [03 — criação, convite e sponsor](03-auditoria-convite-aceite.md#convite) + [01 — estado pendente](01-estado-pendente.md).<br>**O que demonstram:** Criação por Invitation; Guest habilitado, responsável técnico vinculado e Pending acceptance. |
| 2 — Aceite, 22/09 às 14:17 | [03 — resgate do convite](03-auditoria-convite-aceite.md#aceite) + [02 — estado aceito](02-estado-aceito.md).<br>**O que demonstram:** O mesmo convidado passou a Accepted. Não demonstra acesso a aplicação. |
| 3 — Encerramento, 25/09 | [06 — ações auditadas e conferência final](06-encerramento.md).<br>**O que demonstram:** Bloqueio e revogação (05), mais Disabled/contadores zero (04). |

Auditoria registra ação, executor e horário. Os recortes textuais preservam o estado consultado. A [requisição](../../../operacao-itsm/REQ-GUEST-001.md) contém finalidade, responsável e prazo.

## Limites do fechamento

O objeto foi preservado. O prazo foi cumprido manualmente, sem expiração automática. A ação de revogação não comprova término imediato de toda sessão de aplicação ou do provedor externo. Não houve novo teste de entrada/aplicação nem CSV final; a conclusão se apoia no perfil individual e na auditoria. Contadores zero cobrem o resumo do portal, não todas as permissões possíveis em outros serviços.

As provas 01, 02 e 04 descrevem o mesmo convidado, identificado no extrato por GUEST-LAB-01. Os hashes das fontes estão documentados. Capturas originais e registros integrais ficam na área privada.

**Continue:** [O acesso de um terceiro termina na data do contrato?](../IAM-004/README.md) · [mapa de evidências](../../../README.md#casos-complementares) · [voltar ao portfólio](../../../../README.md#iam-corporativo)

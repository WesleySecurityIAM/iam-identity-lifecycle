# EV-IAM-006-03 — Eventos relacionados à senha

Qual intervenção aconteceu entre as tentativas de Felipe? Ordene as operações de senha para identificar qual delas foi seguida por uma entrada bem-sucedida.

- Ticket: IAM-006
- Identidade: EMP0006 — Felipe Gomes
- Fonte: logs de auditoria do Microsoft Entra ID
- Serviço: Self-service Password Management
- Categoria: UserManagement
- Horário utilizado: UTC

- **2026-09-03T19:55:48Z** · Change password (self-service)<br>**Status:** Falha<br>**Razão:** PasswordDoesnotComplyFuzzyPolicy<br>**Iniciado por:** EMP0006 — Felipe Gomes<br>**Destino:** EMP0006 — Felipe Gomes
- **2026-09-03T19:57:53Z** · Change password (self-service)<br>**Status:** Falha<br>**Razão:** PasswordDoesnotComplyFuzzyPolicy<br>**Iniciado por:** EMP0006 — Felipe Gomes<br>**Destino:** EMP0006 — Felipe Gomes
- **2026-09-03T19:58:30Z** · Change password (self-service)<br>**Status:** Falha<br>**Razão:** PasswordDoesnotComplyFuzzyPolicy<br>**Iniciado por:** EMP0006 — Felipe Gomes<br>**Destino:** EMP0006 — Felipe Gomes
- **2026-09-03T20:02:07Z** · Change password (self-service)<br>**Status:** Falha<br>**Razão:** PasswordDoesnotComplyFuzzyPolicy<br>**Iniciado por:** EMP0006 — Felipe Gomes<br>**Destino:** EMP0006 — Felipe Gomes
- **2026-09-03T20:05:21Z** · Change password (self-service)<br>**Status:** Falha<br>**Razão:** PasswordDoesnotComplyFuzzyPolicy<br>**Iniciado por:** EMP0006 — Felipe Gomes<br>**Destino:** EMP0006 — Felipe Gomes
- **2026-09-03T20:12:18Z** · Change password (self-service)<br>**Status:** Êxito<br>**Razão:** None<br>**Iniciado por:** EMP0006 — Felipe Gomes<br>**Destino:** EMP0006 — Felipe Gomes
- **2026-09-03T20:14:27Z** · Self-service password reset flow activity progress<br>**Status:** Êxito<br>**Razão:** User submitted their user ID<br>**Iniciado por:** EMP0006 — Felipe Gomes<br>**Destino:** EMP0006 — Felipe Gomes
- **2026-09-03T20:14:27Z** · Self-service password reset flow activity progress<br>**Status:** Falha<br>**Razão:** Password reset is not enabled for this user<br>**Iniciado por:** EMP0006 — Felipe Gomes<br>**Destino:** EMP0006 — Felipe Gomes
- **2026-09-03T20:29:54Z** · Reset password (by admin)<br>**Status:** Êxito<br>**Razão:** Successfully completed reset.<br>**Iniciado por:** ADMIN-LAB-001 (Administrador Global)<br>**Destino:** EMP0006 — Felipe Gomes
- **2026-09-03T20:33:21Z** · Change password (self-service)<br>**Status:** Êxito<br>**Razão:** None<br>**Iniciado por:** EMP0006 — Felipe Gomes<br>**Destino:** EMP0006 — Felipe Gomes

<a id="interpretacao"></a>

## Resultado

Cinco alterações foram recusadas pela política; uma foi concluída às 20:12:18Z.
O fluxo posterior de recuperação mostrou que o autoatendimento não estava
habilitado. A redefinição administrativa às 20:29:54Z foi seguida pela
alteração do usuário às 20:33:21Z.

## Limitações

- os nomes das atividades e os resultados foram preservados conforme os logs;
- as identidades foram substituídas por identificadores sanitizados;
- nenhuma senha temporária ou definitiva foi documentada;
- IDs técnicos, IP e UPN foram removidos.

[Voltar à sequência de evidências](README.md).

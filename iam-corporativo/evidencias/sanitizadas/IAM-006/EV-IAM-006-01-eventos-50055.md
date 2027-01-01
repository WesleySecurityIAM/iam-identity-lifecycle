# EV-IAM-006-01 — Eventos de entrada interrompidos

Felipe relata que não consegue entrar. Localize as tentativas interrompidas e use seus horários para comparar o resultado geral com a etapa de senha.

- Ticket: IAM-006
- Identidade: EMP0006 — Felipe Gomes
- Fonte: logs de entrada do Microsoft Entra ID
- Período analisado: 2026-09-03
- Horário utilizado: UTC

| Evento | O que o registro mostra |
|---|---|
| A | **Data/hora UTC:** 2026-09-03T19:52:21Z<br>**Código:** 50055 · **Status:** Interrompido<br>**Razão:** The password is expired.<br>**Aplicativo:** My Profile |
| B | **Data/hora UTC:** 2026-09-03T20:01:38Z<br>**Código:** 50055 · **Status:** Interrompido<br>**Razão:** The password is expired.<br>**Aplicativo:** My Profile |
| C | **Data/hora UTC:** 2026-09-03T20:32:12Z<br>**Código:** 50055 · **Status:** Interrompido<br>**Razão:** The password is expired.<br>**Aplicativo:** My Profile |

## Resultado

Três entradas interativas interrompidas por expiração da senha (50055).

## Limitações

- IP, UPN e identificadores técnicos foram removidos;
- os arquivos brutos permanecem no cofre privado;
- esta evidência comprova a interrupção da autenticação, mas não comprova acesso a um sistema financeiro.

[Voltar à sequência de evidências](README.md).

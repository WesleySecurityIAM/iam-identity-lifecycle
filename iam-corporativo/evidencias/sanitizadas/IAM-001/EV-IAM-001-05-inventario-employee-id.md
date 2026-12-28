# EV-IAM-001-05 — Employee ID no inventário

Como distinguir Felipe de alguém com nome semelhante? Compare a matrícula do RH com o identificador armazenado na conta do Entra.

Exportação do Microsoft Entra ID de **04/09/2026**:

| Employee ID | Nome | Tipo | UPN sanitizado |
|---|---|---|---|
| EMP0006 | Felipe Gomes | Membro | felipe.gomes@empresa.example |

EMP0006 corresponde à matrícula da fonte de RH. O atributo foi preenchido manualmente no laboratório; a exportação comprova seu armazenamento, sem integração automática RH–Entra ou verificação de grupos/acesso.

Origem: `exportUsers_2026-9-4.csv`, no cofre local privado; IDs técnicos removidos da versão pública.

[Voltar à sequência de evidências](README.md).

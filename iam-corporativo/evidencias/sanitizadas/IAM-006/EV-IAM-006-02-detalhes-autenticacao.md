# EV-IAM-006-02 — Detalhes da autenticação

Em cada tentativa de Felipe, a senha chegou a ser validada? Compare a resposta dessa etapa com o resultado final da mesma entrada antes de orientar outra redefinição.

- Ticket: IAM-006
- Identidade: EMP0006 — Felipe Gomes
- Fonte: detalhes de autenticação dos logs de entrada
- Horário utilizado: UTC

| Evento | O que o registro mostra |
|---|---|
| A | **Data/hora UTC:** 2026-09-03T19:52:21Z<br>**Método:** Password<br>**Detalhe do método:** Password in the cloud<br>**Êxito:** true<br>**Resultado:** Correct password |
| B | **Data/hora UTC:** 2026-09-03T20:01:38Z<br>**Método:** Password<br>**Detalhe do método:** Password in the cloud<br>**Êxito:** true<br>**Resultado:** Correct password |
| C | **Data/hora UTC:** 2026-09-03T20:32:12Z<br>**Método:** Password<br>**Detalhe do método:** Password in the cloud<br>**Êxito:** true<br>**Resultado:** Correct password |

## Resultado

Nos três eventos, a etapa de senha foi aceita. Os logs de entrada da
EV-IAM-006-01, correlacionados pelo Request ID, registram 50055 e
“The password is expired.”: o login completo foi interrompido por expiração.

## Limitações

- o valor `true` representa o êxito da etapa de validação da senha, não do login completo;
- Request IDs e demais identificadores técnicos foram removidos;
- os arquivos brutos permanecem no cofre privado.

[Voltar à sequência de evidências](README.md).

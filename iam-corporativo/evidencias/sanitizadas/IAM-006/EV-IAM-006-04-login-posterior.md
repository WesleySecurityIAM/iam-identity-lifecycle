# EV-IAM-006-04 — Validação do acesso posterior

A ação sobre a senha devolveu o acesso? Confira se o Entra registrou uma entrada concluída depois da intervenção antes de encerrar o incidente.

- Ticket: IAM-006
- Identidade: EMP0006 — Felipe Gomes
- Fonte: logs de entrada do Microsoft Entra ID
- Horário utilizado: UTC

- **2026-09-03T20:33:27Z** · My Profile<br>**Status:** Êxito<br>**Código:** Não preenchido<br>**Detalhe:** Primeiro login bem-sucedido após a alteração obrigatória
- **2026-09-03T20:33:43Z** · My Signins<br>**Status:** Êxito<br>**Código:** Não preenchido<br>**Detalhe:** First factor requirement satisfied by claim in the token
- **2026-09-03T20:34:08Z** · My Signins<br>**Status:** Êxito<br>**Código:** Não preenchido<br>**Detalhe:** MFA completed in Azure AD

## Resultado

As três entradas da tabela ocorreram após a alteração de senha das 20:33:21Z. O primeiro fator satisfeito por claim às 20:33:43Z não significa nova digitação da senha.

Os registros comprovam o restabelecimento da autenticação nos aplicativos
listados, mas não comprovam acesso ao sistema financeiro.

<a id="evento-mfa-compartilhado"></a>

## Evento compartilhado com o IAM-007 — somente uso de MFA

**Felipe, 03/09/2026 às 20:34:08 UTC, My Signins:** entrada com êxito e `MFA completed in Azure AD`; detalhe de autenticação por notificação de aplicativo móvel. É o evento da terceira linha da tabela acima. No IAM-007, ele demonstra uso, separado das provas de cadastro do método. Os demais logins e o tratamento de senha pertencem ao IAM-006.

## Limitações

- o evento das 20:33:27Z não apresentou uma etapa correspondente no arquivo de detalhes de autenticação;
- a entrada com MFA comprova seu uso, mas não comprova quando o método foi cadastrado;
- cadastro e consulta do método estão documentados no IAM-007;
- IP, UPN, Request ID, Correlation ID e Session ID foram removidos.

[Voltar à sequência de evidências](README.md).

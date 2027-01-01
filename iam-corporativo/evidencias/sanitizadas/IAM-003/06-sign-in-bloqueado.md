# IAM-003 — Nova entrada bloqueada

Depois do desligamento, Carla ainda consegue iniciar uma sessão? Confira o resultado da tentativa e o motivo registrado pelo Entra. Sessões abertas antes da mudança exigem outra verificação.

Fonte privada: `InteractiveSignIns_2026-09-22_2026-09-23.json`, três registros. Um evento corresponde ao userId de Carla, conferido contra seu perfil.

Campo e valor observado:

- **Identidade correlacionada:** EMP0003 — Carla Mendes
- **createdDateTime:** `2026-09-23T20:29:19Z` — 17:29:19 UTC−03:00
- **appDisplayName / resourceDisplayName:** AMC PROD / AMC PROD
- **status.errorCode:** `50057`
- **status.failureReason:** The user account is disabled.
- **authenticationDetails.authenticationMethod:** Password
- **authenticationDetails.authenticationMethodDetail:** Password in the cloud
- **authenticationDetails.succeeded:** false
- **authenticationDetails.authenticationStepResultDetail:** User account is disabled. The account has been disabled by an administrator.

**Resultado:** entrada bloqueada por conta desabilitada, após as alterações auditadas. Não é interpretada como senha incorreta nem como validação bem-sucedida da senha.

## Captura da tentativa bloqueada

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="04-entrada-bloqueada-celular.png">
    <img src="04-entrada-bloqueada.png" alt="Carla: mensagem de conta bloqueada na tentativa de entrada">
  </picture>
</p>

**Prova 04:** mostra Carla e a mensagem de bloqueio. A imagem não tem horário interno; a identificação, o horário e o código da tentativa documentada vêm do log acima. [Abrir a captura inteira](04-entrada-bloqueada.png).

O teste não comprova encerramento de toda sessão anterior ou negação de acesso a arquivo financeiro. Conta desabilitada, sem exclusão. Referência: [AADSTS50057](https://learn.microsoft.com/en-us/troubleshoot/entra/entra-id/app-integration/error-code-aadsts50057-user-account-is-disabled).

SHA256 da fonte privada: `628948E68E48FD9CD43420388754E068B1892B79A7C367F52575D0441EC9AA98`.

[Índice de evidências](README.md).

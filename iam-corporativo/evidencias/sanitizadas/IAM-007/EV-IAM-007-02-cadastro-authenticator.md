# EV-IAM-007-02 — Registro do Microsoft Authenticator

Em que momento o Entra registrou a configuração do Authenticator de Felipe? Use o evento de auditoria para situar o cadastro na sequência de autenticação.

- Ticket: IAM-007
- Identidade: EMP0006 — Felipe Gomes
- Fonte: logs de auditoria do Microsoft Entra ID
- Arquivo bruto: AuditLogs_2026-09-08.csv
- Data da coleta: 2026-09-08
- Armazenamento bruto: cofre local privado
- Horários dos eventos: UTC

## Eventos identificados

- **2026-09-03T20:19:20.4121854Z** · Update user<br>**Propriedade alterada:** StrongAuthenticationPhoneAppDetail<br>**Resultado:** Success
- **2026-09-03T20:19:20.8079706Z** · Update user<br>**Propriedade alterada:** StrongAuthenticationMethod<br>**Resultado:** Success

## Alterações observadas

- **Propriedade:** StrongAuthenticationPhoneAppDetail<br>**Valor anterior:** [] — lista vazia<br>**Novo valor — resumo sanitizado:** Aplicativo identificado como Authenticator; dispositivo “iPhone 12”.
- **Propriedade:** StrongAuthenticationMethod<br>**Valor anterior:** [] — lista vazia<br>**Novo valor — resumo sanitizado:** MethodType 6, Default true; MethodType 7, Default false.

- MethodType 6: notificação do aplicativo, definida como padrão.
- MethodType 7: código de uso único do aplicativo, sem definição como padrão.
- Ator registrado: Azure MFA StrongAuthenticationService.

## Resultado

Inclusão bem-sucedida dos dados do aplicativo e dos métodos na identidade
de EMP0006 em 03/09/2026, às 20:19:20 UTC: notificação como padrão e código
do aplicativo como alternativa.

## Limitações

- Os valores anteriores vazios referem-se às propriedades
  registradas; não comprovam ausência de todo tipo de autenticação.
- O ator identifica o serviço que gravou as alterações,
  não a pessoa que operou o celular.
- Os eventos comprovam alterações no cadastro, não o uso em um login.
- DeviceToken, UPN e identificadores técnicos foram omitidos
  desta versão pública.

[Voltar à sequência de evidências](README.md).

# Cadastrar o MFA é o mesmo que usá-lo?

**Não. São três registros diferentes.** Em 03/09, Felipe cadastrou o Microsoft Authenticator e, cerca de 15 minutos depois, usou o aplicativo para entrar. Em 08/09, a consulta mostrou o método ainda disponível.

**Para o suporte,** ver um método cadastrado não garante que ele foi pedido naquela entrada. Quem responde isso é o evento de entrada.

IAM-007 · Felipe (`EMP0006`) · verificado em **08/09/2026**, sem novo cadastro nem mudança de configuração · [ticket](../../../operacao-itsm/fila-de-tickets.md#iam-007)

## Provas em ordem cronológica

| Etapa | Prova | O que demonstra |
|---|---|---|
| 1. Cadastro — 03/09, 20:19:20 UTC | [02 — Auditoria do cadastro](EV-IAM-007-02-cadastro-authenticator.md) | Duas atualizações bem-sucedidas incluíram dados do aplicativo e dos métodos em propriedades antes vazias. |
| 2. Uso — 03/09, 20:34:08 UTC | [03 — Evento de uso](03-uso-mfa.md) | My Signins com êxito, notificação de aplicativo móvel e `MFA completed in Azure AD`. |
| 3. Estado — consulta em 08/09 | [01 — Método atual](EV-IAM-007-01-metodo-atual.md) | Authenticator utilizável; dispositivo identificado como iPhone 12; notificação como padrão. |

**Limite.** Os registros não mostram uma política que exija MFA em todos os acessos. Os limites de identificação do aparelho, do autor e das propriedades estão em cada prova.

**Continue:** [Por que Felipe não conseguia entrar, se a senha estava certa?](../IAM-006/README.md) · [outras investigações](../../../README.md#investigações-iam) · [voltar ao portfólio](../../../../README.md#iam-corporativo)

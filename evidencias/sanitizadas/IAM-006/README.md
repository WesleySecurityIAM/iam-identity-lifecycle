# IAM-006 — Diagnóstico e recuperação da autenticação de Felipe

Felipe tentou entrar depois de uma intervenção na senha. Qual etapa ainda impede o acesso? Compare os horários dos eventos do Entra e a validação posterior para decidir quando encerrar o incidente.

**A senha passou na validação, mas o Entra interrompeu o login por expiração (`50055`).** Cruzei os detalhes da autenticação e os eventos de entrada de Felipe pelo `Request ID`. Depois da alteração de senha das 20:33:21 UTC de 03/09/2026, os registros confirmam entradas bem-sucedidas. Ticket encerrado em 04/09.

[Cruzar os eventos da senha e da entrada](#1-diagnóstico-e-tratamento--0309-horários-utc) · [Confirmar a recuperação](#2-validação-e-fechamento-original--030409) · [Rever a documentação no ServiceNow](#3-documentação-posterior--1809) · [Limites dos registros](#origem-e-limites)

<a id="linha-do-tempo"></a>

**Como conferir o diagnóstico.** Compare o mesmo evento nas duas primeiras provas. A coluna de êxito nos detalhes vale para a etapa de senha. O status geral da entrada informa se o login terminou. Nos extratos públicos, A, B e C preservam os pares correlacionados pelo `Request ID` na coleta privada.

## 1. Diagnóstico e tratamento — 03/09, horários UTC

| Quando (UTC) | Evento | Prova |
|---|---|---|
| 19:52:21 | Entrada interrompida com 50055 após a validação da senha. | [Interrupção A · status da entrada](EV-IAM-006-01-eventos-50055.md) e [Evento A · validação da senha](EV-IAM-006-02-detalhes-autenticacao.md). |
| 19:55:48–19:58:30 | Três tentativas de alteração recusadas pela política. | [03 — eventos de senha](EV-IAM-006-03-eventos-senha.md). |
| 20:01:38 | Nova interrupção, ainda com senha aceita e 50055. | [Interrupção B · status da entrada](EV-IAM-006-01-eventos-50055.md) e [Evento B · validação da senha](EV-IAM-006-02-detalhes-autenticacao.md). |
| 20:02:07–20:12:18 | Mais duas alterações recusadas; alteração bem-sucedida às 20:12:18. | [03 — eventos de senha](EV-IAM-006-03-eventos-senha.md). |
| 20:14:27 | Recuperação por autoatendimento indisponível para Felipe. | [03 — eventos de recuperação](EV-IAM-006-03-eventos-senha.md). |
| 20:29:54 | Redefinição administrativa concluída. | [03 — Reset password (by admin)](EV-IAM-006-03-eventos-senha.md). |
| 20:32:12 | Entrada ainda interrompida após o reset. | [Interrupção C · status da entrada](EV-IAM-006-01-eventos-50055.md) e [Evento C · validação da senha](EV-IAM-006-02-detalhes-autenticacao.md). |
| 20:33:21 | Alteração de senha concluída pelo usuário. | [03 — última alteração](EV-IAM-006-03-eventos-senha.md). |
| 20:33:27–20:34:08 | Entradas posteriores com êxito, concluindo a validação. | [04 — entradas posteriores](EV-IAM-006-04-login-posterior.md). |

Os extratos não esclarecem por que foi solicitada recuperação/reset após a alteração bem-sucedida das 20:12:18. A sequência registra o êxito posterior.

## 2. Validação e fechamento original — 03–04/09

Na [prova 04](EV-IAM-006-04-login-posterior.md), o êxito das 20:33:27Z vem do log principal, sem etapa correspondente no arquivo de detalhes. Às 20:33:43Z, o primeiro fator foi satisfeito por informação no token. Esse registro não demonstra nova digitação de senha.

Às 20:34:08Z, o log de entrada registrou a conclusão da autenticação multifator no My Signins.

## 3. Documentação posterior — 18/09

[INC0010001 no ServiceNow](servicenow/README.md): quatro capturas da documentação retrospectiva do caso na PDI, sem nova intervenção no Entra. Os SLAs da PDI não medem o atendimento histórico de 03–04/09.

## Origem e limites

Extratos 01–04 sanitizados; logs originais e identificadores de correlação privados. Os resultados comprovam autenticação nos aplicativos listados, sem demonstrar acesso financeiro, cadastro do MFA ou exigência de MFA em todos os acessos.

[Ticket IAM-006](../../../00-operacao-itsm/05-fila-tickets.md#iam-006)

[Roteiro de investigação](../../investigacao-iam.md#login) · [Casos IAM](../../README.md#investigações-iam) · [Portfólio](../../../README.md#iam-corporativo)

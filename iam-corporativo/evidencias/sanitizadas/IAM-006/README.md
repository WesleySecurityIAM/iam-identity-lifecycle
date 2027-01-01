# Por que Felipe não conseguia entrar, se a senha estava certa?

**Porque a senha era aceita, mas estava expirada.** O Entra validava a senha e interrompia a entrada com o código `50055` até Felipe concluir a troca. Depois da alteração das 20:33:21 (UTC) de 03/09/2026, ele entrou. Ticket encerrado em 04/09.

| O que os logs mostraram | O que isso significa |
|---|---|
| Etapa da senha com êxito e entrada com falha `50055` | A senha digitada estava certa. O login parou depois, por expiração. |
| O mesmo `Request ID` nos dois registros | É uma tentativa só, vista por dois logs, e não dois problemas. |
| Entrada interrompida às 20:32:12, depois da redefinição pelo administrador | Redefinir a senha não bastou. Faltava o próprio Felipe fazer a troca. |
| Entradas com êxito a partir das 20:33:27 | Só aqui o incidente podia ser encerrado. |

**O que levo para o atendimento.** Olhar só o status da entrada faria parecer senha errada. Cruzar os dois logs pelo `Request ID` mostra em que etapa a pessoa parou.

<a id="linha-do-tempo"></a>
<a id="1-diagnóstico-e-tratamento--0309-horários-utc"></a>

## Linha do tempo · 03/09/2026, em UTC

| Quando | Evento, com a prova |
|---|---|
| 19:52:21 | Entrada interrompida com `50055` após a validação da senha.<br>[Entrada A](EV-IAM-006-01-eventos-50055.md) e [senha A](EV-IAM-006-02-detalhes-autenticacao.md) |
| 19:55:48 a 19:58:30 | Três tentativas de alteração recusadas pela política.<br>[Eventos de senha](EV-IAM-006-03-eventos-senha.md) |
| 20:01:38 | Nova interrupção, com senha aceita e `50055`.<br>[Entrada B](EV-IAM-006-01-eventos-50055.md) e [senha B](EV-IAM-006-02-detalhes-autenticacao.md) |
| 20:02:07 a 20:12:18 | Mais duas alterações recusadas. Alteração bem-sucedida às 20:12:18.<br>[Eventos de senha](EV-IAM-006-03-eventos-senha.md) |
| 20:14:27 | Recuperação por autoatendimento indisponível para Felipe.<br>[Eventos de recuperação](EV-IAM-006-03-eventos-senha.md) |
| 20:29:54 | Redefinição pelo administrador concluída.<br>[Reset password (by admin)](EV-IAM-006-03-eventos-senha.md) |
| 20:32:12 | Entrada ainda interrompida após a redefinição.<br>[Entrada C](EV-IAM-006-01-eventos-50055.md) e [senha C](EV-IAM-006-02-detalhes-autenticacao.md) |
| 20:33:21 | Alteração de senha concluída por Felipe.<br>[Última alteração](EV-IAM-006-03-eventos-senha.md) |
| 20:33:27 a 20:34:08 | Entradas com êxito, concluindo a validação.<br>[Entradas posteriores](EV-IAM-006-04-login-posterior.md) |

Os extratos não explicam por que uma nova recuperação foi pedida depois da alteração das 20:12:18.

<a id="2-validação-e-fechamento-original--030409"></a>
<a id="3-documentação-posterior--1809"></a>
<a id="origem-e-limites"></a>

<details>
<summary>Validação, documentação no ServiceNow e limites</summary>

- Na [prova 04](EV-IAM-006-04-login-posterior.md), o êxito das 20:33:27Z vem do log principal, sem etapa correspondente no arquivo de detalhes. Às 20:33:43Z, o primeiro fator foi satisfeito por informação no token, o que não demonstra nova digitação de senha. Às 20:34:08Z, o log registrou a conclusão da autenticação multifator no My Signins.
- [INC0010001 no ServiceNow](servicenow/README.md) reúne quatro capturas feitas em 18/09 para documentar o caso em uma instância de estudo, sem nova intervenção no Entra. Os SLAs mostrados ali não medem o atendimento de 03–04/09.
- Nos extratos públicos, A, B e C preservam os pares ligados pelo `Request ID`. Os logs originais e os identificadores ficam privados.
- Os resultados comprovam a autenticação nos aplicativos listados. Não demonstram acesso financeiro, cadastro do MFA ou exigência de MFA em todos os acessos.

</details>

**Continue:** [ticket IAM-006](../../../operacao-itsm/fila-de-tickets.md#iam-006) · [outros problemas de acesso](../../../investigacao-iam.md#login) · [voltar ao portfólio](../../../../README.md#iam-corporativo)

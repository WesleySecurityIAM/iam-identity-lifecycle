# Por que Felipe não conseguia entrar, se a senha estava certa?

IAM corporativo · **Login no Microsoft Entra ID**

**Porque ela estava expirada.** O Entra aceitava a senha e parava a entrada com o código `50055`, até Felipe concluir a troca. Depois disso, ele entrou.

## Como saber que não era senha errada?

**Comparando dois registros da mesma tentativa, ligados pelo `Request ID`:**

- **O da senha deu certo.** A senha digitada estava correta.
- **O da entrada falhou,** com `50055`. O login parou depois da senha, por expiração.

Quem olhasse só o resultado da entrada acharia que a senha estava errada.

## Redefinir a senha resolveu?

**Não. Ainda faltava Felipe fazer a troca.** Depois da redefinição pelo administrador, a entrada parou de novo, às 20:32:12. Ele trocou a senha às 20:33:21 e entrou às 20:33:27. Só aí o caso podia ser encerrado.

<a id="linha-do-tempo"></a>
<a id="1-diagnóstico-e-tratamento--0309-horários-utc"></a>
<a id="linha-do-tempo--03092026-em-utc"></a>
<a id="2-validação-e-fechamento-original--030409"></a>
<a id="3-documentação-posterior--1809"></a>
<a id="origem-e-limites"></a>

<details>
<summary><b>Para a equipe técnica: o que aconteceu, minuto a minuto?</b> Nove momentos de 03/09/2026, com a prova de cada um.</summary>

<br>

Horários em UTC. O [ticket IAM-006](../../../operacao-itsm/fila-de-tickets.md#iam-006) foi encerrado em 04/09.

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

**Validação e limites**

- Na [prova 04](EV-IAM-006-04-login-posterior.md), o êxito das 20:33:27Z vem do log principal, sem etapa correspondente no arquivo de detalhes. Às 20:33:43Z, o primeiro fator foi satisfeito por informação no token, o que não demonstra nova digitação de senha. Às 20:34:08Z, o log registrou a conclusão da autenticação multifator no My Signins.
- [INC0010001 no ServiceNow](servicenow/README.md) reúne quatro capturas feitas em 18/09 para documentar o caso em uma instância de estudo, sem nova intervenção no Entra. Os SLAs mostrados ali não medem o atendimento de 03–04/09.
- Nos extratos públicos, A, B e C preservam os pares ligados pelo `Request ID`. Os logs originais e os identificadores ficam privados.
- Os resultados comprovam a autenticação nos aplicativos listados. Não demonstram acesso financeiro, cadastro do MFA ou exigência de MFA em todos os acessos.

</details>

**Continue:** [tirar o grupo corta a leitura com a conexão aberta?](../IAM-009/README.md) · [voltar ao portfólio](../../../../README.md#iam-corporativo)

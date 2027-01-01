# Por que Isabela lê o relatório e Ana não?

**Porque entrar e ter permissão são decisões diferentes.** O Microsoft Entra ID reconheceu as duas contas. O Flask entregou o relatório financeiro a Isabela e negou a leitura a Ana, porque só Isabela está configurada como leitora.

Teste de 14/12/2026, com contas corporativas fictícias, repetido sem roteiro e com o mesmo resultado. É um caso de funcionários, separado das contas de clientes do CIAM-001.

**Prefere começar pela técnica?** A regra e o código estão em [Onde o servidor decidiu?](#onde-o-servidor-decidiu)

## Mesma leitura, duas decisões

A aplicação, a rota `GET /relatorio` e a regra ficaram iguais. Só a conta mudou, em sessões distintas. As duas viram as boas-vindas com o próprio nome.

| Conta de teste | Esperado e observado |
|---|---|
| **Isabela** · pode ler | **Esperado:** Permitir<br>**Observado nas duas rodadas:** `200` e conteúdo do relatório |
| **Ana** · sem permissão | **Esperado:** Negar<br>**Observado nas duas rodadas:** `403` e só a mensagem de acesso negado |

**Diagnóstico.** O retorno do Entra e a página inicial funcionaram nas duas sessões. A diferença só apareceu no relatório. Contar o `403` de Ana como falha de login distorceria o indicador de autenticação e mandaria o chamado para a equipe errada.

<details>
<summary>Extrato do log nos dois testes</summary>

Horários de São Paulo (UTC−03:00). Cada bloco começa no retorno do Entra e termina na primeira consulta. A ordem dos testes e a conta exibida no navegador identificam os blocos. O log sanitizado não contém o nome do usuário.

```text
Isabela
2026-12-14T13:48:12-03:00 GET /redirect 302
2026-12-14T13:48:12-03:00 GET / 200
2026-12-14T13:48:18-03:00 GET /relatorio 200

Ana
2026-12-14T14:14:24-03:00 GET /redirect 302
2026-12-14T14:14:24-03:00 GET / 200
2026-12-14T14:14:29-03:00 GET /relatorio 403
```

</details>

<a id="login-e-sessão"></a>

## Como as duas entraram?

**Pelo Microsoft Entra ID, do mesmo jeito.** O Entra confirmou a identidade, e o Flask guardou os dados na sessão do servidor. O navegador envia só o cookie `session`, que aponta para essa sessão. **A permissão para ler o relatório é conferida a cada consulta.**

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="login-entra-flask-celular.svg">
    <img src="login-entra-flask.svg" alt="O login pelo Microsoft Entra ID em quatro passos. A pessoa abre a aplicação, e o Flask manda para o login. O Entra confirma quem ela é, e a senha não passa pelo Flask. O Flask troca o código pela confirmação, direto entre os servidores. O Flask abre a sessão e dá as boas-vindas. Isabela e Ana chegaram até aqui. Falta decidir quem pode ler o relatório.">
  </picture>
</p>

## Onde o servidor decidiu?

**Na hora de comparar a conta.** O Flask confere **dois identificadores juntos**: o do diretório (`tid`) e o da conta dentro dele (`oid`). As duas estão no mesmo diretório, mas só a conta de Isabela está liberada.

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="leitura-relatorio-celular.svg">
    <img src="leitura-relatorio.svg" alt="Isabela e Ana entraram e pedem o mesmo relatório. O servidor faz duas perguntas. É do diretório da empresa? As duas são, do Diretório 1. É a conta liberada para ler? Isabela, com a Conta 7, é, e o relatório abre, com 200. Ana, com a Conta 8, não é, e o relatório não abre, com 403. Os números são fictícios.">
  </picture>
</p>

**Por que conferir os dois?** Se a aplicação olhasse só o diretório, as duas passariam. Se olhasse só a conta, aceitaria também a Conta 7 de outro diretório. [Microsoft Learn · Identificação por `tid` e `oid`](https://learn.microsoft.com/en-us/entra/identity-platform/claims-validation)

<a id="como-a-regra-funciona-no-código"></a>

<details>
<summary>Código da rota em Python</summary>

`B2_LEITOR_RELATORIO`, em `app_config.py`, guarda o par autorizado. A cada `GET /relatorio`, `@auth.login_required` exige uma sessão autenticada e entrega os dados da pessoa em `context["user"]`. Se o par for diferente do configurado, a função responde `403` antes de entregar o conteúdo.

```python
@app.get("/relatorio")
@auth.login_required
def relatorio(*, context):
    usuario = context["user"]
    identidade = (usuario.get("tid"), usuario.get("oid"))
    if identidade != app.config["B2_LEITOR_RELATORIO"]:
        return Response(
            "Acesso negado. Sua conta está autenticada, mas não tem permissão de leitura.",
            status=403,
            mimetype="text/plain",
            headers={"Cache-Control": "no-store"},
        )
    return Response(
        "Relatório fictício do B2\n\nÁrea: Financeiro\nSituação: revisão concluída.\n",
        mimetype="text/plain",
        headers={"Cache-Control": "no-store"},
    )
```

</details>

<a id="verificação-da-regra-com-identidades-simuladas"></a>

## E se um dos dois identificadores mudar?

**A leitura é negada.** Com apoio de IA, testei a mesma rota com o cliente de testes do Flask, mudando um campo por vez.

| Diretório e conta | O que mudou | Esperado e observado |
|---|---|---|
| 1 e 7 | Nada, é o par autorizado | `200` |
| 1 e 8 | Outra conta | `403` |
| 2 e 7 | Outro diretório | `403` |
| Sem diretório, 7 | Falta `tid` | `403` |
| 1, sem conta | Falta `oid` | `403` |

Nas quatro negativas, a resposta trouxe apenas a mensagem de acesso negado. As cinco usaram `Cache-Control: no-store`. Esses testes cobrem a regra de leitura. A integração com o Entra foi verificada nas duas entradas pelo navegador.

<a id="como-conferi-o-login-a-sessão-e-a-saída"></a>

<details>
<summary>Como conferi o login, a sessão e a saída</summary>

| Etapa do login OIDC | Evidência e interpretação |
|---|---|
| Navegador → Entra · `/authorize` | Observei a tela de entrada do Entra. O aplicativo usa Authorization Code com PKCE S256. |
| Navegador → Flask · `/redirect` | O log registrou o retorno e um `302`. Confirmei o resultado final pela página protegida com o nome de cada conta. |
| Flask → Entra · `POST /token` | Conferi no código da biblioteca o envio do código, do Client ID, do valor do segredo do aplicativo e do verificador PKCE ao Entra. Essa troca ocorre entre servidores. A biblioteca usa os dados do ID token para identificar a pessoa na sessão. |

| Verificação | Resultado e limite |
|---|---|
| Reabrir a página com a sessão ativa | As boas-vindas permaneceram. O Flask-Session guarda os dados no servidor e usa o identificador do cookie `session` para encontrá-los. No HTTP local observei `HttpOnly` e ausência de `SameSite` explícito. O teste não cobre HTTPS. |
| Sair e voltar à rota protegida | Às 10:49:35, `GET /logout` retornou `302`. Ao reabrir a rota, o navegador voltou ao Entra antes de exibir o conteúdo privado. |
| Comparar uma nova entrada antes e depois da saída | Em teste separado, com o portal aberto, selecionei a conta e entrei sem repetir senha ou MFA (SSO). Após a saída, o endpoint do Entra respondeu `200` e a nova entrada pediu senha. A aba do portal ainda mostrava a conta após recarregar. Não foi possível concluir que todas as sessões foram encerradas. |

</details>

**Limites.** A regra libera uma única conta corporativa. O encerramento de todas as sessões do Entra ficou indeterminado, e o teste rodou em HTTP local.

**Referências:** [amostra Flask da Microsoft](https://github.com/Azure-Samples/ms-identity-python-webapp) · [Authorization Code e PKCE](https://learn.microsoft.com/pt-br/entra/identity-platform/v2-oauth2-auth-code-flow) · [sessão no servidor](https://flask-session.readthedocs.io/en/latest/introduction.html) · [saída OIDC](https://learn.microsoft.com/pt-br/entra/identity-platform/v2-protocols-oidc#send-a-sign-out-request)

**Continue:** [a mesma regra para clientes, por empresa](../../00-CIAM-001/04-engenharia-iam-ciam/autorizacao-por-empresa.md) · [voltar ao portfólio](../../README.md#entra-flask)

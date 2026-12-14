# CIAM-001 · Duas contas entraram. Por que só uma viu o relatório?

**Etapa concluída em 14/12/2026** · Autenticação, sessão e autorização em uma aplicação Python/Flask com contas corporativas de teste no Microsoft Entra ID.

Isabela e Ana viram as boas-vindas com o próprio nome. Só a Isabela recebeu o relatório. Para investigar a queixa “entrei, mas não consigo ver o relatório”, conferi primeiro até onde cada pessoa chegou. As respostas passaram a ser diferentes quando o Flask verificou quem podia ler o documento.

**Jornada PJ em andamento** · [Recuperação de acesso após troca de aparelho](../../../00-operacao-itsm/CIAM-001-recuperacao-de-acesso-pj.md)

## Login e sessão

**1. Como o Flask reconheceu as duas pessoas?** O Microsoft Entra confirmou a identidade de cada uma. O Flask guardou os dados de identidade na sessão do servidor. As duas contas percorreram este caminho em sessões distintas.

![Login em seis etapas. O Entra autentica a pessoa, o navegador volta com o código e o Flask o troca por tokens e associa a identidade à sessão.](login-entra-flask.svg)

Ao recarregar a página, o navegador envia o cookie `session`. O Flask usa o identificador desse cookie para localizar a sessão no servidor. **A autorização para ler o relatório é verificada a cada consulta.**

## Onde o servidor decidiu

**2. Quem pode ler o relatório?** No arquivo `app_config.py`, configurei a Isabela como única leitora em `B2_LEITOR_RELATORIO`. A permissão vale para a consulta `GET /relatorio`. Ana também pode entrar na aplicação.

Para reconhecer a leitora, o Flask compara **dois identificadores juntos**. Em Python, a rota agrupa esses valores na ordem `(tid, oid)`. Essa estrutura chama-se *tupla*.

| Posição no par | Pergunta | Isabela | Ana |
|---|---|---|---|
| Primeiro valor · `tid` | Em qual diretório do Entra está a conta? | Diretório 1 | Diretório 1 |
| Segundo valor · `oid` | Qual é a conta dentro desse diretório? | **Conta 7** | **Conta 8** |

No exemplo, a regra permite **(Diretório 1, Conta 7)**. Usei números fictícios para representar os identificadores das contas e dos diretórios.

![Decisão de leitura. O Flask permite a Conta 7 da Isabela no Diretório 1 e nega a Conta 8 da Ana no mesmo diretório.](leitura-relatorio.svg)

**Por que conferir os dois?** Se a aplicação verificasse apenas o diretório, as duas passariam. Se verificasse apenas o número da conta, aceitaria também a Conta 7 do Diretório 2 no exemplo simulado. O servidor só libera a leitura quando os dois valores estão presentes e coincidem com os da configuração. [Microsoft Learn · Identificação por `tid` e `oid`](https://learn.microsoft.com/en-us/entra/identity-platform/claims-validation)

### Como a regra funciona no código

1. Ao iniciar, o Flask carrega a configuração de `app_config.py` com `app.config.from_object(app_config)`.
2. A cada `GET /relatorio`, o decorador `@auth.login_required` exige uma sessão autenticada. A biblioteca fornece à rota os dados da pessoa em `context["user"]`.
3. A função monta a tupla `(tid, oid)`. O operador `!=` significa “diferente”. Se a tupla divergir de `B2_LEITOR_RELATORIO`, a função encerra a requisição com `403` antes de entregar o conteúdo. A rota é somente de leitura.

<details>
<summary>Ver o código da rota em app.py</summary>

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

## Mesma leitura, duas decisões

Mantive a aplicação, a operação `GET /relatorio`, o relatório fictício e a regra de acesso. Alternei a conta em sessões distintas. Em cada uma, conferi a identidade na página de boas-vindas, abri a rota e comparei a resposta exibida com o log do Flask.

| Conta de teste | Esperado | Observado no navegador | Reteste sem roteiro |
|---|---|---|---|
| Isabela · leitora configurada | Permitir | `200` e conteúdo do relatório | `200` |
| Ana · sem permissão | Negar | `403` e apenas a mensagem de acesso negado, sem o relatório | `403` |

**Extrato do primeiro teste.** Horários de São Paulo (UTC−03:00). Cada bloco começa no retorno do Entra e termina na primeira consulta. A ordem dos testes e a conta exibida no navegador identificam os blocos. O log sanitizado não contém o nome do usuário. O reteste da última coluna foi anotado separadamente.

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

### Verificação da regra com identidades simuladas

Com apoio do Codex, testei a mesma rota com o cliente de testes do Flask. Em cada cenário, simulei a identidade que a biblioteca entregaria à rota. Isso permitiu alterar um único campo por vez e conferir o corpo de cada resposta.

| Diretório | Conta | Condição testada | Esperado | Observado | Relatório entregue? |
|---|---|---|---|---|---|
| 1 | 7 | Par autorizado | 200 | 200 | Sim |
| 1 | 8 | Outra conta | 403 | 403 | Não |
| 2 | 7 | Outro diretório | 403 | 403 | Não |
| Ausente | 7 | Falta `tid` | 403 | 403 | Não |
| 1 | Ausente | Falta `oid` | 403 | 403 | Não |

As cinco respostas usaram `text/plain` e `Cache-Control: no-store`. Nas quatro negativas, a resposta trouxe apenas a mensagem de acesso negado. Os testes simulados cobrem a regra de leitura. A integração com o Entra foi verificada nas duas entradas pelo navegador.

### Como conferi o login, a sessão e a saída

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

## Decisão para a jornada PJ

- **Indicadores.** Registrar entrada concluída e consulta negada como eventos distintos. Contar a negativa da Ana como falha de login distorceria a taxa. As duas contas são casos de teste, sem estimativa de conversão de clientes.
- **Hipótese para testar.** Uma mensagem que explique quem precisa agir pode evitar que o operador tente trocar a senha quando aguarda liberação. No protótipo, observar a primeira ação sem dar pistas e depois perguntar como ele retomaria o acesso.
- **Critério de aceite planejado.** Mesmo com sessão válida, a aplicação deve negar a leitura após a retirada do vínculo com a empresa, sem expor o relatório. Manter uma leitura autorizada como controle.

O laboratório corporativo usou um leitor fixo. A recuperação em aparelho novo, o isolamento entre empresas, a retirada de vínculo e a comparação de indicadores em Excel e SQL pertencem à próxima etapa do [CIAM-001](../../../00-operacao-itsm/CIAM-001-recuperacao-de-acesso-pj.md#critérios-de-aceite-e-provas).

**Referências técnicas** · [Amostra Flask da Microsoft](https://github.com/Azure-Samples/ms-identity-python-webapp) · [Authorization Code e PKCE](https://learn.microsoft.com/pt-br/entra/identity-platform/v2-oauth2-auth-code-flow) · [Sessão no servidor](https://flask-session.readthedocs.io/en/latest/introduction.html) · [Saída OIDC](https://learn.microsoft.com/pt-br/entra/identity-platform/v2-protocols-oidc#send-a-sign-out-request)

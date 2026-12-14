# CIAM-001 · Login concluído, leitura negada

[Voltar ao caso de recuperação PJ](../../../00-operacao-itsm/CIAM-001-recuperacao-de-acesso-pj.md) · **14/12/2026** · Laboratório com contas corporativas de teste no Microsoft Entra ID e uma aplicação Python/Flask local.

**A Ana conseguiu entrar. Por que não viu o relatório?** Comparei duas contas autenticadas na mesma rota. Só a Isabela tinha permissão de leitura. O Flask entregou o relatório à Isabela e recusou a consulta da Ana, como previsto. Repeti a comparação sem roteiro e obtive as mesmas respostas.

Para investigar um relato de “não consigo acessar”, eu começaria pela última etapa concluída. Aqui, pedir uma nova senha à Ana repetiria uma etapa que já funcionou. A próxima verificação é se a pessoa deveria ter acesso ao recurso solicitado.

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

## Onde o servidor decidiu

O decorador `@auth.login_required` exige uma identidade autenticada. A cada leitura, a rota compara o diretório (`tid`) e o objeto do usuário (`oid`) da sessão com o par configurado para o leitor. Se faltar um desses dados ou o par divergir, a função retorna antes de entregar o relatório. A operação é somente de leitura.

<details>
<summary>Ver o trecho da rota e as verificações locais com identidades simuladas</summary>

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

Em uma checagem local adicional com apoio do Codex, o cliente de teste do Flask usou identidades simuladas na saída da biblioteca. O par esperado recebeu `200`. Outra conta no mesmo diretório, outro diretório com o mesmo `oid` fictício, ausência de `tid` e ausência de `oid` produziram `403` sem o conteúdo financeiro. As cinco respostas usaram `text/plain` e `Cache-Control: no-store`. Essa checagem isola a regra da rota. Os dois logins da tabela foram realizados no navegador com o Entra.

</details>

## Login e sessão

```mermaid
sequenceDiagram
    participant N as Navegador
    participant F as Flask
    participant E as Microsoft Entra ID
    N->>F: GET / sem sessão autenticada
    F-->>N: Inicia a entrada
    N->>E: GET /authorize com desafio PKCE
    E-->>N: Retorno após autenticação
    N->>F: GET /redirect com código
    F->>E: POST /token com código, credencial do cliente e verificador PKCE
    E-->>F: Resposta com ID token
    F->>F: Associa a identidade à sessão
    F-->>N: 302 para /
    N->>F: GET / com cookie da sessão
    F-->>N: 200 e boas-vindas
    N->>F: GET /relatorio
    F->>F: Verifica o leitor autorizado
    F-->>N: 200 com relatório ou 403 sem relatório
```

**Como verifiquei o fluxo.** Observei a ida ao Entra no navegador, o retorno no log e o conteúdo da página protegida. O `302` isolado só indica redirecionamento. A troca em `/token` ocorre entre servidores. Conferi no código da biblioteca o fluxo OIDC com Authorization Code e PKCE S256 para o cliente confidencial. Não capturei tokens.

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

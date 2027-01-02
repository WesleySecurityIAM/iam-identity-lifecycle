# Quem confirma a identidade e quem decide a leitura?

Regras de IAM/CIAM · **Autenticação**

**O Keycloak confirma quem é a pessoa. O servidor decide o que ela pode ler.** O primeiro momento é a autenticação. O segundo é a autorização.

<a id="1-e-2--da-entrada-à-sessão"></a>
<a id="da-entrada-à-sessão"></a>

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="login-em-tres-passos-celular.png">
    <img src="login-em-tres-passos.png" width="760" alt="A aplicação nunca vê a senha. Um, a pessoa digita a senha na tela do Keycloak, e não na aplicação. Dois, o Keycloak confirma quem é e manda um código para a aplicação, e não a senha. Três, a aplicação abre a sessão. Ela já sabe quem entrou, e falta decidir o que essa pessoa pode ler.">
  </picture>
</p>

**Para Produto,** separar os dois momentos evita tratar uma falta de permissão como falha de login. Cada caso pede uma orientação diferente na tela.

<details>
<summary><b>Para a equipe técnica: quais são os seis passos do login?</b></summary>

<br>

O login usa OpenID Connect (OIDC), com código de autorização e PKCE.

1. A pessoa pede para entrar.
2. O Flask manda o navegador para a tela de login do Keycloak.
3. A pessoa digita a senha no Keycloak. Ela não passa pelo Flask.
4. O navegador leva um código de volta ao Flask.
5. Direto entre os servidores, o Flask troca o código pelos tokens. O ID token confirma quem entrou.
6. O Flask confere a resposta e abre a sessão. Falta decidir o que essa pessoa pode ler.

A troca do passo 5 acontece entre os servidores porque o cliente é confidencial. O retorno chega a `/oidc/callback`, e a Authlib confere o ID token. O cookie só aponta para a sessão guardada no servidor.

</details>

<details>
<summary><b>Para a equipe técnica: o que cada proteção evita?</b></summary>

<br>

- **`state`** evita aceitar o retorno de um login que não começou nesta sessão.
- **PKCE com `S256`** evita usar um código interceptado sem o segredo criado no início do login.
- **`nonce` no ID token** evita aceitar um ID token criado para outro login.
- **Assinatura, emissor, público e prazo do ID token** evitam aceitar um token alterado, de outro provedor, feito para outra aplicação ou vencido.
- **Novo identificador de sessão após o login** evita continuar com uma sessão que já existia antes da entrada.

</details>

<a id="3--da-sessão-ao-relatório"></a>
<a id="da-sessão-ao-relatório"></a>
<a id="por-que-consultar-a-permissão-a-cada-leitura"></a>

## E depois que a pessoa entrou?

**Começa a autorização.** O servidor reconhece a conta pelo emissor e pelo identificador do token (`iss` e `sub`), e não pelo e-mail, que pode mudar. Depois, confere [três coisas antes de abrir o relatório](regra-de-leitura.md), a cada leitura.

**Limite.** O relatório é uma rota da aplicação com sessão. Uma API separada, que valide access tokens, está fora desta prova.

**Referências:** [OIDC Core · fluxo de código](https://openid.net/specs/openid-connect-core-1_0.html#CodeFlowSteps) · [RFC 9700 · PKCE](https://www.rfc-editor.org/rfc/rfc9700.html#section-2.1.1)

**Continue:** [a pessoa pode ler os dados dessa empresa?](autorizacao-por-empresa.md) · [voltar ao portfólio](../../README.md#engenharia-ciam)

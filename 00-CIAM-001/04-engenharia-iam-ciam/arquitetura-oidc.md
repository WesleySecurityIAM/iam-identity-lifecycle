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

<a id="3--da-sessão-ao-relatório"></a>
<a id="da-sessão-ao-relatório"></a>
<a id="por-que-consultar-a-permissão-a-cada-leitura"></a>

## E depois que a pessoa entrou?

**Começa a autorização.** O servidor reconhece a conta por um código fixo, e não pelo e-mail, que pode mudar. Depois, confere [três coisas antes de abrir o relatório](regra-de-leitura.md), a cada leitura.

## Isso foi testado?

**Sim, em [sete testes no navegador](login-keycloak/README.md#resultados-no-navegador).** Entre eles, a senha errada, a conta fora do cadastro e o vínculo retirado.

<details>
<summary><b>Para a equipe técnica: como é o login, passo a passo?</b> São seis passos, com a proteção de cada um.</summary>

<br>

O login usa OpenID Connect (OIDC), com código de autorização e PKCE.

1. **A pessoa pede para entrar.** O Flask manda o navegador para a tela de login do Keycloak.
2. **Ela digita a senha no Keycloak.** A senha não passa pelo Flask.
3. **O navegador leva um código de volta ao Flask.** O `state` barra um retorno que não começou nesta sessão.
4. **O Flask troca o código pelos tokens,** direto entre os servidores. Com o PKCE (`S256`), um código roubado não serve sem o segredo criado no início.
5. **O Flask confere o ID token.** Assinatura, emissor, público e prazo barram um token alterado, de outro provedor, feito para outra aplicação ou vencido. O `nonce` barra o de outro login.
6. **A sessão começa, com um identificador novo.** Assim, a de antes do login não continua valendo. O cookie só aponta para a sessão, que fica no servidor.

O cliente é confidencial, e a Authlib confere o ID token. A conta é reconhecida pelo emissor e pelo identificador dela (`iss` e `sub`).

**Limite.** O relatório é uma rota da aplicação, com sessão. Uma API separada, que valide access tokens, está fora desta prova.

**Referências:** [OIDC Core · fluxo de código](https://openid.net/specs/openid-connect-core-1_0.html#CodeFlowSteps) · [RFC 9700 · PKCE](https://www.rfc-editor.org/rfc/rfc9700.html#section-2.1.1)

</details>

**Continue:** [a pessoa pode ler os dados dessa empresa?](autorizacao-por-empresa.md) · [voltar ao portfólio](../../README.md#engenharia-ciam)

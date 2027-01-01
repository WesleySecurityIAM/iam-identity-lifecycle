# Quem confirma a identidade e quem decide a leitura?

[Base técnica](../../README.md#autenticacao) · **Autenticação**

**O Keycloak confirma quem é o operador. O Flask decide, a cada leitura, se ele pode ver aquele relatório agora.** A primeira parte é autenticação. A segunda é autorização.

**Para Produto,** separar os dois momentos evita tratar uma recusa de permissão como falha de login. Cada um pede uma orientação diferente. Os diagramas mostram o desenho do laboratório, e as respostas reais estão na [prova do navegador](login-keycloak/README.md).

<a id="1-e-2--da-entrada-à-sessão"></a>

## Da entrada à sessão

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="fluxo-oidc-celular.svg">
    <img src="fluxo-oidc.svg" alt="O login em seis passos. Um, a pessoa pede para entrar. Dois, o Flask manda para a tela de login. Três, a pessoa digita a senha no Keycloak, e a senha não passa pelo Flask. Quatro, o navegador leva um código de volta. Cinco, direto entre os servidores, o Flask troca o código pela confirmação de quem entrou. Seis, o Flask confere a resposta e abre a sessão. Falta decidir o que essa pessoa pode ler.">
  </picture>
</p>

O login usa OpenID Connect (OIDC) com código de autorização e PKCE. O navegador só leva o código até o Flask. A troca do código por tokens acontece entre os servidores, porque o cliente é confidencial.

| Proteção | O que ela evita |
|---|---|
| `state` | Aceitar o retorno de um login que não começou nesta sessão. |
| PKCE com `S256` | Usar um código interceptado sem o segredo criado no início do login. |
| `nonce` no ID token | Aceitar um ID token criado para outro login. |
| Assinatura, emissor, público e prazo do ID token | Aceitar um token alterado, de outro provedor, feito para outra aplicação ou vencido. |
| Novo identificador de sessão após o login | Continuar com uma sessão que já existia antes da entrada. |

O retorno chega a `/oidc/callback`, e a Authlib confere o ID token. O cookie só aponta para a sessão guardada no servidor. [O registro do operador A](login-keycloak/README.md#propria-empresa) mostra a sessão criada e a leitura permitida.

<a id="3--da-sessão-ao-relatório"></a>

## Da sessão ao relatório

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="decisao-leitura-celular.svg">
    <img src="decisao-leitura.svg" alt="Quatro perguntas antes de o relatório abrir. Na primeira resposta não, o pedido para. A pessoa entrou na conta? Se não, falta entrar, com a resposta 401. Ela está no cadastro e pode ler relatórios? Se não, falta a liberação para ler, 403. Ela tem vínculo ativo com a empresa do relatório? Se não, falta o vínculo, 403. Este celular está autorizado para ela? Se não, falta liberar o celular, 403. Com quatro respostas sim, o relatório abre, com a resposta 200.">
  </picture>
</p>

O servidor reconhece o operador pelo emissor e pelo identificador do token (`iss` e `sub`), e não pelo e-mail, que pode mudar. A empresa vem do cadastro do relatório. No laboratório, vínculos e aparelhos ficam em memória.

## Por que consultar a permissão a cada leitura

| Opção | Ganho e custo |
|---|---|
| **Consultar a cada leitura** (escolhida) | **Ganho:** A retirada vale na leitura seguinte, como no [teste do vínculo retirado](autorizacao-por-empresa.md#vinculo).<br>**Custo:** Se o cadastro estiver em outro sistema, cada leitura demora mais e depende de ele estar disponível. |
| **Guardar a permissão no login** | **Ganho:** Menos consultas.<br>**Custo:** A pessoa pode continuar lendo depois de perder o direito. |

Aqui a primeira opção protege melhor. O relatório é de uma empresa cliente, e uma leitura indevida pesa mais do que uma consulta extra.

**Limite.** O relatório é uma rota da aplicação com sessão. Uma API separada, que valide access tokens, está fora desta prova. A aplicação corporativa com [Entra ID](../../iam-corporativo/autenticacao-e-autorizacao/README.md#login-e-sessão) usa outra população e outro emissor.

**Referências:** [OIDC Core · fluxo de código](https://openid.net/specs/openid-connect-core-1_0.html#CodeFlowSteps) · [RFC 9700 · PKCE](https://www.rfc-editor.org/rfc/rfc9700.html#section-2.1.1) · [OWASP · autorização por requisição](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html#validate-the-permissions-on-every-request)

**Continue:** [quem pode aprovar o pedido?](alcada-na-confirmacao.md) · [outras causas de recusa](README.md)

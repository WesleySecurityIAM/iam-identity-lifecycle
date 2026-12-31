# Quem confirma a identidade e quem decide a leitura?

[Base técnica](../../README.md#autenticacao) · **Autenticação**

**O Keycloak confirma quem é o operador. O Flask decide, a cada leitura, se ele pode ver aquele relatório agora.** A primeira parte é autenticação. A segunda é autorização.

**Para Produto,** separar os dois momentos evita tratar uma recusa de permissão como falha de login. Cada um pede uma orientação diferente. Os diagramas mostram o desenho do laboratório, e as respostas reais estão na [prova do navegador](login-keycloak/README.md).

## 1 e 2 · Da entrada à sessão

![Na primeira fase, o navegador segue os redirecionamentos entre Flask e Keycloak. Na segunda, o Flask envia o código e o verificador PKCE ao Keycloak, valida o ID token e cria a sessão.](fluxo-oidc.svg)

O login usa OpenID Connect (OIDC) com código de autorização e PKCE. O navegador só leva o código até o Flask. A troca do código por tokens acontece entre os servidores, porque o cliente é confidencial.

| Proteção | O que ela evita |
|---|---|
| `state` | Aceitar o retorno de um login que não começou nesta sessão. |
| PKCE com `S256` | Usar um código interceptado sem o segredo criado no início do login. |
| `nonce` no ID token | Aceitar um ID token criado para outro login. |
| Assinatura, emissor, público e prazo do ID token | Aceitar um token alterado, de outro provedor, feito para outra aplicação ou vencido. |
| Novo identificador de sessão após o login | Continuar com uma sessão que já existia antes da entrada. |

O retorno chega a `/oidc/callback`, e a Authlib confere o ID token. O cookie só aponta para a sessão guardada no servidor. [O registro do operador A](login-keycloak/README.md#propria-empresa) mostra a sessão criada e a leitura permitida.

## 3 · Da sessão ao relatório

![Com sessão válida, o Flask consulta o operador, a permissão de leitura, o vínculo com a empresa do relatório e o estado do aparelho. O primeiro requisito ausente interrompe a leitura.](decisao-leitura.svg)

O servidor reconhece o operador pelo emissor e pelo identificador do token (`iss` e `sub`), e não pelo e-mail, que pode mudar. A empresa vem do cadastro do relatório. No laboratório, vínculos e aparelhos ficam em memória.

## Por que consultar a permissão a cada leitura

| Opção | Ganho | Custo |
|---|---|---|
| **Consultar a cada leitura** (escolhida) | A retirada vale na leitura seguinte, como no [teste do vínculo retirado](autorizacao-por-empresa.md#vinculo). | Se o cadastro estiver em outro sistema, cada leitura demora mais e depende de ele estar disponível. |
| **Guardar a permissão no login** | Menos consultas. | A pessoa pode continuar lendo depois de perder o direito. |

Aqui a primeira opção protege melhor. O relatório é de uma empresa cliente, e uma leitura indevida pesa mais do que uma consulta extra.

**Limite.** O relatório é uma rota da aplicação com sessão. Uma API separada, que valide access tokens, está fora desta prova. A aplicação corporativa com [Entra ID](../../iam-corporativo/autenticacao-e-autorizacao/README.md#login-e-sessão) usa outra população e outro emissor.

**Referências:** [OIDC Core · fluxo de código](https://openid.net/specs/openid-connect-core-1_0.html#CodeFlowSteps) · [RFC 9700 · PKCE](https://www.rfc-editor.org/rfc/rfc9700.html#section-2.1.1) · [OWASP · autorização por requisição](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html#validate-the-permissions-on-every-request)

**Continue:** [quem pode aprovar o pedido?](alcada-na-confirmacao.md) · [outras causas de recusa](README.md)

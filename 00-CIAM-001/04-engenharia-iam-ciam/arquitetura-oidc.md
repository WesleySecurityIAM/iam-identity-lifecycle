# Onde termina o login e começa a autorização?

Se o operador relata que “não consegue entrar”, em qual sistema a equipe deve começar a investigação? Siga as setas do navegador até o relatório para distinguir uma dificuldade no retorno do login de uma recusa de leitura. Os diagramas explicam o desenho do laboratório. As respostas da aplicação ficam na prova de execução.

**O Keycloak confirma a identidade. O Flask decide se aquele operador pode ler aquele relatório agora.** O cliente OIDC é uma aplicação web com backend confidencial. O navegador leva o código de autorização ao Flask. A troca por tokens acontece entre servidores.

**Para Produto.** Separar os dois momentos evita classificar um bloqueio de permissão como falha de login. Cada etapa pede uma orientação e uma investigação diferentes.

## 1 e 2 · Da entrada à sessão

![Na primeira fase, o navegador segue os redirecionamentos entre Flask e Keycloak. Na segunda, o Flask envia o código e o verificador PKCE ao Keycloak, valida o ID token e cria a sessão.](fluxo-oidc.svg)

O retorno chega a `/oidc/callback`. A Authlib correlaciona `state` com o login iniciado. O PKCE associa o código ao verificador cujo desafio `S256` foi enviado no início. A biblioteca processa o ID token com o emissor e o público esperados. Depois, o Flask renova o identificador da sessão e redireciona para `/sessao`.

O cookie referencia a sessão no servidor. [O extrato de L01](../login-clientes/README.md#extrato-sanitizado-do-login-e-de-l01) mostra a sessão reconhecida e a leitura permitida. O desenho descreve a configuração do fluxo, sem expor valores de códigos, cookies ou tokens.

## 3 · Da sessão ao relatório

![Com sessão válida, o Flask consulta o operador, a permissão de leitura, o vínculo com a empresa do relatório e o estado do aparelho. O primeiro requisito ausente interrompe a leitura.](decisao-leitura.svg)

Em `GET /relatorios/<relatorio_id>`, o servidor associa o emissor e o identificador do usuário (`iss` e `sub`) ao operador. A empresa vem do cadastro do relatório. No laboratório, os vínculos e aparelhos ficam em memória.

**Escolha de arquitetura.** Consultar o vínculo a cada leitura permite aplicar a retirada na requisição seguinte, como no [teste de perda de vínculo com sessão ativa · L04](autorizacao-por-empresa.md). Se a fonte fosse remota, a consulta acrescentaria latência e dependência de disponibilidade. Guardar o direito apenas no login poderia manter uma permissão já retirada.

**Limite.** O relatório é uma rota da aplicação com sessão. Uma API separada que valide access tokens está fora desta prova. A aplicação corporativa com [Entra ID](../autenticacao-e-autorizacao/README.md#login-e-sessão) usa outra população e outro emissor.

[OIDC Core · fluxo de código](https://openid.net/specs/openid-connect-core-1_0.html#CodeFlowSteps) · [RFC 9700 · PKCE](https://www.rfc-editor.org/rfc/rfc9700.html#section-2.1.1) · [OWASP · autorização por requisição](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html#validate-the-permissions-on-every-request)

[Ver a sessão e a leitura após o login](../login-clientes/README.md) · [Investigar outras causas da recusa](README.md) · [Voltar à jornada PJ](../README.md) · [Voltar ao portfólio](../../README.md)

# Wesley de Sousa Lima · IAM e CIAM

Investigo falhas de login e decisões de acesso em jornadas de clientes e de colaboradores. Comparo a mensagem que a pessoa recebe com os registros do servidor. No laboratório, uso Microsoft Entra ID, Active Directory, Keycloak, Flask, Python e PowerShell.

[**Jornada de acesso PJ**](00-CIAM-001/README.md) · [Código e testes](#engenharia-ciam) · [Investigações IAM](#investigacoes-iam) · [Identidade híbrida](#identidade-hibrida) · [Ciclo de vida](#ciclo-de-vida) · [Governança](#governança-de-acessos) · [Evidências](evidencias/README.md)

<a id="recuperacao-pj"></a>

## [CIAM-001 · Recuperação de acesso PJ após troca de aparelho](00-CIAM-001/README.md)

**O representante aprovou o pedido. O operador já consegue voltar a trabalhar?**

A aprovação libera a verificação de identidade. No laboratório, a recuperação só termina quando o operador abre o relatório da empresa no novo celular. Na simulação em que a verificação falhou, o novo aparelho continuou bloqueado.

| Pergunta | O que conferir |
|---|---|
| **Produto** · Quem deve agir enquanto o pedido está pendente? | [Duas versões da tela de espera e como testar a compreensão](00-CIAM-001/provas/tela-de-espera.md) |
| **Jornada** · Como saber se o acesso voltou? | [Duas tentativas aprovadas com desfechos diferentes](00-CIAM-001/provas/retomada.md) |
| **Dados** · Como medir a conclusão? | [Definições de login e recuperação, com análise pendente](00-CIAM-001/README.md#indicadores-da-jornada) |

<a id="engenharia-ciam"></a>

<a id="login-de-clientes-com-keycloak-e-autorização-no-flask"></a>

### Engenharia de identidade · Como o acesso é decidido

O Keycloak autentica o operador via OpenID Connect. O Flask associa a identidade à sessão e decide se pode entregar o relatório. As três provas abaixo isolam regras do Flask com sessões simuladas. Cada página traz o resultado, o trecho de código e o comando para repetir o teste.

- [**Vínculo empresarial** · A sessão continuou ativa e a leitura passou de 200 para 403](00-CIAM-001/provas/vinculo.md)
- [**Alçada** · O representante abriu o pedido, mas perdeu o direito de confirmar](00-CIAM-001/provas/alcada.md)
- [**Dispositivos** · O celular antigo perdeu a leitura com a sessão aberta](00-CIAM-001/provas/aparelhos.md)

| Ambiente | Evidência disponível |
|---|---|
| [Flask local · 12 de 12 cenários passaram](00-CIAM-001/recuperacao-pj/README.md#matriz-de-testes) | Reteste de 20/12/2026 com sessões, aparelhos e verificação simulados. |
| [Navegador · Keycloak e Flask](00-CIAM-001/login-clientes/README.md#resultados-no-navegador) | Em 16/12/2026, o login de A criou uma sessão e a leitura do relatório da Empresa A retornou `200` com o conteúdo esperado (L01). |

[Diagrama do login](00-CIAM-001/login-clientes/README.md#onde-o-acesso-é-decidido) · [Regra em Python](00-CIAM-001/recuperacao-pj/primeiro_teste.py#L25-L47) · [Teste de dois pedidos independentes](00-CIAM-001/recuperacao-pj/teste_aprovacao_por_pedido.py) · [Como reproduzir a matriz](00-CIAM-001/recuperacao-pj/README.md#como-reproduzir) · [Saída do reteste](00-CIAM-001/recuperacao-pj/rodada-02.txt)

<a id="keycloak"></a>

<details>
<summary><strong>Provas no navegador</strong> · Login, isolamento entre empresas e perda de vínculo</summary>

| Teste | O que foi observado | Situação da prova |
|---|---|---|
| Antes do login | Mensagem de sessão ausente. | **Parcial** · confirmar o status HTTP previsto (`401`). |
| [Login e sessão](00-CIAM-001/login-clientes/README.md#extrato-sanitizado-do-login-e-de-l01) | A entrou e `/sessao` identificou o operador com `200`. | **Comprovado** |
| L01 · A lê o relatório A | `200` e conteúdo da Empresa A. | **Comprovado** |
| L02 · B lê o relatório B | `200` registrado. | **Parcial** · guardar o conteúdo esperado de B. |
| L03 · A pede o mesmo relatório B | `403` registrado. | **Parcial** · verificar a ausência do relatório e o motivo da recusa no log. |
| [L04 · A perde o vínculo com a Empresa A](00-CIAM-001/login-clientes/README.md#próxima-verificação) | Ainda sem execução no navegador. | **Pendente** · repetir a leitura na mesma sessão após retirar apenas o vínculo. |

**[Reteste local de L04](00-CIAM-001/login-clientes/README.md#reteste-local) · 20/12/2026.** Com a sessão preparada no Flask, `/sessao` continuou em `200` para A e a leitura passou de `200` para `403`.

A matriz automatizada usa sessões preparadas. A recuperação completa com login pelo Keycloak ainda não foi demonstrada.

</details>

### Entregas pendentes do CIAM-001

- [ ] **Autorização** — completar as evidências de L02 e L03 e executar [L04 na mesma sessão iniciada pelo Keycloak](00-CIAM-001/login-clientes/README.md#próxima-verificação).
- [ ] **Experiência do operador** — testar o protótipo local com um participante e registrar a primeira ação. Avaliar a sugestão de texto gerada com IA, justificar a decisão e retestar a orientação.
- [ ] **Dados** — calcular as [taxas de conclusão de login e recuperação](00-CIAM-001/README.md#indicadores-da-jornada) com dados sintéticos de dois períodos. Conferir no Excel e no SQL as contagens por aparelho e investigar aprovações sem retomada registrada.
- [ ] **Comunicação** — resumir o problema, os achados e a próxima decisão em três slides no PowerPoint. Reproduzir e explicar uma decisão de acesso sem apoio de IA.

<a id="investigacoes-iam"></a>
<a id="do-provisionamento-à-autorização"></a>

## Investigações IAM

| Caso e evidências | Resultado e limite |
|---|---|
| [IAM-006 · Senha aceita, entrada interrompida](evidencias/sanitizadas/IAM-006/README.md) | Correlacionei os eventos pelo `Request ID`. A senha estava expirada (`50055`). Após a troca pelo usuário, os logs confirmaram entradas no My Profile e no My Signins. |
| [IAM-009 · Leitura após remoção de grupo](evidencias/sanitizadas/IAM-009/README.md) | A leitura continuou na conexão SMB aberta, foi negada após reconectar e voltou após restaurar o grupo e reconectar. Não inspecionei os tokens. |
| [IAM-007 · Autenticação multifator](evidencias/sanitizadas/IAM-007/README.md) | Separei o cadastro do Authenticator, a disponibilidade do método e seu uso em uma entrada bem-sucedida. |
| [Permissões no Active Directory](evidencias/sanitizadas/agdlp-financeiro/README.md) | Felipe leu o relatório sem poder criar arquivos. Bruno se autenticou no servidor e teve a leitura negada. |

<a id="identidade-hibrida"></a>

## Identidade híbrida e aplicações

**[Active Directory → Microsoft Entra Cloud Sync](evidencias/sanitizadas/PILOTO-HIBRIDO-AD-ENTRA/README.md)** · Investiguei uma falha de sincronização. Após restabelecer a rede e reiniciar o serviço, confirmei o agente ativo, o evento `Update` e a reversão do cargo.

<a id="entra-flask"></a>

### Autenticação corporativa e autorização

**[Login corporativo e autorização de leitura · 14/12/2026.](00-CIAM-001/autenticacao-e-autorizacao/README.md)** O Microsoft Entra ID autenticou Isabela e Ana. Na mesma rota `GET /relatorio`, o Flask autorizou Isabela (`200`) e negou a leitura a Ana (`403`), sem expor o relatório. Repeti o teste sem roteiro e obtive os mesmos resultados.

[Logs e reteste](00-CIAM-001/autenticacao-e-autorizacao/README.md#mesma-leitura-duas-decisões) · [Fluxo OIDC e sessão](00-CIAM-001/autenticacao-e-autorizacao/README.md#login-e-sessão) · [Regra de leitura em Python](00-CIAM-001/autenticacao-e-autorizacao/README.md#como-a-regra-funciona-no-código)

Para comparar os fluxos, veja como o [login de clientes com Keycloak](00-CIAM-001/login-clientes/README.md) usa contas de teste separadas do ambiente corporativo.

<a id="ciclo-de-vida"></a>
<a id="lifecyclejml--joiner--mover--leaver"></a>

## Ciclo de vida da identidade

| Etapa | Resultado demonstrado |
|---|---|
| [IAM-001 · Provisionamento](evidencias/sanitizadas/IAM-001/README.md) | Criei a conta no Entra, atribuí o grupo previsto e conferi o cadastro com a fonte de RH. |
| [IAM-011 · Admissão (Joiner)](evidencias/sanitizadas/IAM-011/README.md) | A conta ficou bloqueada na pré-admissão. Após a ativação, validei grupo, troca de senha e entrada com MFA. |
| [IAM-002 · Mudança de área (Mover)](evidencias/sanitizadas/IAM-002/README.md) | Gabriela perdeu o acesso de Suporte e passou a ler no Financeiro, sem conseguir criar arquivos. |
| [IAM-003 · Desligamento (Leaver)](evidencias/sanitizadas/IAM-003/README.md) | Confirmei o bloqueio da conta, a revogação dos tokens de renovação, a remoção do grupo e a recusa de uma nova entrada. |

## Governança de acessos

- **[Reconciliação no AD](evidencias/sanitizadas/IAM-010/conferencia-final-ad/README.md)** · Oito associações conformes, nenhuma ausente ou excedente no recorte final. Inclui arquivos e comandos para reproduzir.
- **[Segregação de funções](evidencias/sanitizadas/IAM-010/14-sod-resultado.md)** · Um conflito detectado e resolvido no modelo fictício de Compras. Relatórios antes e depois da correção.
- **[Recertificação simulada](evidencias/sanitizadas/IAM-010/08-recertificacao-simulada.md)** · Das 15 associações revisadas, 12 foram mantidas e três foram removidas após investigação.

<a id="fila-de-tickets"></a>

<a id="índice-e-escopo"></a>

## Automação e evidências

[Python e Flask](00-CIAM-001/recuperacao-pj/reproduzir.py) · O executor inicia cada cenário em um processo isolado e permite selecionar os testes por identificador.

[PowerShell](05-automacao/readme.md) · Os scripts comparam as associações observadas com a matriz de acessos esperada.

[Índice de evidências por assunto](evidencias/README.md) · [11 tickets IAM](00-operacao-itsm/05-fila-tickets.md) · [Versão 0.5](CHANGELOG.md#v05--2026-09-29)

O laboratório usa identidades fictícias e aprovações simuladas. Na versão 0.5, as contas do AD e do Entra eram independentes. O piloto híbrido documenta a sincronização seletiva posterior.

### Uso de IA generativa

Uso ChatGPT e Codex para estudar, formular hipóteses, revisar scripts e documentação e apoiar retestes locais. Confiro as sugestões com a documentação oficial e os resultados do laboratório.

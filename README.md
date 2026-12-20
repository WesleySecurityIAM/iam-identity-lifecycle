# Portfólio IAM e CIAM · Identidade e acesso

Sou Wesley. Investigo falhas de login e testo controles de acesso com Microsoft Entra ID, Keycloak, Active Directory, Python, Flask e PowerShell. Comparo o que a pessoa vê na tela com o que o servidor registra.

[Recuperação PJ](00-CIAM-001/recuperacao-pj/README.md) · [Keycloak](00-CIAM-001/login-clientes/README.md) · [Entra e Flask](00-CIAM-001/autenticacao-e-autorizacao/README.md) · [Investigações IAM](#investigacoes-iam) · [Ciclo de vida](#ciclo-de-vida) · [Governança](#governança-de-acessos)

<a id="recuperacao-pj"></a>

## [CIAM-001 · Recuperação de acesso PJ após troca de aparelho](00-CIAM-001/README.md)

**A aprovação do representante ainda não conclui a recuperação.** No laboratório, só a primeira leitura autorizada no celular novo confirma que o operador recuperou o acesso. Se a verificação de identidade falha, o novo aparelho continua bloqueado.

**[Matriz de 12 cenários](00-CIAM-001/recuperacao-pj/README.md#matriz-de-testes) · 12/12 passaram no Flask local.** A rodada de 15/12 foi reproduzida em 20/12/2026 com dados, sessões e aparelhos simulados. A matriz cobre leitura por empresa, troca de aparelho, alçada do representante e uso único do pedido.

[Saída do reteste](00-CIAM-001/recuperacao-pj/rodada-02.txt) · [Como reproduzir](00-CIAM-001/recuperacao-pj/README.md#como-reproduzir) · [Decisão sobre a tela de pendência](00-CIAM-001/recuperacao-pj/README.md#decisão-de-produto)

**Em andamento.** Falta testar a compreensão da tela com um participante e calcular os [indicadores de conclusão](00-CIAM-001/README.md#indicadores-da-jornada) no Excel e no SQL.

<a id="keycloak"></a>

### [Login de clientes com Keycloak e autorização no Flask](00-CIAM-001/login-clientes/README.md)

O Keycloak autentica o operador por OpenID Connect (OIDC). O Flask cria a sessão e verifica se ele pode ler o relatório daquela empresa.

**Resultados no navegador em 16/12/2026**

| Teste | O que foi observado | Situação da prova |
|---|---|---|
| Antes do login | Mensagem de sessão ausente. | **Parcial** · confirmar o status HTTP previsto (`401`). |
| [Login e sessão](00-CIAM-001/login-clientes/README.md#extrato-sanitizado-do-login-e-de-l01) | A entrou e `/sessao` identificou o operador com `200`. | **Comprovado** |
| L01 · A lê o relatório A | `200` e conteúdo da Empresa A. | **Comprovado** |
| L02 · B lê o relatório B | `200` registrado. | **Parcial** · guardar o conteúdo esperado de B. |
| L03 · A pede o mesmo relatório B | `403` registrado. | **Parcial** · verificar a ausência do relatório e o motivo da recusa no log. |
| [L04 · A perde o vínculo com a Empresa A](00-CIAM-001/login-clientes/README.md#próxima-verificação) | Ainda sem execução no navegador. | **Pendente** · repetir a leitura na mesma sessão após retirar apenas o vínculo. |

**[Reteste local de L04](00-CIAM-001/login-clientes/README.md#reteste-local) · 20/12/2026.** Com a sessão preparada no Flask, `/sessao` continuou em `200` para A e a leitura passou de `200` para `403`.

[Diagrama do login e da decisão de acesso](00-CIAM-001/login-clientes/README.md#onde-o-acesso-é-decidido) · [Evidências e limites por teste](00-CIAM-001/login-clientes/README.md#resultados-no-navegador)

<a id="entra-flask"></a>

## Autenticação corporativa e autorização

**[Login corporativo e autorização de leitura · 14/12/2026.](00-CIAM-001/autenticacao-e-autorizacao/README.md)** O Microsoft Entra ID autenticou Isabela e Ana. Na mesma rota `GET /relatorio`, o Flask autorizou Isabela (`200`) e negou a leitura a Ana (`403`), sem expor o relatório. Repeti o teste sem roteiro e obtive os mesmos resultados.

[Logs e reteste](00-CIAM-001/autenticacao-e-autorizacao/README.md#mesma-leitura-duas-decisões) · [Fluxo OIDC e sessão](00-CIAM-001/autenticacao-e-autorizacao/README.md#login-e-sessão) · [Regra de leitura em Python](00-CIAM-001/autenticacao-e-autorizacao/README.md#como-a-regra-funciona-no-código)

<a id="investigacoes-iam"></a>
<a id="do-provisionamento-à-autorização"></a>

## Investigações IAM

| Caso e evidências | Resultado e limite |
|---|---|
| [IAM-006 · Senha aceita, entrada interrompida](evidencias/sanitizadas/IAM-006/README.md) | Correlacionei os eventos pelo `Request ID`. A senha estava expirada (`50055`). Após a troca pelo usuário, os logs confirmaram entradas no My Profile e no My Signins. |
| [IAM-009 · Leitura após remoção de grupo](evidencias/sanitizadas/IAM-009/README.md) | A leitura continuou na conexão SMB aberta, foi negada após reconectar e voltou após restaurar o grupo e reconectar. Não inspecionei os tokens. |
| [Piloto híbrido · Active Directory e Entra Cloud Sync](evidencias/sanitizadas/PILOTO-HIBRIDO-AD-ENTRA/README.md) | Investiguei uma falha de sincronização. Após restabelecer a rede e reiniciar o serviço, confirmei o agente ativo, o evento `Update` e a reversão do cargo. |
| [IAM-007 · Autenticação multifator](evidencias/sanitizadas/IAM-007/README.md) | Separei o cadastro do Authenticator, a disponibilidade do método e seu uso em uma entrada bem-sucedida. |
| [Permissões no Active Directory](evidencias/sanitizadas/agdlp-financeiro/README.md) | Felipe leu o relatório sem poder criar arquivos. Bruno se autenticou no servidor e teve a leitura negada. |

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

## Índice e escopo

[Índice de evidências por assunto](evidencias/README.md) · [11 tickets IAM](00-operacao-itsm/05-fila-tickets.md) · [Automação em PowerShell](05-automacao/readme.md) · [Versão 0.5](CHANGELOG.md#v05--2026-09-29)

O laboratório usa identidades fictícias e aprovações simuladas. Na versão 0.5, as contas do AD e do Entra eram independentes. O piloto híbrido documenta a sincronização seletiva posterior.

### Uso de IA generativa

Uso ChatGPT e Codex para estudar, formular hipóteses, revisar scripts e documentação e apoiar retestes locais. Confiro as sugestões com a documentação oficial e os resultados do laboratório.

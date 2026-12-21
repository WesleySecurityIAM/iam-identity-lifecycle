# Wesley de Sousa Lima · IAM e CIAM

Investigo falhas de login e decisões de acesso. No laboratório, comparo o que clientes e colaboradores veem na tela com os registros do servidor.

[Produto e indicadores](#produto-e-indicadores) · [Engenharia CIAM](#engenharia-ciam) · [IAM corporativo](#iam-corporativo) · [Índice de evidências](evidencias/README.md)

<a id="recuperacao-pj"></a>
<a id="ciam-001--recuperação-de-acesso-pj-após-troca-de-aparelho"></a>

## [CIAM-001 · Recuperação de acesso PJ após troca de celular](00-CIAM-001/README.md)

**O pedido foi aprovado. O operador recuperou o acesso?** Das duas tentativas aprovadas no laboratório, só uma passou pela verificação e terminou com a leitura do relatório no novo celular.

### Produto e indicadores

| Pergunta | O que a evidência mostra |
|---|---|
| [Quem deve agir agora?](00-CIAM-001/provas/tela-de-espera.md) | Tela de espera antes e depois da revisão. Falta testar com participante. |
| [Onde a recuperação parou?](00-CIAM-001/provas/retomada.md) | Duas tentativas, da aprovação à leitura permitida ou negada. |
| [Como medir login e recuperação?](00-CIAM-001/README.md#indicadores-da-jornada) | Duas taxas definidas. Cálculos em Excel e SQL pendentes. |

<a id="engenharia-ciam"></a>
<a id="keycloak"></a>
<a id="login-de-clientes-com-keycloak-e-autorização-no-flask"></a>
<a id="engenharia-de-identidade--como-o-acesso-é-decidido"></a>

### Engenharia CIAM · Autenticação e autorização

**No navegador**, o Keycloak autenticou o operador A e o Flask [entregou o relatório da empresa A](00-CIAM-001/login-clientes/README.md#resultados-no-navegador). [Diagrama OpenID Connect](00-CIAM-001/login-clientes/README.md#onde-o-acesso-é-decidido)

**No Flask local**, [12 de 12 cenários passaram](00-CIAM-001/recuperacao-pj/README.md#matriz-de-testes) com sessões, aparelhos e verificação simulados.

- [Vínculo empresarial](00-CIAM-001/provas/vinculo.md) · Após a retirada do vínculo, a leitura passou de `200` para `403` na mesma sessão.
- [Alçada do representante](00-CIAM-001/provas/alcada.md) · O Flask recusou a aprovação quando o representante perdeu a permissão.
- [Gestão de dispositivos](00-CIAM-001/provas/aparelhos.md) · O celular antigo perdeu o acesso mesmo com a sessão aberta.

[Regra de leitura em Python](00-CIAM-001/recuperacao-pj/primeiro_teste.py#L25-L47) · [Reproduzir os testes](00-CIAM-001/recuperacao-pj/README.md#como-reproduzir) · [Saída do reteste](00-CIAM-001/recuperacao-pj/rodada-02.txt)

<a id="entregas-pendentes-do-ciam-001"></a>

<details>
<summary><strong>CIAM-001 em andamento · Ver entregas pendentes</strong></summary>

- [ ] **Produto** · Observar a primeira ação de um participante no protótipo, avaliar a sugestão de texto da IA, justificar a decisão e retestar.
- [ ] **Dados** · Comparar dois períodos com dados sintéticos no Excel e no SQLite. Conferir as duas taxas por aparelho e investigar aprovações sem retomada registrada.
- [ ] **Comunicação** · Apresentar o problema, os achados e a próxima decisão em três slides no PowerPoint.
- [ ] **Engenharia** · Completar as provas de L02 e L03, executar [L04 na mesma sessão OIDC](00-CIAM-001/login-clientes/README.md#próxima-verificação) e demonstrar uma decisão de acesso sem IA.

</details>

## IAM corporativo

<a id="investigacoes-iam"></a>
<a id="do-provisionamento-à-autorização"></a>

### Investigações IAM

- [Senha aceita, login interrompido](evidencias/sanitizadas/IAM-006/README.md) · Correlacionei os eventos pelo `Request ID` e confirmei o login após a troca da senha expirada.
- [Leitura após remoção de grupo](evidencias/sanitizadas/IAM-009/README.md) · O arquivo continuou acessível na conexão SMB aberta. Após a reconexão, o servidor negou a leitura.

<a id="ciclo-de-vida"></a>
<a id="ciclo-de-vida-da-identidade"></a>
<a id="lifecyclejml--joiner--mover--leaver"></a>

### Ciclo de vida da identidade (JML)

| Etapa | Resultado observado |
|---|---|
| [Admissão](evidencias/sanitizadas/IAM-011/README.md) | Conta bloqueada até a ativação. Entrada com MFA confirmada. |
| [Mudança de área](evidencias/sanitizadas/IAM-002/README.md#execucao-ad) | Gabriela perdeu o acesso em Suporte e recebeu somente leitura no Financeiro. |
| [Desligamento](evidencias/sanitizadas/IAM-003/README.md) | Após o bloqueio da conta e a remoção do vínculo com o grupo, o Entra recusou uma nova entrada. |

<a id="entra-flask"></a>
<a id="autenticação-corporativa-e-autorização"></a>

### Autenticação com Microsoft Entra ID e autorização no Flask

O Entra ID autenticou as duas contas. Na mesma rota, [o Flask autorizou Isabela (`200`) e negou a leitura a Ana (`403`)](00-CIAM-001/autenticacao-e-autorizacao/README.md#mesma-leitura-duas-decisões). [Regra de autorização](00-CIAM-001/autenticacao-e-autorizacao/README.md#como-a-regra-funciona-no-código)

<a id="identidade-hibrida"></a>
<a id="identidade-híbrida-e-aplicações"></a>

### Identidade híbrida

[Sincronizei uma usuária e um grupo do Active Directory com o Entra ID](evidencias/sanitizadas/PILOTO-HIBRIDO-AD-ENTRA/README.md#escopo-e-validação). Após uma falha de rede, [validei a recuperação do Cloud Sync](evidencias/sanitizadas/PILOTO-HIBRIDO-AD-ENTRA/README.md#incidente-e-reteste).

<a id="governança-de-acessos"></a>
<a id="fila-de-tickets"></a>
<a id="índice-e-escopo"></a>
<a id="automação-e-evidências"></a>

### Governança e automação

Na [recertificação simulada](evidencias/sanitizadas/IAM-010/08-recertificacao-simulada.md), mantive 12 associações e retirei três após [verificar as dependências da conta de serviço](evidencias/sanitizadas/IAM-010/10-servico-remocao-concessoes.md).

[Reconciliação no AD](evidencias/sanitizadas/IAM-010/conferencia-final-ad/README.md) · [Segregação de funções](evidencias/sanitizadas/IAM-010/14-sod-resultado.md) · [Scripts PowerShell](05-automacao/readme.md#scripts-e-escopos-da-v05)

[Todos os casos e evidências](evidencias/README.md) · [11 tickets IAM](00-operacao-itsm/05-fila-tickets.md)

<a id="uso-de-ia-generativa"></a>

<details>
<summary>Escopo do laboratório e uso de IA</summary>

O laboratório usa identidades fictícias, aprovações simuladas e evidências sanitizadas. As contas do AD e do Entra eram independentes na [versão 0.5](CHANGELOG.md#v05--2026-09-29). O piloto híbrido documenta a sincronização posterior.

Uso ChatGPT e Codex para estudar, formular hipóteses, revisar código e documentação e apoiar retestes. Confiro as sugestões com a documentação e os resultados do laboratório.

</details>

# Wesley de Sousa Lima · Produto digital e IAM/CIAM

Busco um estágio em **Produtos Digitais** e quero crescer em Engenharia de Identidade e Acesso. Neste laboratório, investigo onde o cliente perde o acesso, proponho melhorias na jornada e testo se o servidor protege os dados de cada empresa.

[Produto e indicadores](#produto-e-indicadores) · [Engenharia IAM/CIAM](00-CIAM-001/04-engenharia-iam-ciam/README.md) · [IAM corporativo](#iam-corporativo) · [Índice de evidências](evidencias/README.md)

<a id="recuperacao-pj"></a>
<a id="ciam-001--recuperação-de-acesso-pj-após-troca-de-aparelho"></a>

## [CIAM-001 · Recuperação de acesso PJ](00-CIAM-001/README.md) · Em andamento

**O operador trocou de celular e a empresa aprovou o pedido. Ele já consegue abrir o relatório?** Neste caso de gestão de acesso de clientes (CIAM), a aprovação libera a verificação de identidade. Se ela falhar, o novo aparelho continua bloqueado. Só a primeira leitura autorizada confirma a retomada.

O protótipo compara duas mensagens de espera e três desfechos. A proposta é indicar quem deve agir e quando o operador pode avançar.

**[Ver o protótipo e os três desfechos](00-CIAM-001/01-produto-e-experiencia/prototipo/README.md)** · [Baixar o protótipo interativo (ZIP)](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/raw/refs/heads/main/00-CIAM-001/01-produto-e-experiencia/prototipo/CIAM-001.zip) · [Abrir o caso completo](00-CIAM-001/README.md)

<p align="center">
  <a href="00-CIAM-001/01-produto-e-experiencia/prototipo/README.md#espera"><img src="00-CIAM-001/01-produto-e-experiencia/prototipo/espera.png" width="27%" alt="Pedido pendente. O operador pode consultar o andamento."></a>
  &nbsp;
  <a href="00-CIAM-001/01-produto-e-experiencia/README.md#aprovacao"><img src="00-CIAM-001/01-produto-e-experiencia/prototipo/aprovado.png" width="27%" alt="Pedido aprovado. Falta verificar a identidade no celular novo."></a>
  &nbsp;
  <a href="00-CIAM-001/01-produto-e-experiencia/prototipo/README.md#desfechos"><img src="00-CIAM-001/01-produto-e-experiencia/prototipo/retomada.png" width="27%" alt="Acesso recuperado após abrir o relatório da empresa."></a>
</p>

### Produto e indicadores

| Assunto | O que a prova mostra |
|---|---|
| [Jornada do operador e do representante](00-CIAM-001/01-produto-e-experiencia/README.md) | A jornada alterna entre o celular do operador e o computador do representante. |
| [Pedidos aprovados sem retomada](00-CIAM-001/02-dados-e-desempenho/aprovacoes-sem-retomada.md) | Das três tentativas fictícias com prazo encerrado, duas ficaram sem retomada registrada. Só uma tem falha identificada. |
| [Indicadores de login e recuperação](00-CIAM-001/02-dados-e-desempenho/README.md) | Login e recuperação têm critérios distintos. Uma negativa de leitura pode ocorrer após um login válido. |
| [Teste proposto para a tela de espera](00-CIAM-001/01-produto-e-experiencia/hipotese-e-reteste.md) | Oferecer “Consultar andamento” durante a espera e observar a primeira ação. O teste com participante está pendente. |

<a id="engenharia-ciam"></a>
<a id="keycloak"></a>
<a id="login-de-clientes-com-keycloak-e-autorização-no-flask"></a>
<a id="engenharia-de-identidade--como-o-acesso-é-decidido"></a>

### Engenharia IAM/CIAM

**[Fluxo OIDC e autorização de leitura](00-CIAM-001/04-engenharia-iam-ciam/arquitetura-oidc.md)** · Após o [login com Keycloak no navegador](00-CIAM-001/login-clientes/README.md), o Flask reconheceu a sessão do operador A e entregou o relatório da Empresa A.

**[12 de 12 cenários passaram no Flask local](00-CIAM-001/recuperacao-pj/README.md#matriz-de-testes)** com sessões simuladas. Ao retirar apenas o [vínculo empresarial](00-CIAM-001/04-engenharia-iam-ciam/autorizacao-por-empresa.md), a leitura mudou de `200` para `403` na mesma sessão.

[Perda de alçada na aprovação](00-CIAM-001/04-engenharia-iam-ciam/alcada-na-confirmacao.md) · [Bloqueio do celular antigo](00-CIAM-001/04-engenharia-iam-ciam/troca-de-aparelho.md) · [Retomada e uso único do pedido](00-CIAM-001/04-engenharia-iam-ciam/recuperacao-e-uso-unico.md) · [Como repetir os 12 testes](00-CIAM-001/recuperacao-pj/README.md#como-reproduzir)

<a id="entregas-pendentes-do-ciam-001"></a>

<details>
<summary>Próximas entregas do CIAM-001</summary>

- [Testar a compreensão e decidir sobre o texto sugerido pela IA](00-CIAM-001/01-produto-e-experiencia/hipotese-e-reteste.md).
- [Comparar dois períodos no Excel e reconciliar os resultados em SQL](00-CIAM-001/02-dados-e-desempenho/README.md#proximas-entregas).
- [Preparar a apresentação executiva de três slides](00-CIAM-001/03-comunicacao-executiva/README.md).
- [Completar L02 e L03 e testar a perda de vínculo na sessão iniciada pelo Keycloak](00-CIAM-001/login-clientes/README.md#próxima-verificação).

</details>

## IAM corporativo

Com contas fictícias de colaboradores, acompanho a concessão e a retirada de permissões. Para confirmar o efeito de cada mudança, comparo o cadastro, os registros de entrada e a resposta do recurso.

<a id="investigacoes-iam"></a>
<a id="investigações-iam"></a>
<a id="do-provisionamento-à-autorização"></a>

### Investigações de acesso

- [Senha aceita e login interrompido](evidencias/sanitizadas/IAM-006/README.md) · O `Request ID` ligou a interrupção à senha expirada. A nova entrada confirmou a recuperação.
- [Permissão removida e arquivo ainda acessível](evidencias/sanitizadas/IAM-009/README.md) · A leitura continuou na conexão SMB aberta. O servidor a negou após a reconexão.

<a id="ciclo-de-vida"></a>
<a id="ciclo-de-vida-da-identidade"></a>
<a id="lifecyclejml--joiner--mover--leaver"></a>

### Ciclo de vida da identidade (JML)

[Admissão e ativação da conta](evidencias/sanitizadas/IAM-011/README.md) com MFA · [Mudança de área](evidencias/sanitizadas/IAM-002/README.md#execucao-ad) com retirada do acesso anterior · [Desligamento](evidencias/sanitizadas/IAM-003/README.md) com nova entrada recusada.

<a id="entra-flask"></a>
<a id="autenticação-com-microsoft-entra-id-e-autorização-no-flask"></a>
<a id="autenticação-corporativa-e-autorização"></a>
<a id="identidade-hibrida"></a>
<a id="identidade-híbrida"></a>
<a id="identidade-híbrida-e-aplicações"></a>
<a id="governança-de-acessos"></a>
<a id="governança-e-automação"></a>
<a id="fila-de-tickets"></a>
<a id="índice-e-escopo"></a>
<a id="automação-e-evidências"></a>

| Controle | O que foi verificado |
|---|---|
| [Login corporativo com Entra ID e Flask](00-CIAM-001/autenticacao-e-autorizacao/README.md#mesma-leitura-duas-decisões) | As duas contas entraram. Só Isabela recebeu o relatório financeiro. |
| [Sincronização entre AD e Entra](evidencias/sanitizadas/PILOTO-HIBRIDO-AD-ENTRA/README.md#incidente-e-reteste) | O reteste confirmou a sincronização do Active Directory com o Entra após a falha de rede. |
| [Recertificação de acessos](evidencias/sanitizadas/IAM-010/08-recertificacao-simulada.md) | Das 15 associações revisadas, 12 foram mantidas e [três foram retiradas da conta de serviço](evidencias/sanitizadas/IAM-010/10-servico-remocao-concessoes.md). |
| [Automação em PowerShell](05-automacao/readme.md#scripts-e-escopos-da-v05) | [Conferência final no AD](evidencias/sanitizadas/IAM-010/conferencia-final-ad/README.md) e [segregação de funções](evidencias/sanitizadas/IAM-010/14-sod-resultado.md). |

[Todos os casos e evidências](evidencias/README.md) · [Histórico dos 11 tickets IAM](00-operacao-itsm/05-fila-tickets.md)

<a id="uso-de-ia-generativa"></a>

<details>
<summary>Escopo do laboratório e colaboração com IA</summary>

Projeto independente com identidades fictícias, decisões simuladas e extratos sanitizados. Os resultados descrevem o laboratório. Na [versão 0.5](CHANGELOG.md#v05--2026-09-29), AD e Entra eram independentes. O piloto híbrido veio depois.

Uso ChatGPT e Codex para estudar, revisar código e documentação e apoiar testes. O Codex implementou a interface do protótipo e os testes de navegação. A [avaliação da sugestão de texto](00-CIAM-001/01-produto-e-experiencia/avaliacao-da-ia.md) distingue o que a interface faz daquilo que ainda exige observação humana.

</details>

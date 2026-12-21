# Wesley de Sousa Lima · Produto digital e IAM/CIAM

Busco estágio em **Produtos Digitais** e quero crescer em Engenharia de Identidade e Acesso. Neste portfólio, investigo dificuldades dos clientes, proponho melhorias na jornada e testo as regras que protegem os dados da empresa.

[Produto e indicadores](#produto-e-indicadores) · [Engenharia IAM/CIAM](#engenharia-ciam) · [IAM corporativo](#iam-corporativo) · [Índice de evidências](evidencias/README.md)

<a id="recuperacao-pj"></a>
<a id="ciam-001--recuperação-de-acesso-pj-após-troca-de-aparelho"></a>

## [CIAM-001 · Recuperação de acesso PJ](00-CIAM-001/README.md) · Em andamento

**“Troquei de celular e a empresa já aprovou meu pedido. Por que ainda não consigo acessar o relatório?”**

Neste laboratório de identidade e acesso de clientes (CIAM), investigo onde um operador fictício parou e como ajudá-lo a retomar o trabalho. O protótipo simula a espera, a aprovação e três desfechos no celular.

**[Investigar o pedido já aprovado](00-CIAM-001/02-dados-e-desempenho/aprovacoes-sem-retomada.md)** · [Ver as telas do protótipo](00-CIAM-001/01-produto-e-experiencia/prototipo/README.md) · [Baixar a versão interativa (ZIP)](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/raw/refs/heads/main/00-CIAM-001/01-produto-e-experiencia/prototipo/CIAM-001.zip)

<p align="center">
  <a href="00-CIAM-001/01-produto-e-experiencia/prototipo/README.md#espera"><img src="00-CIAM-001/01-produto-e-experiencia/prototipo/espera.png" width="27%" alt="Pedido pendente. O operador pode consultar o andamento."></a>
  &nbsp;
  <a href="00-CIAM-001/01-produto-e-experiencia/prototipo/README.md#aprovado"><img src="00-CIAM-001/01-produto-e-experiencia/prototipo/aprovado.png" width="27%" alt="Pedido aprovado. Falta verificar a identidade no celular novo."></a>
  &nbsp;
  <a href="00-CIAM-001/01-produto-e-experiencia/prototipo/README.md#desfechos"><img src="00-CIAM-001/01-produto-e-experiencia/prototipo/retomada.png" width="27%" alt="Acesso recuperado após abrir o relatório da empresa."></a>
</p>

### Produto e indicadores

| O que investigar | Objetivo |
|---|---|
| [Jornada no celular e no computador](00-CIAM-001/01-produto-e-experiencia/README.md) | Identificar quem precisa agir em cada etapa da recuperação. |
| [Pedidos aprovados sem retomada](00-CIAM-001/02-dados-e-desempenho/aprovacoes-sem-retomada.md) | Seguir quatro tentativas fictícias e distinguir uma falha de uma lacuna nos registros. |
| [Indicadores de login e recuperação](00-CIAM-001/02-dados-e-desempenho/README.md) | Definir o que conta como conclusão e como comparar períodos sem duplicar tentativas. |
| [Teste da mensagem de espera](00-CIAM-001/01-produto-e-experiencia/hipotese-e-reteste.md) | Decidir quando mudar a orientação e como verificar se o operador entendeu o próximo passo. |
| [Revisão do texto sugerido pela IA](00-CIAM-001/01-produto-e-experiencia/avaliacao-da-ia.md) | Conferir se o botão promete uma ação que o operador pode realizar. |

<a id="engenharia-ciam"></a>
<a id="keycloak"></a>
<a id="login-de-clientes-com-keycloak-e-autorização-no-flask"></a>
<a id="engenharia-de-identidade--como-o-acesso-é-decidido"></a>

### Engenharia IAM/CIAM

**[12 cenários automatizados no Flask local](00-CIAM-001/recuperacao-pj/README.md)** · Testar as regras da jornada com sessões e aparelhos simulados, sem login pelo Keycloak. [Como reproduzir](00-CIAM-001/recuperacao-pj/README.md#como-reproduzir) · [Código por cenário](00-CIAM-001/recuperacao-pj/README.md#codigo-completo)

| Regra em teste | Objetivo |
|---|---|
| [Autorização por empresa · L01–L04](00-CIAM-001/04-engenharia-iam-ciam/autorizacao-por-empresa.md) | Testar o isolamento entre empresas e o efeito da retirada de um vínculo durante a sessão. |
| [Alçada do representante · A01–A04](00-CIAM-001/04-engenharia-iam-ciam/alcada-na-confirmacao.md) | Conferir se a permissão para aprovar continua válida ao confirmar o pedido. |
| [Troca de celular · D01](00-CIAM-001/04-engenharia-iam-ciam/troca-de-aparelho.md) | Testar o acesso nos dois aparelhos, mantendo aberta a sessão do antigo. |
| [Recuperação e uso único · V01–V03](00-CIAM-001/04-engenharia-iam-ciam/recuperacao-e-uso-unico.md) | Testar quando a recuperação termina e se uma aprovação vale para outro pedido. |

#### [Do protótipo ao teste com Keycloak no navegador](00-CIAM-001/04-engenharia-iam-ciam/README.md#keycloak)

A ação **Abrir Relatório A** do protótipo orienta os testes de leitura após o [login com Keycloak e Flask](00-CIAM-001/login-clientes/README.md).

- **Prioridade.** [Abrir o relatório da própria empresa com cada operador (L01 e L02)](00-CIAM-001/04-engenharia-iam-ciam/README.md#propria-empresa), [pedir o relatório de outra empresa (L03)](00-CIAM-001/04-engenharia-iam-ciam/README.md#outra-empresa) e [repetir a leitura após perder o vínculo, sem sair da sessão (L04)](00-CIAM-001/04-engenharia-iam-ciam/README.md#perda-de-vinculo).
- **Opcionais após Produto, Dados e apresentação.** Primeiro, [comparar o acesso no celular novo e no antigo (D01)](00-CIAM-001/04-engenharia-iam-ciam/README.md#dois-celulares). Depois, [confirmar o pedido com alçada e após perdê-la (A01 e A02)](00-CIAM-001/04-engenharia-iam-ciam/README.md#confirmacao).
- **Só no Flask local.** [Testar a empresa do aprovador e sua substituição (A03 e A04)](00-CIAM-001/04-engenharia-iam-ciam/README.md#apenas-local) e [verificar falha, uso único e independência dos pedidos (V01 a V03)](00-CIAM-001/provas/retomada.md).

[Diagramas de arquitetura e fluxo OIDC](00-CIAM-001/04-engenharia-iam-ciam/arquitetura-oidc.md) · Localizar falhas de login, sessão ou autorização entre navegador, Flask e Keycloak.

<a id="entregas-pendentes-do-ciam-001"></a>

<details>
<summary>Próximas entregas do CIAM-001</summary>

- [Observar um participante no protótipo](00-CIAM-001/01-produto-e-experiencia/prototipo/README.md#teste) para decidir se a orientação ajuda a retomar o pedido.
- [Comparar dois períodos no Excel e conferir as tentativas em SQL](00-CIAM-001/02-dados-e-desempenho/README.md#proximas-entregas) para investigar diferenças nas taxas.
- [Preparar três slides em PowerPoint](00-CIAM-001/03-comunicacao-executiva/README.md) para apresentar o problema, a evidência e a próxima decisão.
- [Completar a investigação no navegador](00-CIAM-001/login-clientes/README.md#próxima-verificação) para conferir a sessão, o conteúdo da resposta e o motivo da decisão.

</details>

## IAM corporativo

[Roteiro de investigação técnica](evidencias/investigacao-iam.md) · Localizar a falha entre conta, login, sessão e acesso ao recurso.

<a id="investigacoes-iam"></a>
<a id="investigações-iam"></a>
<a id="do-provisionamento-à-autorização"></a>

### Investigações de acesso

- [Interrupção de login no Entra ID](evidencias/sanitizadas/IAM-006/README.md) · Cruzar os eventos de autenticação para localizar a etapa que impediu a entrada e validar a recuperação.
- [Remoção de grupo com sessão SMB aberta](evidencias/sanitizadas/IAM-009/README.md) · Investigar quando a remoção de uma permissão afeta a leitura de um arquivo.

<a id="ciclo-de-vida"></a>
<a id="ciclo-de-vida-da-identidade"></a>
<a id="lifecyclejml--joiner--mover--leaver"></a>

### Ciclo de vida da identidade (JML)

| Etapa | Objetivo |
|---|---|
| [Admissão e ativação da conta](evidencias/sanitizadas/IAM-011/README.md) | Evitar acesso antes da data de entrada e validar a ativação com autenticação multifator. |
| [Mudança de área](evidencias/sanitizadas/IAM-002/README.md#execucao-ad) | Verificar as permissões do novo cargo e a retirada dos acessos anteriores. |
| [Desligamento](evidencias/sanitizadas/IAM-003/README.md) | Testar se o encerramento do vínculo impede uma nova entrada. |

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

### Aplicações, identidade híbrida e governança

| Controle | Objetivo |
|---|---|
| [Login corporativo com Entra ID e Flask](00-CIAM-001/autenticacao-e-autorizacao/README.md#mesma-leitura-duas-decisões) | Comparar duas contas na mesma rota para separar autenticação de permissão de leitura. |
| [Sincronização entre Active Directory e Entra](evidencias/sanitizadas/PILOTO-HIBRIDO-AD-ENTRA/README.md#incidente-e-reteste) | Investigar uma falha de rede e testar se as alterações voltam a chegar ao diretório de destino. |
| [Recertificação de acessos](evidencias/sanitizadas/IAM-010/08-recertificacao-simulada.md) | Avaliar quais permissões ainda são necessárias e [conferir dependências da conta de serviço](evidencias/sanitizadas/IAM-010/10-servico-remocao-concessoes.md) antes da retirada. |
| [Automação em PowerShell](05-automacao/readme.md#scripts-e-escopos-da-v05) | Comparar [grupos previstos e observados](evidencias/sanitizadas/IAM-010/conferencia-final-ad/README.md) e detectar [conflitos de segregação de funções](evidencias/sanitizadas/IAM-010/14-sod-resultado.md). |

[Todos os casos e evidências](evidencias/README.md) · [Histórico dos 11 tickets IAM](00-operacao-itsm/05-fila-tickets.md)

<a id="uso-de-ia-generativa"></a>

<details>
<summary>Escopo do laboratório e colaboração com IA</summary>

Projeto independente com identidades fictícias, decisões simuladas e extratos sanitizados. O [histórico do laboratório](CHANGELOG.md#v05--2026-09-29) delimita o escopo dos testes no AD e no Entra.

Uso ChatGPT e Codex para estudar, revisar código e documentação e apoiar testes. O Codex implementou a interface do protótipo e os testes de navegação. A [avaliação da sugestão de texto](00-CIAM-001/01-produto-e-experiencia/avaliacao-da-ia.md) distingue o que a interface faz daquilo que ainda exige observação humana.

</details>

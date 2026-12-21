# Wesley de Sousa Lima · Produto digital e IAM/CIAM

Busco um estágio em **Produtos Digitais** e quero crescer em Engenharia de Identidade e Acesso. Neste laboratório, investigo dificuldades de acesso, testo alternativas para orientar o cliente e verifico se cada pessoa consegue consultar apenas os dados que lhe cabem.

[Produto e indicadores](#produto-e-indicadores) · [Engenharia IAM/CIAM](#engenharia-ciam) · [IAM corporativo](#iam-corporativo) · [Índice de evidências](evidencias/README.md)

<a id="recuperacao-pj"></a>
<a id="ciam-001--recuperação-de-acesso-pj-após-troca-de-aparelho"></a>

## [CIAM-001 · Recuperação de acesso PJ](00-CIAM-001/README.md) · Em andamento

**“Troquei de celular e a empresa já aprovou meu pedido. Por que ainda não consigo acessar o relatório?”**

Este caso fictício de gestão de acesso de clientes (CIAM) investiga onde o operador parou e como ajudá-lo a voltar a trabalhar sem comprometer a segurança da empresa.

No protótipo, compare duas mensagens de espera e veja se fica claro quem precisa agir.

**[Ver o protótipo e os três desfechos](00-CIAM-001/01-produto-e-experiencia/prototipo/README.md)** · [Baixar o protótipo interativo (ZIP)](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/raw/refs/heads/main/00-CIAM-001/01-produto-e-experiencia/prototipo/CIAM-001.zip) · [Abrir o caso completo](00-CIAM-001/README.md)

<p align="center">
  <a href="00-CIAM-001/01-produto-e-experiencia/prototipo/README.md#espera"><img src="00-CIAM-001/01-produto-e-experiencia/prototipo/espera.png" width="27%" alt="Pedido pendente. O operador pode consultar o andamento."></a>
  &nbsp;
  <a href="00-CIAM-001/01-produto-e-experiencia/README.md#aprovacao"><img src="00-CIAM-001/01-produto-e-experiencia/prototipo/aprovado.png" width="27%" alt="Pedido aprovado. Falta verificar a identidade no celular novo."></a>
  &nbsp;
  <a href="00-CIAM-001/01-produto-e-experiencia/prototipo/README.md#desfechos"><img src="00-CIAM-001/01-produto-e-experiencia/prototipo/retomada.png" width="27%" alt="Acesso recuperado após abrir o relatório da empresa."></a>
</p>

### Produto e indicadores

| Tarefa | Por que investigar |
|---|---|
| [Jornada do operador e do representante](00-CIAM-001/01-produto-e-experiencia/README.md) | Identificar onde a passagem do celular para o computador pode gerar dúvidas. |
| [Proposta de teste da tela de espera](00-CIAM-001/01-produto-e-experiencia/hipotese-e-reteste.md) | Definir que comportamento do operador justificaria mudar a mensagem. |
| [Avaliar a sugestão de texto da IA](00-CIAM-001/01-produto-e-experiencia/avaliacao-da-ia.md) | Conferir se a orientação corresponde ao que o operador pode fazer naquele momento. |
| [Definir indicadores de login e recuperação](00-CIAM-001/02-dados-e-desempenho/README.md) | Escolher quais tentativas contar e como medir a retomada sem duplicar eventos. |
| [Investigar aprovações sem retomada](00-CIAM-001/02-dados-e-desempenho/aprovacoes-sem-retomada.md) | Seguir quatro tentativas fictícias para distinguir uma falha de uma possível lacuna nos registros. |

<a id="engenharia-ciam"></a>
<a id="keycloak"></a>
<a id="login-de-clientes-com-keycloak-e-autorização-no-flask"></a>
<a id="engenharia-de-identidade--como-o-acesso-é-decidido"></a>

### Engenharia IAM/CIAM

**[Matriz de 12 cenários automatizados no Flask local](00-CIAM-001/recuperacao-pj/README.md)** · Os testes simulam sessões e aparelhos, sem login pelo Keycloak. O objetivo é isolar a regra que controla cada decisão de acesso. [Como reproduzir os testes](00-CIAM-001/recuperacao-pj/README.md#como-reproduzir).

| Regra em teste | Objetivo |
|---|---|
| [Autorização por empresa · L01–L04](00-CIAM-001/04-engenharia-iam-ciam/autorizacao-por-empresa.md) | Testar o isolamento entre empresas e o efeito da retirada de um vínculo durante a sessão. |
| [Alçada do representante · A01–A04](00-CIAM-001/04-engenharia-iam-ciam/alcada-na-confirmacao.md) | Conferir se quem abriu o pedido ainda tem permissão para aprová-lo no momento da confirmação. |
| [Troca de celular · D01](00-CIAM-001/04-engenharia-iam-ciam/troca-de-aparelho.md) | Comparar a leitura nos dois aparelhos para saber se uma sessão antiga mantém acesso após a troca. |
| [Recuperação e uso único · V01–V03](00-CIAM-001/04-engenharia-iam-ciam/recuperacao-e-uso-unico.md) | Determinar quando o pedido termina e testar se uma aprovação pode ser reutilizada em outra tentativa. |

#### [Quais testes repetir com Keycloak no navegador?](00-CIAM-001/04-engenharia-iam-ciam/README.md#keycloak)

O [login com Keycloak e Flask](00-CIAM-001/login-clientes/README.md) permite repetir os testes com uma sessão iniciada pelo próprio operador.

- **Prioridade · L01, L02, L03 e L04.** Comparar dois operadores no mesmo relatório e investigar a perda de vínculo sem fazer novo login.
- **Opcionais, após Produto, Dados e apresentação.** Primeiro D01, com uma sessão por celular. Depois A01 e A02 juntos, para comparar a aprovação com e sem alçada.
- **Somente no Flask local · A03, A04, V01, V02 e V03.** Testar a troca de representante, o isolamento entre empresas e o ciclo de cada pedido.

[Diagramas de arquitetura e fluxo OIDC](00-CIAM-001/04-engenharia-iam-ciam/arquitetura-oidc.md) · Acompanhar o caminho entre navegador, Flask e Keycloak para localizar onde investigar uma falha de login, sessão ou autorização.

<a id="entregas-pendentes-do-ciam-001"></a>

<details>
<summary>Próximas entregas do CIAM-001</summary>

- [Observar um participante no protótipo](00-CIAM-001/01-produto-e-experiencia/prototipo/README.md#teste) para decidir se a orientação ajuda a retomar o pedido.
- [Comparar dois períodos no Excel e conferir as tentativas em SQL](00-CIAM-001/02-dados-e-desempenho/README.md#proximas-entregas) para investigar diferenças nas taxas.
- [Preparar três slides em PowerPoint](00-CIAM-001/03-comunicacao-executiva/README.md) para apresentar o problema, a evidência e a próxima decisão.
- [Completar a investigação no navegador](00-CIAM-001/login-clientes/README.md#próxima-verificação) para conferir a sessão, o conteúdo da resposta e o motivo da decisão.

</details>

## IAM corporativo

Com contas fictícias de colaboradores, investigo se cada mudança de função ou vínculo altera o acesso aos recursos da empresa.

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
| [Mudança de área](evidencias/sanitizadas/IAM-002/README.md#execucao-ad) | Conferir se o novo cargo recebe só as permissões necessárias e se os acessos anteriores foram retirados. |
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

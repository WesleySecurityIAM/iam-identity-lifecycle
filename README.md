# Wesley de Sousa Lima · Produtos Digitais e IAM/CIAM

Busco estágio em **Produtos Digitais com foco em identidade e acesso**. Investigo onde o cliente encontra dificuldades e testo as regras que protegem os dados da empresa.

<a id="recuperacao-pj"></a>
<a id="ciam-001--recuperação-de-acesso-pj-após-troca-de-aparelho"></a>

## [CIAM-001 · Recuperação de acesso PJ](00-CIAM-001/README.md)

**“Troquei de celular e a empresa já aprovou meu pedido. Por que ainda não consigo abrir o relatório?”**

No laboratório, considerei o acesso recuperado quando o operador abriu o relatório no celular novo. **Dos quatro pedidos fictícios, três completaram a janela de 15 minutos. A empresa aprovou os três, mas só um registrou a abertura do relatório no prazo.** Em um dos outros dois, a verificação falhou. No último, os registros terminam na aprovação.

**[Produto · Investigar os pedidos](00-CIAM-001/02-dados-e-desempenho/aprovacoes-sem-retomada.md)** · **[Engenharia · Conferir os 12 testes no Flask](00-CIAM-001/recuperacao-pj/README.md#matriz-de-testes)** · [IAM corporativo](#iam-corporativo)

<p align="center">
  <a href="00-CIAM-001/01-produto-e-experiencia/prototipo/README.md#aprovado"><img src="00-CIAM-001/01-produto-e-experiencia/prototipo/aprovado.png" width="29%" alt="Pedido aprovado. O operador ainda precisa verificar sua identidade."></a>
  <a href="00-CIAM-001/01-produto-e-experiencia/prototipo/README.md#desfechos"><img src="00-CIAM-001/01-produto-e-experiencia/prototipo/falha.png" width="29%" alt="Se a verificação falhar, o novo celular continua bloqueado."></a>
  <a href="00-CIAM-001/01-produto-e-experiencia/prototipo/README.md#desfechos"><img src="00-CIAM-001/01-produto-e-experiencia/prototipo/retomada.png" width="29%" alt="Se o relatório abrir no novo celular, a recuperação termina."></a>
</p>

As telas mostram a aprovação e dois desfechos possíveis. O [protótipo](00-CIAM-001/01-produto-e-experiencia/prototipo/README.md#desfechos) também simula uma leitura negada depois de a identidade ser verificada. As telas e os eventos do CSV são exercícios independentes.

### Produto e indicadores

**O que eu investigaria primeiro?** No pedido REC-C, compararia os registros do servidor com os eventos coletados. Uma leitura autorizada no prazo que ficou fora da coleta mudaria a contagem. Na REC-A, procuraria o motivo da falha de verificação.

Para quem **ainda aguarda aprovação**, preparei com apoio de IA uma [proposta de orientação](00-CIAM-001/01-produto-e-experiencia/hipotese-e-reteste.md). O próximo teste é observar se o operador identifica quem deve agir e como voltar ao pedido.

[Comparar as telas de espera](00-CIAM-001/01-produto-e-experiencia/prototipo/README.md#espera) · [Conferir os indicadores](00-CIAM-001/02-dados-e-desempenho/README.md) · [Baixar o protótipo interativo (ZIP)](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/raw/refs/heads/main/00-CIAM-001/01-produto-e-experiencia/prototipo/CIAM-001.zip)

<a id="engenharia-ciam"></a>
<a id="keycloak"></a>
<a id="login-de-clientes-com-keycloak-e-autorização-no-flask"></a>
<a id="engenharia-de-identidade--como-o-acesso-é-decidido"></a>

### Engenharia IAM/CIAM

**Os 12 testes locais passaram com sessões simuladas no Flask.** Ao retirar apenas o [vínculo com a empresa](00-CIAM-001/04-engenharia-iam-ciam/autorizacao-por-empresa.md#vinculo), a sessão continuou identificando o operador. A leitura passou de `200` para `403` e o servidor preservou o conteúdo protegido.

| Pergunta técnica | Resultado e prova |
|---|---|
| Quando uma permissão retirada deixa de valer? | [Na aplicação, a próxima leitura foi negada. No arquivo de rede, a leitura persistiu até a reconexão.](evidencias/investigacao-iam.md#retirada) |
| O representante pode confirmar depois de perder a alçada? | [O servidor recusou a confirmação e manteve o pedido pendente.](00-CIAM-001/04-engenharia-iam-ciam/alcada-na-confirmacao.md#codigo) |
| O que já foi demonstrado com login pelo Keycloak? | [Login e leitura de A confirmados. L02 e L03 têm registros parciais. L04 aguarda reteste no navegador.](00-CIAM-001/login-clientes/README.md#resultados-no-navegador) |

[Reproduzir a matriz](00-CIAM-001/recuperacao-pj/README.md#como-reproduzir) · [Arquitetura e fluxo OIDC](00-CIAM-001/04-engenharia-iam-ciam/arquitetura-oidc.md) · [Investigar as regras da jornada](00-CIAM-001/04-engenharia-iam-ciam/README.md)

<a id="entregas-pendentes-do-ciam-001"></a>

**Em andamento.** [Próximas verificações de Produto, Dados e Engenharia](00-CIAM-001/README.md#próximos-testes-da-jornada-pj).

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

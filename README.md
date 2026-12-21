# Wesley de Sousa Lima · Produtos Digitais e IAM/CIAM

Busco estágio em **Produtos Digitais com foco em identidade e acesso**. Investigo onde o cliente encontra dificuldades e testo as regras que protegem os dados da empresa. Verifico tanto a **autenticação** (quem entrou) quanto a **autorização** (o que essa pessoa pode fazer, em qual empresa e em qual aparelho).

**As pessoas, as empresas e os dados de negócio são fictícios.** As provas identificam o que observei no laboratório, o que simulei e o que ainda preciso validar.

<a id="ciam-001--recuperação-de-acesso-pj"></a>

<a id="recuperacao-pj"></a>
<a id="ciam-001--recuperação-de-acesso-pj-após-troca-de-aparelho"></a>

## CIAM-001 · Um celular novo e um relatório que não abre

> “Troquei de celular. A empresa já aprovou meu pedido. Por que ainda não consigo abrir o relatório?”

O operador de uma conta empresarial pediu a recuperação no celular novo. O representante aprovou o pedido no computador. Agora o operador precisa voltar ao celular, confirmar sua identidade e abrir o relatório. **Neste estudo de identidade e acesso de clientes (CIAM), é essa primeira leitura autorizada que confirma a volta ao trabalho.**

Na [história do pedido, do celular à primeira leitura](00-CIAM-001/README.md), acompanhe como investigo onde o operador parou, escolho uma melhoria para testar e verifico se os dados da empresa continuam protegidos.

<p align="center">
  <img src="00-CIAM-001/01-produto-e-experiencia/prototipo/aprovado.png" width="29%" alt="Pedido aprovado. O operador ainda precisa verificar sua identidade.">
  <img src="00-CIAM-001/01-produto-e-experiencia/prototipo/falha.png" width="29%" alt="Se a verificação falhar, o novo celular continua bloqueado.">
  <img src="00-CIAM-001/01-produto-e-experiencia/prototipo/retomada.png" width="29%" alt="Se o relatório abrir no novo celular, a recuperação termina.">
</p>

*As telas ilustram a aprovação e dois caminhos possíveis. Os eventos fictícios foram criados separadamente.*

Para experimentar a jornada, [baixe o protótipo em ZIP](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/raw/refs/heads/main/00-CIAM-001/01-produto-e-experiencia/prototipo/CIAM-001.zip), extraia a pasta e abra `index.html` no navegador. Para acompanhar o que ainda será testado, [veja as próximas entregas](#entregas-pendentes-do-ciam-001).

### Produto e indicadores

**O que aconteceu depois da aprovação?** Segui [quatro pedidos fictícios até o último evento de cada um](00-CIAM-001/02-dados-e-desempenho/aprovacoes-sem-retomada.md). Dos três que pude acompanhar por 15 minutos, só um registrou a abertura do relatório. Nos outros dois, o último evento registrado muda o que eu investigaria primeiro.

**Como medir a volta ao trabalho?** Nas [regras de contagem de login e recuperação](00-CIAM-001/02-dados-e-desempenho/README.md), explico como separar quem conseguiu entrar de quem conseguiu usar o serviço. Essa distinção ajuda a localizar dificuldades que uma taxa de login pode esconder.

**E se o pedido ainda estiver em análise?** Preparei [duas versões da tela de espera](00-CIAM-001/01-produto-e-experiencia/prototipo/README.md) para testar se o operador entende quem deve agir. Na [proposta de melhoria e nos critérios de aceite](00-CIAM-001/01-produto-e-experiencia/hipotese-e-reteste.md#proposta-para-o-backlog), explico como testar se a instrução ajuda sem permitir que uma consulta aprove o pedido. Ainda falta observar uma pessoa usando o protótipo sem ajuda.

<a id="engenharia-ciam"></a>
<a id="keycloak"></a>
<a id="login-de-clientes-com-keycloak-e-autorização-no-flask"></a>
<a id="engenharia-de-identidade--como-o-acesso-é-decidido"></a>

### Engenharia IAM/CIAM

O operador pode ter entrado e, mesmo assim, receber uma recusa ao abrir o relatório. Nos [diagramas de autenticação com OpenID Connect (OIDC)](00-CIAM-001/04-engenharia-iam-ciam/arquitetura-oidc.md), veja onde o Keycloak confirma a identidade e onde o Flask decide a leitura. Os [registros do navegador](00-CIAM-001/login-clientes/README.md) mostram quais dessas etapas já têm evidência após o login.

**Os 12 cenários locais passaram com sessões simuladas.** Consegui reproduzir uma perda de acesso mantendo o operador conectado. Na [matriz de testes do Flask](00-CIAM-001/recuperacao-pj/README.md), compare cada previsão com a resposta do servidor e o estado final do pedido.

| Pergunta que a jornada traz | O que a prova ajuda a decidir |
|---|---|
| [Quem pode aprovar o pedido?](00-CIAM-001/04-engenharia-iam-ciam/alcada-na-confirmacao.md) | Veja o que deve acontecer se o representante perder o poder de aprovação com o pedido já aberto. |
| [Qual celular pode abrir o relatório?](00-CIAM-001/04-engenharia-iam-ciam/troca-de-aparelho.md) | Acompanhe as duas sessões para verificar tanto a liberação do novo aparelho quanto a retirada do antigo. |
| [A pessoa ainda pode ler os dados dessa empresa?](00-CIAM-001/04-engenharia-iam-ciam/autorizacao-por-empresa.md) | Compare dois operadores no mesmo relatório e depois altere apenas o vínculo para distinguir perda de permissão de perda de sessão. |
| [Quando o pedido pode ser encerrado?](00-CIAM-001/04-engenharia-iam-ciam/recuperacao-e-uso-unico.md) | Siga a verificação e a primeira leitura para conferir quando a jornada termina e se a aprovação pode ser reutilizada. |

**Até onde vai a prova?** O protótipo e o servidor foram testados separadamente. O [plano de testes com Keycloak](00-CIAM-001/04-engenharia-iam-ciam/README.md#keycloak) identifica a leitura já demonstrada no navegador, três verificações prioritárias e três extensões que dependem de ajustes na aplicação.

<a id="entregas-pendentes-do-ciam-001"></a>

### O que as próximas entregas vão esclarecer

**E se a taxa de login subir e a de recuperação cair?** Quero descobrir se a dificuldade está na orientação, na autorização ou na coleta de dados. A comparação entre períodos ainda será feita com dados fictícios.

| Próxima entrega | Evidência que pretendo reunir | Para que vai servir |
|---|---|---|
| [Repetir a leitura após o login pelo Keycloak](00-CIAM-001/login-clientes/README.md#próxima-verificação) | Comparar duas contas no mesmo relatório e acompanhar uma sessão antes e depois da retirada do vínculo. | Distinguir perda de sessão de perda de permissão e orientar o suporte. |
| [Observar uma pessoa no protótipo](00-CIAM-001/01-produto-e-experiencia/prototipo/README.md#teste) | Registrar a primeira ação sem ajuda e o momento em que a pessoa considera o acesso recuperado. | Escolher qual instrução manter ou ajustar e o que testar novamente. |
| [Excel · Onde a recuperação mudou?](00-CIAM-001/02-dados-e-desempenho/README.md#excel) | Comparar em uma tabela dinâmica as taxas de login e recuperação em dois períodos, por tipo de aparelho. | Localizar em qual grupo investigar os pedidos aprovados que ficaram sem leitura registrada. |
| [SQL · Quais pedidos explicam a diferença?](00-CIAM-001/02-dados-e-desempenho/README.md#sql) | Recalcular as taxas no SQLite e conferir os pedidos do Excel, inclusive duplicidades e tentativas ainda no prazo. | Corrigir erros de contagem antes de atribuir uma queda à experiência do cliente. |
| [PowerPoint · O que testar primeiro?](00-CIAM-001/03-comunicacao-executiva/README.md) | Apresentar em três slides a dificuldade observada, os números conferidos e a recomendação. | Propor à liderança uma ação, como medir seu efeito e qual regra de acesso precisa continuar válida. |

**Como decidir se vale manter a mudança?** O [plano de acompanhamento](00-CIAM-001/README.md#acompanhar-melhoria) mostra como combinar a observação do operador, a taxa de recuperação e os testes de autorização para decidir quando manter, revisar ou interromper a proposta.

## IAM corporativo

O que acontece com uma sessão aberta quando o acesso muda? Essa pergunta também importa para funcionários que mudam de área ou saem da empresa. Em um laboratório separado do caso de clientes, comparo o que mudou no cadastro com o que a pessoa ainda consegue fazer.

<a id="investigacoes-iam"></a>
<a id="investigações-iam"></a>
<a id="do-provisionamento-à-autorização"></a>

### Investigações de acesso

No [diagnóstico de uma entrada interrompida](evidencias/sanitizadas/IAM-006/README.md), cruze os horários dos eventos para localizar a etapa em que Felipe parou. Se a pessoa já entrou, a [comparação entre duas contas no Entra ID e Flask](00-CIAM-001/autenticacao-e-autorizacao/README.md) ajuda a investigar a permissão de leitura.

No [teste de remoção de grupo com a conexão de rede aberta](evidencias/sanitizadas/IAM-009/README.md), compare a leitura do mesmo arquivo antes e depois de reconectar. A [comparação entre a pasta de rede (SMB) e a aplicação Flask](evidencias/investigacao-iam.md#retirada) mostra como escolher o reteste em cada sistema.

<a id="ciclo-de-vida"></a>
<a id="ciclo-de-vida-da-identidade"></a>
<a id="lifecyclejml--joiner--mover--leaver"></a>

### Ciclo de vida da identidade (JML)

| Momento | O que verificar no recurso |
|---|---|
| [Admissão de Ana](evidencias/sanitizadas/IAM-011/README.md) | Compare o acesso antes e depois da ativação para avaliar se a conta respeita a data de início. |
| [Mudança de área de Gabriela](evidencias/sanitizadas/IAM-002/README.md) | Compare a leitura na área anterior com a leitura e a gravação na nova área para avaliar se as permissões acompanham a função. |
| [Desligamento de Carla](evidencias/sanitizadas/IAM-003/README.md) | Relacione o encerramento do vínculo à tentativa de nova entrada e veja o que é possível concluir sobre sessões já abertas. |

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

Como conferir se a mudança chegou ao sistema que vai usá-la? No [piloto de sincronização entre Active Directory (AD) e Entra](evidencias/sanitizadas/PILOTO-HIBRIDO-AD-ENTRA/README.md), acompanhe a alteração de um cargo, uma falha de rede e a verificação no diretório de destino.

Na [recertificação de acessos](evidencias/sanitizadas/IAM-010/README.md), siga uma permissão do inventário à decisão e à nova coleta. Os [scripts em PowerShell](05-automacao/readme.md) permitem repetir a comparação dos grupos e investigar combinações de direitos incompatíveis.

Para investigar outro problema, use o [índice de evidências por assunto](evidencias/README.md). Para acompanhar uma solicitação desde a abertura até a validação, consulte o [histórico dos 11 tickets IAM](00-operacao-itsm/05-fila-tickets.md).

<a id="uso-de-ia-generativa"></a>

<details>
<summary>Escopo das provas e colaboração com IA</summary>

O [histórico das entregas](CHANGELOG.md) delimita o período e os ambientes das coletas de AD e Entra. Os extratos publicados são sanitizados.

Uso ChatGPT e Codex para estudar, revisar código e documentação e apoiar testes. O Codex implementou a interface do protótipo e os testes de navegação. Na [avaliação da sugestão de texto da IA](00-CIAM-001/01-produto-e-experiencia/avaliacao-da-ia.md), compare a promessa do botão com a ação disponível e veja o que ainda requer validação humana.

</details>

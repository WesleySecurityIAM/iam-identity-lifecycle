# Wesley de Sousa Lima · Produtos Digitais e IAM/CIAM

Tenho interesse em **Produtos Digitais com foco em identidade e acesso (IAM/CIAM)**. O tema que mais quero aprofundar é **autorização**, ou seja, quem pode fazer o quê, em nome de qual empresa e em quais condições.

**Experiência:** 1 ano e 10 meses de estágio na IBM, em desenvolvimento mainframe.<br>**Certificação:** AWS Cloud Practitioner.<br>**Contato:** [LinkedIn](https://www.linkedin.com/in/wesley-de-sousa-lima-895a59270)

**Objetivo deste projeto:** devolver o acesso ao cliente PJ que troca de celular, sem enfraquecer a segurança. Descubro em que etapa ele trava, meço quantos pedidos terminam com o acesso recuperado no prazo e escolho o que mudar.

[![Por que um cliente PJ continua sem acesso, mesmo com o pedido aprovado? O caminho tem quatro etapas: pedido no celular novo, aprovação pela empresa, verificação de identidade e acesso de volta. A dúvida está nas duas últimas: onde ele parou?](00-CIAM-001/onde-o-acesso-para.png)](https://wesleysecurityiam.github.io/iam-identity-lifecycle/)

| Comece por | Objetivo |
|---|---|
| **[Protótipo no navegador](https://wesleysecurityiam.github.io/iam-identity-lifecycle/)** | Ver se a pessoa entende o que fazer em cada etapa, inclusive quando algo falha. |
| **[Dados da jornada](00-CIAM-001/02-dados-e-desempenho/README.md)** | Medir quantos pedidos terminam e em que etapa os outros param. |
| **[Regras de acesso](00-CIAM-001/recuperacao-pj/README.md)** | Conferir quem pode aprovar e ler, em 12 cenários de Python e Flask. |
| **[O caso completo](00-CIAM-001/README.md)** | Ligar cada tela à regra do servidor e ao teste que a protege. |
| **[IAM corporativo](#iam-corporativo)** | Acompanhar contas de funcionários com Active Directory e Entra ID. |

As pessoas, as empresas e os dados de negócio são fictícios. Cada prova separa o que observei no laboratório, o que simulei e o que falta validar.

<a id="ciam-001--recuperação-de-acesso-pj"></a>
<a id="recuperacao-pj"></a>
<a id="ciam-001--recuperação-de-acesso-pj-após-troca-de-aparelho"></a>

## CIAM-001 · Um celular novo e um relatório que não abre

> “Troquei de celular. A empresa já aprovou meu pedido. Por que ainda não consigo abrir o relatório?”

O operador de uma conta empresarial precisa voltar a trabalhar no celular novo. O pedido sai do celular, passa pelo computador de um representante da empresa e volta para o operador. **Aprovado não é recuperado:** a recuperação só termina quando o relatório abre no celular novo.

Nos quatro capítulos, mostro o que a tela diz, onde o pedido parou, quantos terminam no prazo e qual mudança eu testaria.

<a id="produto-e-indicadores"></a>
<a id="1-evoluir-a-jornada-digital-no-celular"></a>

### 1. Evolução de produtos e jornadas digitais

**A tela precisa dizer de quem é a vez.** Enquanto a empresa decide, o operador só consulta o pedido, porque quem libera é um representante dela. Depois da aprovação, a vez volta para o operador. Se isso não estiver claro, ele pode insistir sem precisar ou parar achando que já acabou.

<p align="center">
  <img src="00-CIAM-001/01-produto-e-experiencia/prototipo/aprovado.png" width="29%" align="top" alt="Falta um passo: confirme sua identidade. A empresa aprovou e o acesso continua bloqueado.">
  <img src="00-CIAM-001/01-produto-e-experiencia/prototipo/falha.png" width="29%" align="top" alt="Se a verificação falhar, o novo celular continua bloqueado.">
  <img src="00-CIAM-001/01-produto-e-experiencia/prototipo/retomada.png" width="29%" align="top" alt="Se o relatório abrir no novo celular, a recuperação termina.">
</p>

*Depois da aprovação, falta confirmar a identidade. As outras duas telas são finais diferentes: se a verificação falha, o celular continua bloqueado. O símbolo de sucesso só aparece quando o relatório abre.*

- **[Quem age em cada etapa da recuperação?](00-CIAM-001/01-produto-e-experiencia/README.md)** Mapa da jornada entre o celular do operador e o computador do representante.
- **[O que a tela diz em cada momento da recuperação?](00-CIAM-001/01-produto-e-experiencia/prototipo/README.md)** As telas, o motivo de cada texto e os 30 percursos automatizados da navegação.

<a id="2-investigar-problemas-e-oportunidades"></a>

### 2. Investigações de problemas e oportunidades identificadas pelos clientes

**“Aprovado e sem acesso” pode esconder situações diferentes.** Descobrir onde o pedido parou evita mudar a tela quando falta um registro, ou pedir outro login quando falta permissão.

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="00-CIAM-001/02-dados-e-desempenho/onde-cada-pedido-parou-celular.svg">
    <img src="00-CIAM-001/02-dados-e-desempenho/onde-cada-pedido-parou.svg" alt="Quatro pedidos fictícios, todos aprovados pela empresa, com prazo de 15 minutos. Três já tinham o prazo encerrado, e só um deles registrou o acesso de volta. REC-A parou na verificação, que falhou aos 4 minutos. REC-B teve o acesso de volta aos 4 minutos. REC-C não tem registro depois da aprovação, e não dá para saber se a pessoa parou ou se faltou um registro. REC-D ainda estava no prazo, com 8 minutos restantes.">
  </picture>
</p>

| O que o registro mostra | O que eu conferiria com a Engenharia | O que Produto pode melhorar |
|---|---|---|
| **A verificação falhou,** como no REC-A. | O motivo da falha. | A orientação para tentar de novo. |
| **Nada depois da aprovação,** como no REC-C. | Se um registro se perdeu entre o servidor e a coleta dos dados. | O aviso de que falta um passo, se a pessoa parou ali. |
| **A leitura foi recusada,** em [outro teste](00-CIAM-001/04-engenharia-iam-ciam/autorizacao-por-empresa.md#vinculo), fora da imagem. | Qual regra recusou e se ela acertou. | O próximo passo na tela, sem revelar a regra. |

**Eu começaria pelo REC-C.** No REC-A, já sei em que etapa o pedido parou. No REC-C, nem isso. Se a pessoa abriu o relatório e os registros se perderam, o erro está na medição, e não na tela.

- **[Até onde chegou cada pedido aprovado?](00-CIAM-001/02-dados-e-desempenho/aprovacoes-sem-retomada.md)** Os quatro pedidos, evento por evento.
- **[Onde procurar quando o acesso é recusado?](00-CIAM-001/04-engenharia-iam-ciam/README.md)** Do relato do cliente ao motivo registrado no servidor.

<a id="3-acompanhar-indicadores-e-desempenho"></a>

### 3. Acompanhamento de indicadores e análises de desempenho

**Contar aprovações não mostra quantos pedidos terminaram com o acesso recuperado.** Por isso são duas taxas. A de login mede a proporção de tentativas concluídas no prazo. A de recuperação mede a proporção de pedidos que chegaram, também no prazo, à primeira leitura permitida do relatório no aparelho do pedido. Eu compararia as duas antes e depois de mudar a tela.

A amostra fictícia só tem recuperações. A empresa aprovou os quatro pedidos, três completaram o prazo de 15 minutos, e **só um dos três registrou a leitura no celular novo**. O quarto ainda estava no prazo.

- **[Como medir se o acesso voltou?](00-CIAM-001/02-dados-e-desempenho/README.md)** O que conta como sucesso em cada taxa, sem eventos repetidos e com uma contagem por tentativa.
- **[Quantos pedidos terminaram no prazo?](00-CIAM-001/02-dados-e-desempenho/aprovacoes-sem-retomada.md#calculo)** Contagem manual, que confere o cálculo e não mede o efeito das telas.

<a id="4-discovery-e-delivery-com-produto-e-tecnologia"></a>
<a id="4-participar-de-discovery-e-delivery-o-que-eu-levaria-ao-time-de-produto-e-tecnologia"></a>

### 4. Discovery e delivery com Produto e Tecnologia

**A tela pode ficar mais clara sem liberar o que a regra bloqueia.** Durante a espera, “Continuar recuperação” pode parecer um convite para avançar sozinho, mas quem aprova é a empresa. A proposta, sugerida pela IA, usa “Consultar andamento” e diz quem aprova e onde. O caso é individual e mostra como eu levaria a decisão ao time.

- **Discovery · [Qual mensagem de espera deixa claro quem aprova?](00-CIAM-001/01-produto-e-experiencia/prototipo/README.md#espera)** As duas versões da tela, lado a lado. Falta observar pessoas usando cada uma.
- **Delivery · [O que precisa funcionar para a mudança entrar?](00-CIAM-001/01-produto-e-experiencia/hipotese-e-reteste.md)** História de usuário com critérios de aceite para a tela e para o servidor.
- **Resultado · [Como saber se a mudança ajudou?](00-CIAM-001/README.md#acompanhar-melhoria)** Três sinais juntos: a pessoa entendeu, o acesso voltou no prazo e nenhuma regra de acesso regrediu.

**Nos primeiros 30 dias com dados reais,** eu conferiria a medição antes de mudar a tela. Cada pedido tem aprovação, verificação e primeira leitura registradas? Depois ouviria o suporte e escolheria uma hipótese para testar.

<a id="engenharia-ciam"></a>
<a id="login-de-clientes-com-keycloak-e-autorização-no-flask"></a>
<a id="engenharia-de-identidade--como-o-acesso-é-decidido"></a>
<a id="engenharia-iamciam"></a>
<a id="como-a-engenharia-iamciam-testa-as-regras-da-jornada"></a>

## As regras de IAM/CIAM que sustentam a jornada

**Autenticação não é autorização.** O Keycloak confirma quem é o operador. O servidor, em Python e Flask, decide a cada leitura se ele ainda pode ver os dados daquela empresa. A regra junta a permissão de leitura, como no RBAC, com o vínculo e o aparelho, como no ABAC.

Testo cada regra para identificar quais proteções precisam continuar funcionando após uma mudança na jornada. Entre elas estão impedir aprovações sem alçada, bloquear a leitura pelo celular antigo, proteger os dados de outras empresas e recusar uma aprovação reaproveitada.

| Pergunta da jornada | O que o servidor confere | Resultado no Flask local |
|---|---|---|
| **[Quem pode aprovar o pedido?](00-CIAM-001/04-engenharia-iam-ciam/alcada-na-confirmacao.md)** | A alçada do representante na hora de confirmar, e não só ao abrir. | Sem a alçada, responde `403`, e o pedido continua pendente (A02). |
| **[Qual celular pode abrir o relatório?](00-CIAM-001/04-engenharia-iam-ciam/troca-de-aparelho.md)** | O aparelho autorizado, a cada leitura. | O celular novo lê, e o antigo recebe `403` na mesma sessão (D01). |
| **[A pessoa ainda pode ler os dados dessa empresa?](00-CIAM-001/04-engenharia-iam-ciam/autorizacao-por-empresa.md)** | O vínculo atual com a empresa dona do relatório. | Sem o vínculo, a mesma sessão passa de `200` para `403` (L04). |
| **[Quando o pedido pode ser encerrado?](00-CIAM-001/04-engenharia-iam-ciam/recuperacao-e-uso-unico.md)** | A verificação e a primeira leitura no celular novo. | Depois da leitura, usar o pedido de novo retorna `409` (V02). |

<a id="keycloak"></a>

- **[As regras respondem como previsto em cada caso?](00-CIAM-001/recuperacao-pj/README.md)** Sim, nos 12 cenários com sessões simuladas. Cada um muda uma condição e compara a previsão com a resposta do servidor.
- **[Quem confirma a identidade e quem decide a leitura?](00-CIAM-001/04-engenharia-iam-ciam/arquitetura-oidc.md)** O login com OpenID Connect (OIDC) e PKCE, e por que consultar a permissão a cada leitura.
- **[O que o login pelo Keycloak já comprovou no navegador?](00-CIAM-001/login-clientes/README.md)** O operador A entrou e leu o relatório da própria empresa (L01). Falta completar as leituras entre empresas (L02 e L03) e retirar o vínculo com a sessão aberta (L04).

[![Matriz CIAM-001 · 12 cenários](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/actions/workflows/matriz-ciam-001.yml/badge.svg?branch=main)](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/actions/workflows/matriz-ciam-001.yml) [![Protótipo CIAM-001 · 30 percursos](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/actions/workflows/prototipo-ciam-001.yml/badge.svg?branch=main)](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/actions/workflows/prototipo-ciam-001.yml)

*O GitHub Actions repete os 12 cenários a cada push e os 30 percursos a cada mudança no protótipo.*

**Até onde vai a prova?** O protótipo e o servidor foram testados separadamente, e um não comprova o outro. A recuperação inteira, de ponta a ponta, continua em aberto.

<a id="iam-corporativo"></a>
<a id="apêndice--iam-corporativo"></a>
<a id="do-provisionamento-à-autorização"></a>

## IAM corporativo · Active Directory e Microsoft Entra ID

Em um laboratório separado, com contas de funcionários, pergunto **quem pode fazer o quê e a partir de quando**.

<a id="governança-de-acessos"></a>
<a id="governança-e-automação"></a>
<a id="entra-flask"></a>
<a id="autenticação-com-microsoft-entra-id-e-autorização-no-flask"></a>
<a id="autenticação-corporativa-e-autorização"></a>

**Decidir quem pode fazer o quê**

- **[Por que Isabela lê o relatório e Ana não?](iam-corporativo/autenticacao-e-autorizacao/README.md)** As duas entram pelo Entra ID, mas o Flask só entrega o relatório a quem tem permissão.
- **[Dois direitos juntos criam um conflito?](iam-corporativo/evidencias/sanitizadas/IAM-010/14-sod-resultado.md)** Sim. Em um modelo fictício de Compras, a mesma pessoa mantinha fornecedores e aprovava orçamento. A regra de segregação de funções (SoD) apontou o conflito.
- **[Precisa de permissão individual ou o grupo já atende?](iam-corporativo/evidencias/sanitizadas/IAM-008/README.md)** O grupo já atende. A permissão extra sobraria depois de uma mudança de área.
- **[Quem ainda precisa de cada permissão?](iam-corporativo/evidencias/sanitizadas/IAM-010/README.md)** De 15 permissões revisadas, 12 ficaram e 3 saíram, com a retirada confirmada.
- **[A conta de serviço faz só o que a rotina precisa?](iam-corporativo/evidencias/sanitizadas/IAM-005/README.md)** Sim. Lê a entrada, grava a saída e não altera o próprio script.

<a id="ciclo-de-vida"></a>
<a id="ciclo-de-vida-da-identidade"></a>
<a id="ciclo-de-vida-da-identidade-jml"></a>
<a id="lifecyclejml--joiner--mover--leaver"></a>
<a id="identidade-hibrida"></a>
<a id="identidade-híbrida"></a>
<a id="identidade-híbrida-e-aplicações"></a>
<a id="aplicações-identidade-híbrida-e-governança"></a>

**Saber quando a mudança vale, da admissão ao desligamento (JML)**

- **[Tirar o grupo corta a leitura com a conexão aberta?](iam-corporativo/evidencias/sanitizadas/IAM-009/README.md)** Não, só depois de reconectar. [No CIAM-001 é diferente](iam-corporativo/investigacao-iam.md#retirada): o servidor confere o vínculo a cada leitura.
- **O acesso acompanha o cadastro?** [Ana só entrou no dia da admissão](iam-corporativo/evidencias/sanitizadas/IAM-011/README.md) e [Gabriela trocou de permissões ao mudar de área](iam-corporativo/evidencias/sanitizadas/IAM-002/README.md). [O novo cargo no AD chegou ao Entra](iam-corporativo/evidencias/sanitizadas/PILOTO-HIBRIDO-AD-ENTRA/README.md). [A conta de Carla seguia ativa após o desligamento](iam-corporativo/evidencias/sanitizadas/IAM-003/README.md), até a comparação com o RH.

<a id="investigacoes-iam"></a>
<a id="investigações-iam"></a>
<a id="investigações-de-acesso"></a>

**Descobrir o que aconteceu no login**

- **[Por que Felipe não conseguia entrar, se a senha estava certa?](iam-corporativo/evidencias/sanitizadas/IAM-006/README.md)** A senha era aceita, mas estava expirada (`50055`). Dois logs, unidos pelo `Request ID`, mostraram onde o login parava.
- **[Cadastrar o MFA é o mesmo que usá-lo?](iam-corporativo/evidencias/sanitizadas/IAM-007/README.md)** Não. São registros diferentes, e só o evento de entrada mostra o uso.

<a id="fila-de-tickets"></a>
<a id="índice-e-escopo"></a>
<a id="automação-e-evidências"></a>

**Para ir mais fundo:** [todos os casos](iam-corporativo/README.md) · [os 11 tickets](iam-corporativo/operacao-itsm/fila-de-tickets.md) · [código e automação](iam-corporativo/automacao/README.md) · [datas e ambientes](CHANGELOG.md)

<a id="uso-de-ia-generativa"></a>

## Como uso IA generativa

Uso IA generativa para estudar, programar e revisar. Confiro cada sugestão antes de aceitar.

- **Eu** escolhi o caso, executei o laboratório e o login pelo Keycloak e decido o que entra no portfólio.
- **A IA** implementou o protótipo, as duas versões da tela de espera e os percursos de navegação, desenhou o quadro dos quatro pedidos, levou os testes para o GitHub Actions e ajudou a escrever e revisar a documentação.

**[A sugestão da IA descreve o que o botão faz?](00-CIAM-001/01-produto-e-experiencia/avaliacao-da-ia.md)** Comparação entre o que “Consultar andamento” promete e o que o toque faz. A decisão depende do teste com pessoas.

<a id="entregas-pendentes-do-ciam-001"></a>
<a id="o-que-as-próximas-entregas-vão-esclarecer"></a>

## O que ainda falta

- **Retirar o vínculo depois do login pelo Keycloak.** [Repetir L02 a L04 no navegador](00-CIAM-001/login-clientes/README.md#próxima-verificação) para separar perda de sessão de perda de permissão.
- **Observar pessoas no protótipo.** [Registrar a primeira ação, sem ajuda](00-CIAM-001/01-produto-e-experiencia/prototipo/README.md#teste), e decidir qual mensagem manter.
- **Ouvir o que clientes PJ já relataram em público.** Contar em que etapa cada relato parou, sem nomes e sem comparar bancos.
- **Comparar dois períodos no Excel e no SQL.** [Localizar a diferença por aparelho](00-CIAM-001/02-dados-e-desempenho/README.md#excel) e [conferir os mesmos pedidos](00-CIAM-001/02-dados-e-desempenho/README.md#sql).
- **Levar a recomendação em três slides.** [Jornada, evidência e decisão](00-CIAM-001/03-comunicacao-executiva/README.md).

Depois do CIAM-001, os próximos passos são repetir a comparação em Python e proteger uma API com token de acesso.

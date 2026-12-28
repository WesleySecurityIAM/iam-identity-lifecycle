# Wesley de Sousa Lima · Produtos Digitais e IAM/CIAM

Tenho interesse em **Produtos Digitais com foco em identidade e acesso (IAM/CIAM)**. O tema que mais quero aprofundar é **autorização**, ou seja, quem pode fazer o quê, em nome de qual empresa e em quais condições.

**Experiência:** 1 ano e 10 meses de estágio na IBM, em desenvolvimento mainframe.<br>**Certificação:** AWS Cloud Practitioner.<br>**Contato:** [LinkedIn](https://www.linkedin.com/in/wesley-de-sousa-lima-895a59270)

**Objetivo deste projeto:** devolver o acesso ao cliente PJ que troca de celular, sem enfraquecer a segurança. Descubro em que etapa ele trava, meço quantos voltam a trabalhar e escolho o que mudar.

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

<a id="produto-e-indicadores"></a>
<a id="1-evoluir-a-jornada-digital-no-celular"></a>

### 1. Evolução de produtos e jornadas digitais

**A tela precisa dizer de quem é a vez.** Enquanto a empresa decide, o operador só pode consultar o pedido. Depois da aprovação, a próxima ação volta a ser dele.

<p align="center">
  <img src="00-CIAM-001/01-produto-e-experiencia/prototipo/aprovado.png" width="29%" align="top" alt="Falta um passo: confirme sua identidade. A empresa aprovou e o acesso continua bloqueado.">
  <img src="00-CIAM-001/01-produto-e-experiencia/prototipo/falha.png" width="29%" align="top" alt="Se a verificação falhar, o novo celular continua bloqueado.">
  <img src="00-CIAM-001/01-produto-e-experiencia/prototipo/retomada.png" width="29%" align="top" alt="Se o relatório abrir no novo celular, a recuperação termina.">
</p>

*A empresa aprovou, mas falta confirmar a identidade. Se a verificação falha, o celular continua bloqueado. O símbolo de sucesso só aparece quando o relatório abre.*

- **[Quem age em cada etapa da recuperação?](00-CIAM-001/01-produto-e-experiencia/README.md)** Mapa da jornada entre o celular do operador e o computador do representante.
- **[O que a tela diz em cada momento da recuperação?](00-CIAM-001/01-produto-e-experiencia/prototipo/README.md)** As telas, o motivo de cada texto e os 30 percursos automatizados da navegação.

<a id="2-investigar-problemas-e-oportunidades"></a>

### 2. Investigações de problemas e oportunidades identificadas pelos clientes

**“Aprovado e sem acesso” pode ter três causas.** Para o cliente, as três parecem iguais. Para o time, cada uma pede uma ação diferente.

| O que pode ter acontecido | O que eu conferiria primeiro |
|---|---|
| **A verificação falhou,** como no REC-A. | O motivo da falha e se a tela orienta a tentar de novo. |
| **Um registro se perdeu,** hipótese para o REC-C. | O servidor contra a coleta, pelo mesmo pedido, antes de mexer na tela. |
| **A leitura foi recusada,** como no [teste do vínculo](00-CIAM-001/04-engenharia-iam-ciam/autorizacao-por-empresa.md#vinculo). | O motivo registrado no servidor. Um novo login não devolve a permissão. |

![Linha do tempo dos quatro pedidos, com prazo de 15 minutos. REC-A foi aprovado e a verificação falhou aos 4 minutos. REC-B foi aprovado, verificado e leu o relatório aos 4 minutos. REC-C não tem evento depois da aprovação. REC-D ainda tinha 8 minutos no corte da análise.](00-CIAM-001/02-dados-e-desempenho/linha-do-tempo.svg)

- **[Até onde chegou cada pedido aprovado?](00-CIAM-001/02-dados-e-desempenho/aprovacoes-sem-retomada.md)** Os quatro pedidos do gráfico, evento por evento.
- **[Onde procurar quando o acesso é recusado?](00-CIAM-001/04-engenharia-iam-ciam/README.md)** Do relato do cliente ao motivo registrado no servidor.

<a id="3-acompanhar-indicadores-e-desempenho"></a>

### 3. Acompanhamento de indicadores e análises de desempenho

**Contar aprovações esconde quem não voltou a trabalhar.** Na amostra, a empresa aprovou quatro pedidos. Três completaram o prazo de 15 minutos, e **só um dos três registrou a leitura no celular novo**.

- **[Como medir se o operador voltou a trabalhar?](00-CIAM-001/02-dados-e-desempenho/README.md)** Definição das taxas de login e de recuperação, com prazo, sem eventos repetidos e com uma contagem por tentativa.
- **[Quantos pedidos terminaram no prazo?](00-CIAM-001/02-dados-e-desempenho/aprovacoes-sem-retomada.md#calculo)** Contagem manual, que confere o cálculo e não mede o efeito das telas.

<a id="4-discovery-e-delivery-com-produto-e-tecnologia"></a>
<a id="4-participar-de-discovery-e-delivery-o-que-eu-levaria-ao-time-de-produto-e-tecnologia"></a>

### 4. Discovery e delivery com Produto e Tecnologia

**Melhorar a jornada sem abrir a porta.** Cada mudança de texto anda junto com o controle de acesso que não pode regredir. O caso é individual e mostra como eu levaria a decisão ao time.

- **[Qual mensagem de espera deixa claro quem aprova?](00-CIAM-001/01-produto-e-experiencia/prototipo/README.md#espera)** Duas versões da tela. A proposta, sugerida pela IA, troca “Continuar recuperação” por “Consultar andamento”. Falta observar pessoas usando as duas.
- **[O que precisa funcionar para a mudança entrar?](00-CIAM-001/01-produto-e-experiencia/hipotese-e-reteste.md)** História de usuário com critérios de aceite para a tela e para o servidor.
- **[Como saber se a mudança ajudou?](00-CIAM-001/README.md#acompanhar-melhoria)** Três sinais juntos: a pessoa entendeu, o acesso voltou no prazo e nenhuma regra de acesso regrediu.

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

Em um laboratório separado, faço a mesma pergunta para funcionários: **o que mudou no cadastro e o que a pessoa ainda consegue fazer?**

<a id="investigacoes-iam"></a>
<a id="investigações-iam"></a>
<a id="investigações-de-acesso"></a>

**Investigar um problema de acesso**

- **[Por que Felipe não conseguia entrar, se a senha estava certa?](evidencias/sanitizadas/IAM-006/README.md)** A senha era aceita, mas estava expirada (`50055`). Dois logs do Entra, unidos pelo `Request ID`, mostraram onde o login parava.
- **[Tirar o grupo corta a leitura com a conexão aberta?](evidencias/sanitizadas/IAM-009/README.md)** Não. A leitura só foi negada depois de reconectar.
- **[Por que o console do diretório parou de abrir?](06-troubleshooting/2026-09-11-aduc-rede-nat/README.md)** A máquina virtual do domínio estava sem rede, com o serviço de NAT parado.

<a id="ciclo-de-vida"></a>
<a id="ciclo-de-vida-da-identidade"></a>
<a id="ciclo-de-vida-da-identidade-jml"></a>
<a id="lifecyclejml--joiner--mover--leaver"></a>

**Acompanhar a identidade da entrada ao desligamento (JML)**

- **[A conta de Ana respeita a data de início?](evidencias/sanitizadas/IAM-011/README.md)** Sim. A entrada foi negada na véspera e liberada com MFA no dia da admissão.
- **[As permissões de Gabriela acompanham a nova área?](evidencias/sanitizadas/IAM-002/README.md)** Sim. Ela perdeu a leitura antiga, ganhou a nova e continuou sem criar arquivos.
- **[O desligamento de Carla impede uma nova entrada?](evidencias/sanitizadas/IAM-003/README.md)** Sim. A nova tentativa foi negada (`50057`). A prova não cobre sessões já abertas.

<a id="governança-de-acessos"></a>
<a id="governança-e-automação"></a>

**Manter só o acesso necessário (menor privilégio)**

- **[Quem ainda precisa de cada permissão?](evidencias/sanitizadas/IAM-010/README.md)** De 15 permissões revisadas, 12 ficaram e 3 saíram. A coleta final confirmou a retirada.
- **[A conta de serviço faz só o que a rotina precisa?](evidencias/sanitizadas/IAM-005/README.md)** Sim. Ela lê a entrada, grava a saída e não consegue alterar o próprio script.

<a id="entra-flask"></a>
<a id="autenticação-com-microsoft-entra-id-e-autorização-no-flask"></a>
<a id="autenticação-corporativa-e-autorização"></a>
<a id="identidade-hibrida"></a>
<a id="identidade-híbrida"></a>
<a id="identidade-híbrida-e-aplicações"></a>
<a id="aplicações-identidade-híbrida-e-governança"></a>

**Conectar aplicações e diretórios**

- **[Por que Isabela lê o relatório e Ana não?](00-CIAM-001/autenticacao-e-autorizacao/README.md)** As duas entram pelo Entra ID, mas o Flask só entrega o relatório a quem tem permissão.
- **[A mudança de cargo chegou ao Entra?](evidencias/sanitizadas/PILOTO-HIBRIDO-AD-ENTRA/README.md)** Sim, na ida e na volta, em um piloto de sincronização com o Active Directory.

<a id="fila-de-tickets"></a>
<a id="índice-e-escopo"></a>
<a id="automação-e-evidências"></a>

**Para ir mais fundo:** [mapa de evidências](evidencias/README.md) · [os 11 tickets](00-operacao-itsm/05-fila-tickets.md) · [código e automação](05-automacao/readme.md) · [datas e ambientes](CHANGELOG.md)

<a id="uso-de-ia-generativa"></a>

## Como uso IA generativa

Uso ChatGPT, Codex e Claude para estudar, programar e revisar. Confiro cada sugestão antes de aceitar.

- **Eu** escolhi o caso, executei o laboratório e o login pelo Keycloak e decido o que entra no portfólio.
- **Codex** implementou o protótipo, as duas versões da tela de espera e os percursos de navegação, e apoiou a documentação.
- **Claude** revisou e reescreveu as páginas, levou os testes para o GitHub Actions, desenhou a linha do tempo e corrigiu a tela de aprovação, que mostrava sucesso antes da hora.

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

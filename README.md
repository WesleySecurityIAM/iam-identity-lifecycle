# Wesley de Sousa Lima · Produtos Digitais e IAM/CIAM

Busco estágio em **Produtos Digitais com foco em identidade e acesso**. Investigo por que um cliente PJ fica sem acesso no celular, juntando jornada, dados e regras de acesso, para decidir o que mudar sem enfraquecer a segurança.

**As pessoas, as empresas e os dados de negócio são fictícios.** Cada prova diz o que observei no laboratório, o que simulei e o que ainda preciso validar.

<a id="ciam-001--recuperação-de-acesso-pj"></a>

<a id="recuperacao-pj"></a>
<a id="ciam-001--recuperação-de-acesso-pj-após-troca-de-aparelho"></a>

## CIAM-001 · Um celular novo e um relatório que não abre

> “Troquei de celular. A empresa já aprovou meu pedido. Por que ainda não consigo abrir o relatório?”

O operador de uma conta empresarial precisa voltar a trabalhar no celular novo. O pedido sai do celular dele, passa pelo computador de um representante da empresa e volta para ele. **Aprovado não é recuperado:** a recuperação só termina quando o relatório abre no celular novo. [Do pedido à primeira leitura autorizada: o caso completo](00-CIAM-001/README.md).

**Como ler.** Primeiro vêm quatro capítulos de Produto, um para cada atribuição do estágio. Depois, as regras de IAM/CIAM que sustentam a jornada. Cada link é a pergunta que a prova responde.

<a id="produto-e-indicadores"></a>
<a id="1-evoluir-a-jornada-digital-no-celular"></a>

### 1. Apoiar a evolução de produtos e jornadas digitais

**A tela precisa dizer quem age agora.** Enquanto a empresa decide, o operador só pode consultar o pedido. Depois da aprovação, a próxima ação volta a ser dele.

- **[Quem age em cada etapa da recuperação?](00-CIAM-001/01-produto-e-experiencia/README.md)** Mapa da jornada entre o celular do operador e o computador do representante. Mostra os quatro momentos do pedido e o que o operador precisa saber em cada um.
- **[O que a tela diz depois da aprovação?](00-CIAM-001/01-produto-e-experiencia/prototipo/README.md#aprovado)** Protótipo com marca neutra e dados fictícios. A tela avisa que ainda falta confirmar a identidade. O símbolo de sucesso só aparece quando o relatório abre.

<p align="center">
  <img src="00-CIAM-001/01-produto-e-experiencia/prototipo/aprovado.png" width="29%" alt="Falta um passo: confirme sua identidade. A empresa aprovou e o acesso continua bloqueado.">
  <img src="00-CIAM-001/01-produto-e-experiencia/prototipo/falha.png" width="29%" alt="Se a verificação falhar, o novo celular continua bloqueado.">
  <img src="00-CIAM-001/01-produto-e-experiencia/prototipo/retomada.png" width="29%" alt="Se o relatório abrir no novo celular, a recuperação termina.">
</p>

*Aprovação, verificação sem sucesso e acesso recuperado. Para percorrer as telas, [baixe o ZIP](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/raw/refs/heads/main/00-CIAM-001/01-produto-e-experiencia/prototipo/CIAM-001.zip), extraia os arquivos e abra `index.html`. Os 30 percursos de navegação rodam no GitHub Actions a cada mudança no protótipo.*

[![Protótipo CIAM-001 · 30 percursos](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/actions/workflows/prototipo-ciam-001.yml/badge.svg?branch=main)](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/actions/workflows/prototipo-ciam-001.yml)

<a id="2-investigar-problemas-e-oportunidades"></a>

### 2. Apoiar investigações de problemas e oportunidades identificadas pelos clientes

**“Aprovado e sem acesso” pode ter três causas.** A verificação falhou, a leitura foi recusada ou a coleta perdeu um evento. Para o cliente, as três parecem iguais, mas cada uma pede uma ação diferente. Antes de mudar a tela, descubro qual delas aconteceu.

- **[Até onde chegou cada pedido aprovado?](00-CIAM-001/02-dados-e-desempenho/aprovacoes-sem-retomada.md)** Linha do tempo de quatro pedidos fictícios no CSV de eventos. Em dois deles, a empresa aprovou e não houve leitura no prazo. No REC-A, a verificação falhou. No REC-C, o último evento é a aprovação, então eu conferiria primeiro se a coleta perdeu a leitura.

A terceira causa, uma recusa de leitura com o operador já logado, depende de uma regra do servidor. Ela está testada nas [regras de IAM/CIAM](#engenharia-ciam), mais abaixo.

<a id="3-acompanhar-indicadores-e-desempenho"></a>

### 3. Auxiliar no acompanhamento de indicadores e análises de desempenho

**Contar aprovações esconde quem não voltou a trabalhar.** Por isso, a recuperação só conta quando o relatório abre no celular novo, depois da aprovação e da verificação.

- **[Como medir se o operador voltou a trabalhar?](00-CIAM-001/02-dados-e-desempenho/README.md)** Definição das taxas de conclusão do login e da recuperação, com janela de observação, remoção de eventos duplicados e uma contagem por tentativa. Mostra por que a aprovação é só uma etapa intermediária.
- **[Quantos pedidos terminaram no prazo?](00-CIAM-001/02-dados-e-desempenho/aprovacoes-sem-retomada.md#calculo)** Contagem manual dos quatro pedidos. Três completaram a janela de 15 minutos, e **um dos três registrou a retomada**. O quarto ainda estava no prazo. A amostra confere o cálculo e não mede o efeito das telas.

<a id="4-discovery-e-delivery-com-produto-e-tecnologia"></a>

### 4. Participar de discovery e delivery: o que eu levaria ao time de Produto e Tecnologia

**Melhorar a jornada sem abrir a porta.** O caso é individual e mostra como eu levaria a decisão ao time. Cada mudança de texto vem junto com o controle de acesso que não pode regredir.

- **[Qual mensagem de espera deixa claro quem aprova?](00-CIAM-001/01-produto-e-experiencia/prototipo/README.md#espera)** Duas versões da tela de espera. A proposta, sugerida pela IA, troca “Continuar recuperação” por “Consultar andamento” e diz quem aprova e onde. Ainda falta observar pessoas usando as duas.
- **[O que precisa funcionar para a mudança entrar?](00-CIAM-001/01-produto-e-experiencia/hipotese-e-reteste.md#proposta-para-o-backlog)** História de usuário com três critérios de aceite. Consultar mantém o pedido pendente, só quem tem alçada aprova e o sucesso só aparece com o relatório aberto.
- **[Como saber se a mudança ajudou?](00-CIAM-001/README.md#acompanhar-melhoria)** Plano de acompanhamento com três sinais: compreensão no reteste, recuperação no prazo e controles de acesso intactos. Também diz quando interromper a mudança.

**Nos primeiros 30 dias com dados reais,** eu começaria pela cobertura dos eventos: cada pedido tem início, aprovação, verificação e primeira leitura registrados? Depois ouviria o suporte sobre o relato “a empresa aprovou e não consigo abrir”, separaria login e recuperação por tipo de aparelho e escolheria uma hipótese para testar. A mudança na tela viria depois da medição, junto com o controle de acesso que não pode regredir.

<a id="engenharia-ciam"></a>
<a id="keycloak"></a>
<a id="login-de-clientes-com-keycloak-e-autorização-no-flask"></a>
<a id="engenharia-de-identidade--como-o-acesso-é-decidido"></a>

<a id="engenharia-iamciam"></a>
<a id="como-a-engenharia-iamciam-testa-as-regras-da-jornada"></a>

## As regras de IAM/CIAM que sustentam a jornada

O operador pode ter entrado e, mesmo assim, receber uma recusa ao abrir o relatório. **Autenticar não é autorizar:** o Keycloak confirma quem é o operador, e o Flask decide a cada leitura se ele ainda pode ver os dados daquela empresa.

- **[Quem confirma a identidade e quem decide a leitura?](00-CIAM-001/04-engenharia-iam-ciam/arquitetura-oidc.md)** Diagramas do login com OpenID Connect (OIDC) e da decisão no Flask. Mostram que o servidor identifica o operador pelo emissor e pelo identificador do token (`iss` e `sub`), e não pelo e-mail.
- **[O que o login pelo Keycloak já comprovou no navegador?](00-CIAM-001/login-clientes/README.md#resultados-no-navegador)** Registros de 16/12. O operador A entrou e leu o relatório da própria empresa (L01). As leituras entre empresas (L02 e L03) estão parciais, e a retirada do vínculo (L04) ainda falta no navegador.
- **[As regras respondem como previsto em cada caso?](00-CIAM-001/recuperacao-pj/README.md)** Matriz de 12 cenários no Flask local, com sessões simuladas. Cada caso compara a previsão com a resposta e o estado final do pedido. O GitHub Actions repete os 12 a cada push.

[![Matriz CIAM-001 · 12 cenários](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/actions/workflows/matriz-ciam-001.yml/badge.svg?branch=main)](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/actions/workflows/matriz-ciam-001.yml)

| Pergunta da jornada | O que o servidor confere | Resultado no Flask local |
|---|---|---|
| [Quem pode aprovar o pedido?](00-CIAM-001/04-engenharia-iam-ciam/alcada-na-confirmacao.md) | A alçada do representante na hora de confirmar, e não só ao abrir o pedido. | Quem perdeu a alçada recebe `403` ao confirmar, e o pedido continua pendente (A02). |
| [Qual celular pode abrir o relatório?](00-CIAM-001/04-engenharia-iam-ciam/troca-de-aparelho.md) | O aparelho autorizado, a cada leitura. | Depois da troca, o celular novo lê e o antigo recebe `403` na mesma sessão (D01). |
| [A pessoa ainda pode ler os dados dessa empresa?](00-CIAM-001/04-engenharia-iam-ciam/autorizacao-por-empresa.md) | O vínculo atual com a empresa dona do relatório. | Sem o vínculo, a mesma sessão passa de `200` para `403`, sem expor o relatório (L04). |
| [Quando o pedido pode ser encerrado?](00-CIAM-001/04-engenharia-iam-ciam/recuperacao-e-uso-unico.md) | A verificação e a primeira leitura no celular novo. | Se a verificação falha, os dois aparelhos ficam como estavam (V01). Depois da leitura, repetir o pedido retorna `409` (V02). |

**Até onde vai a prova?** O protótipo e o servidor foram testados separadamente. A matriz usa sessões simuladas, e no navegador estão comprovados o login e a leitura L01. O [plano de testes com Keycloak](00-CIAM-001/04-engenharia-iam-ciam/README.md#keycloak) separa as três verificações prioritárias das extensões que dependem de ajustes na aplicação.

<a id="uso-de-ia-generativa"></a>

## Como uso IA generativa

Uso ChatGPT, Codex e Claude para estudar, programar e revisar. Confiro cada sugestão antes de aceitar.

- **Codex** implementou a interface do protótipo, as duas versões da tela de espera e os 30 percursos de navegação, e apoiou a documentação.
- **Claude** fez uma segunda revisão do portfólio, criou os workflows do GitHub Actions e corrigiu a tela de aprovação, que mostrava o símbolo de sucesso antes de o relatório abrir.
- **Eu** escolhi o caso, executei o laboratório e o login pelo Keycloak e decido o que entra no portfólio.

**[A sugestão da IA descreve o que o botão faz?](00-CIAM-001/01-produto-e-experiencia/avaliacao-da-ia.md)** Comparação entre o que “Consultar andamento” promete e o que o botão faz. A decisão de aceitar, ajustar ou descartar a sugestão depende do teste com pessoas, ainda pendente.

<a id="entregas-pendentes-do-ciam-001"></a>
<a id="o-que-as-próximas-entregas-vão-esclarecer"></a>

## O que ainda falta

As próximas entregas completam os capítulos que hoje só têm plano.

- **Retirar o vínculo depois do login pelo Keycloak.** [Repetir L02–L04 no navegador](00-CIAM-001/login-clientes/README.md#próxima-verificação) para separar perda de sessão de perda de permissão na sessão criada pelo login.
- **Observar pessoas no protótipo.** [Registrar a primeira ação, sem ajuda](00-CIAM-001/01-produto-e-experiencia/prototipo/README.md#teste), e decidir qual mensagem manter.
- **Comparar períodos no Excel e no SQL.** Ampliar a base fictícia, [localizar a diferença por tipo de aparelho no Excel](00-CIAM-001/02-dados-e-desempenho/README.md#excel) e [conferir os mesmos pedidos no SQLite](00-CIAM-001/02-dados-e-desempenho/README.md#sql).
- **Levar a recomendação em três slides.** [Jornada, evidência e decisão](00-CIAM-001/03-comunicacao-executiva/README.md), com o indicador de acompanhamento e a regra de acesso que precisa continuar valendo.

<a id="iam-corporativo"></a>
<a id="investigacoes-iam"></a>
<a id="investigações-iam"></a>
<a id="do-provisionamento-à-autorização"></a>
<a id="investigações-de-acesso"></a>
<a id="ciclo-de-vida"></a>
<a id="ciclo-de-vida-da-identidade"></a>
<a id="ciclo-de-vida-da-identidade-jml"></a>
<a id="lifecyclejml--joiner--mover--leaver"></a>
<a id="entra-flask"></a>
<a id="autenticação-com-microsoft-entra-id-e-autorização-no-flask"></a>
<a id="autenticação-corporativa-e-autorização"></a>
<a id="identidade-hibrida"></a>
<a id="identidade-híbrida"></a>
<a id="identidade-híbrida-e-aplicações"></a>
<a id="aplicações-identidade-híbrida-e-governança"></a>
<a id="governança-de-acessos"></a>
<a id="governança-e-automação"></a>
<a id="fila-de-tickets"></a>
<a id="índice-e-escopo"></a>
<a id="automação-e-evidências"></a>

## Apêndice · IAM corporativo

Em um laboratório separado, com Active Directory e Microsoft Entra ID, faço a mesma pergunta para funcionários: o que mudou no cadastro e o que a pessoa ainda consegue fazer?

**Investigar um problema de acesso**

- **[Por que Felipe não conseguia entrar, se a senha estava certa?](evidencias/sanitizadas/IAM-006/README.md)** Eventos do Entra cruzados pelo Request ID. A senha passava, mas a entrada parava por senha expirada (`50055`) até ele concluir a troca.
- **[A leitura para quando o grupo é removido com a conexão aberta?](evidencias/sanitizadas/IAM-009/README.md)** Mesmo arquivo lido antes e depois da retirada. A conexão aberta continuou lendo, e a leitura só foi negada depois de reconectar.
- **[Por que o console do diretório parou de abrir?](06-troubleshooting/2026-09-11-aduc-rede-nat/README.md)** Falha não planejada em 11/09. A máquina virtual do domínio estava sem rede porque o serviço de NAT do VMware tinha parado.

**Ciclo de vida da identidade (JML)**

- **[A conta de Ana respeita a data de início?](evidencias/sanitizadas/IAM-011/README.md)** Entrada bloqueada na véspera e liberada no dia da admissão, com MFA.
- **[As permissões de Gabriela acompanham a nova área?](evidencias/sanitizadas/IAM-002/README.md)** Leitura da área antiga negada, leitura financeira permitida e criação de arquivo negada.
- **[O desligamento de Carla impede uma nova entrada?](evidencias/sanitizadas/IAM-003/README.md)** Conta desabilitada, grupo retirado e nova entrada bloqueada. A prova não cobre sessões já abertas.

**Aplicações e governança**

- **[Por que Isabela lê o relatório e Ana não?](00-CIAM-001/autenticacao-e-autorizacao/README.md)** Login corporativo pelo Entra ID: as duas entram, e o Flask entrega o relatório só a quem tem permissão.
- **[A mudança de cargo chegou ao Entra?](evidencias/sanitizadas/PILOTO-HIBRIDO-AD-ENTRA/README.md)** Piloto de sincronização do Active Directory para o Entra, com alteração e reversão de um cargo.
- **[Quem ainda precisa de cada permissão?](evidencias/sanitizadas/IAM-010/README.md)** Recertificação do inventário à decisão e à nova coleta. A conferência final encontrou oito associações conformes.

[Índice de evidências por assunto](evidencias/README.md) · [Histórico dos 11 tickets IAM](00-operacao-itsm/05-fila-tickets.md) · [Scripts em PowerShell](05-automacao/readme.md) · [Período e ambientes das coletas](CHANGELOG.md). Os extratos publicados são sanitizados.

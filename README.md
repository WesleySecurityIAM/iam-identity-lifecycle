# Wesley de Sousa Lima · Produtos Digitais e IAM/CIAM

Tenho interesse em **Produtos Digitais com foco em identidade e acesso (IAM/CIAM)**. A **autenticação** confirma quem é a pessoa. A **autorização** decide o que ela pode fazer, em nome de qual empresa e em quais condições. É o tema que mais quero aprofundar.

**Experiência:** 1 ano e 10 meses de estágio na IBM, em desenvolvimento mainframe, com COBOL, SQL, Db2 e métodos ágeis.<br>**Certificação:** AWS Cloud Practitioner · **Contato:** [LinkedIn](https://www.linkedin.com/in/wesley-de-sousa-lima-895a59270)

**Prefere começar pela técnica?** Vá para [As regras de IAM/CIAM por trás da tela](#engenharia-ciam).

<a id="ciam-001--recuperação-de-acesso-pj"></a>
<a id="recuperacao-pj"></a>
<a id="ciam-001--recuperação-de-acesso-pj-após-troca-de-aparelho"></a>

## CIAM-001 · Um celular novo e um relatório que não abre

> “Troquei de celular. A empresa já aprovou meu pedido. Por que ainda não consigo abrir o relatório?”

**Porque aprovado não é recuperado.** A empresa já fez a parte dela, mas o operador, que usa a conta, ainda precisa confirmar quem é. O acesso só volta quando o relatório abre.

<p>
  <a href="https://wesleysecurityiam.github.io/iam-identity-lifecycle/">
  <picture>
    <source media="(max-width: 600px)" srcset="00-CIAM-001/aprovado-e-bloqueado-celular.png">
    <img src="00-CIAM-001/aprovado-e-bloqueado.png" alt="O problema: pedido aprovado, relatório bloqueado. A primeira versão da tela mostra o título Pedido aprovado e um sinal de certo, que fazem parecer que acabou. Logo abaixo, um aviso marcado em laranja diz que o acesso ainda está bloqueado. Ainda falta o cliente confirmar quem é.">
  </picture>
  </a>
</p>

**Por que isso importa?** O celular já concentra 63% das transações digitais de empresas ([Febraban, 2026](https://cmsarquivos.febraban.org.br/Arquivos/documentos/PDF/Pesquisa%20Febraban%202026.pdf)). Sem explicação, o cliente pode insistir ou desistir. Sem conferência, outra pessoa pode ver os dados da empresa.

**Objetivo:** devolver o acesso ao cliente PJ que troca de celular, sem enfraquecer a segurança.<br>**Proposta: a tela passa a dizer quem precisa agir e o que falta.** As regras de acesso continuam as mesmas.<br>**Hoje:** das quatro mudanças que proponho na tela, duas estão prontas. Falta testar com pessoas.

**A história tem quatro partes, e cada uma prepara a próxima:**

1. **[Produto](#produto-e-indicadores):** percorro a jornada do cliente e vejo se a tela diz de quem é a vez.
2. **[Investigação](#2-investigar-problemas-e-oportunidades):** descubro onde o pedido parou, para não consertar a coisa errada.
3. **[Indicadores](#3-acompanhar-indicadores-e-desempenho):** conto quantos recuperam o acesso no prazo, para saber o tamanho do problema.
4. **[Decisão](#4-discovery-e-delivery-com-produto-e-tecnologia):** escolho o que mudar primeiro e como saber se ajudou.

*Caso fictício, com base [no que os bancos publicam para empresas](00-CIAM-001/01-produto-e-experiencia/README.md#referencias). `Planejado` marca o que ainda não entreguei.*

<a id="produto-e-indicadores"></a>
<a id="1-evoluir-a-jornada-digital-no-celular"></a>
<a id="1-evolução-de-produtos-e-jornadas-digitais"></a>
<a id="1-produto--a-pessoa-sabe-o-que-fazer-em-cada-etapa"></a>

### 1. Produto · A pessoa sabe o que fazer em cada etapa da jornada?

**Só se a tela disser de quem é a vez.** Enquanto a empresa decide, o operador só acompanha. Depois da aprovação, a vez volta para ele. Sem esse aviso, ele pode parar achando que já acabou.

Na primeira versão, o sinal de certo aparecia já na aprovação. **Agora, o sucesso só aparece quando o relatório abre:**

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="00-CIAM-001/01-produto-e-experiencia/prototipo/depois-da-aprovacao-celular.png">
    <img src="00-CIAM-001/01-produto-e-experiencia/prototipo/depois-da-aprovacao.png" alt="O que a tela diz depois que a empresa aprova. Um, falta confirmar a identidade: a tela diz Falta um passo: confirme sua identidade, e o relatório continua bloqueado. Dois, a verificação falhou: a tela diz Verificação sem sucesso, e o relatório continua bloqueado. Três, o relatório abriu: a tela diz Acesso recuperado.">
  </picture>
</p>

**Isso acontece de verdade?** Sim. No Itaú Empresas, o operador que instala o iToken, o código de segurança do banco, [espera um representante liberar](https://www.itau.com.br/atendimento-itau/para-empresas/itoken/quais-sao-os-tipos-de-itoken-e-como-faco-o-cadastro). No computador, mesmo liberado, ainda falta entrar de novo e pedir o iToken.

- **[Testar o protótipo no navegador](https://wesleysecurityiam.github.io/iam-identity-lifecycle/)** Você segue o pedido no lugar do operador, sem instalar nada.
- **[Quem age em cada etapa?](00-CIAM-001/01-produto-e-experiencia/README.md)** O mapa da jornada, e por que o celular novo não é liberado na hora.
- **[O que a tela diz em cada momento?](00-CIAM-001/01-produto-e-experiencia/prototipo/README.md)** As telas antes e depois, com o motivo de cada texto.

*A tela mostra o que o cliente vê. Para saber onde ele parou, é preciso olhar o registro do pedido.*

<a id="2-investigar-problemas-e-oportunidades"></a>
<a id="2-investigações-de-problemas-e-oportunidades-identificadas-pelos-clientes"></a>

### 2. Investigação · Em que etapa o pedido parou?

**De dois pedidos aprovados, um parou na confirmação de identidade. Do outro, ainda não dá para saber.** Os dois clientes fazem a mesma reclamação. Quem mostra a diferença é o registro, onde o sistema anota cada etapa.

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="00-CIAM-001/02-dados-e-desempenho/mesma-queixa-celular.png">
    <img src="00-CIAM-001/02-dados-e-desempenho/mesma-queixa.png" alt="A mesma reclamação, dois problemas diferentes. Dois clientes dizem: A empresa aprovou, e eu continuo sem acesso. No cliente 1, a confirmação de identidade falhou, e falta descobrir por quê. No cliente 2, nada foi registrado depois da aprovação, e falta descobrir se ele parou ali ou se o registro se perdeu.">
  </picture>
</p>

**Por que olhar isso antes de mudar a tela?** Para não consertar a coisa errada. Se o relatório abriu e o registro se perdeu, o erro está na medição. Por isso, eu começaria pelo pedido sem registro.

**Isso acontece de verdade?** A confirmação falha, sim: o Itaú avisa que o representante não identificado pode ter de ir ao caixa eletrônico. O registro perdido ainda é hipótese. As fontes estão na prova:

- **[Onde cada pedido parou?](00-CIAM-001/02-dados-e-desempenho/aprovacoes-sem-retomada.md)** O caminho de cada um, o que conferir com a Engenharia e o que melhorar em Produto.
- `Planejado` **Em que etapa os clientes PJ dizem que pararam?** Relatos públicos, sem nomes, contados no Excel.

*Dois clientes mostram o problema. Falta saber quantos passam por ele.*

<a id="3-indicadores--quantos-pedidos-terminam-com-o-acesso-recuperado-no-prazo"></a>
<a id="3-acompanhar-indicadores-e-desempenho"></a>
<a id="3-acompanhamento-de-indicadores-e-análises-de-desempenho"></a>

### 3. Indicadores · Quantos recuperam o acesso no prazo?

**Um de três, na amostra fictícia.** A empresa aprovou quatro pedidos. Para três deles, os 15 minutos de prazo já acabaram. Só um abriu o relatório a tempo.

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="00-CIAM-001/02-dados-e-desempenho/um-de-tres-celular.png">
    <img src="00-CIAM-001/02-dados-e-desempenho/um-de-tres.png" alt="Um de três pedidos terminou com o relatório aberto no prazo. O primeiro celular mostra o relatório aberto, em 4 minutos. O segundo parou no meio, porque a confirmação falhou. O terceiro está sem registro depois da aprovação. O quarto pedido ainda estava no prazo e, por isso, ficou fora do cálculo.">
  </picture>
</p>

**Contando só aprovações, seriam quatro de quatro, e pareceria que deu tudo certo.** Por isso, aqui o sucesso é o relatório aberto no celular novo. Consultar é o uso mais comum: no celular, 80% das operações de empresas não movimentam dinheiro, segundo a mesma pesquisa da Febraban.

- **[Como medir se o acesso voltou?](00-CIAM-001/02-dados-e-desempenho/README.md)** O cálculo dos quatro pedidos, um por um.
- `Planejado` **Excel · Onde investigar uma mudança na recuperação?** Dois períodos, por tipo de aparelho.
- `Planejado` **SQL · Os mesmos pedidos explicam a taxa nas duas ferramentas?** A lista de pedidos, e não só o total.

*Sabendo onde os pedidos param e quantos são, dá para escolher o que mudar.*

<a id="4-discovery-e-delivery-com-produto-e-tecnologia"></a>
<a id="4-participar-de-discovery-e-delivery-o-que-eu-levaria-ao-time-de-produto-e-tecnologia"></a>

### 4. Decisão · O que mudar primeiro?

**Primeiro, a medição. Depois, uma mudança por vez.** Sem saber se cada pedido fica registrado até o fim, não dá para dizer que a tela melhorou. Mudando uma coisa por vez, dá para saber qual ajudou.

São quatro mudanças, uma para cada dúvida do cliente:

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="00-CIAM-001/01-produto-e-experiencia/duvidas-e-respostas-celular.png">
    <img src="00-CIAM-001/01-produto-e-experiencia/duvidas-e-respostas.png" alt="Cada dúvida do cliente ganha uma resposta na tela. Enviei o pedido. E agora? A tela diz: Aguardando liberação. Um representante da Empresa A precisa liberar seu pedido. É uma proposta. A empresa aprovou. Já acabou? A tela diz: Falta um passo: confirme sua identidade. Agora a próxima ação é sua, neste celular. Está pronta. A confirmação falhou de novo. E agora? A tela diz: Seu pedido está em análise no banco. A resposta sai em até 3 dias úteis. Até lá, não precisa enviar outro pedido. É uma proposta. Não abre. Quem eu procuro? A tela diz: Você não tem acesso a este relatório no momento. Fale com a pessoa responsável pelos acessos da sua empresa. Está pronta.">
  </picture>
</p>

**Duas já funcionam:** [a tela depois da aprovação](00-CIAM-001/01-produto-e-experiencia/prototipo/README.md#aprovado), no protótipo, e [a mensagem de recusa](00-CIAM-001/01-produto-e-experiencia/mensagem-de-recusa.md), no login. **A mais nova é uma proposta:** [a análise no banco](00-CIAM-001/01-produto-e-experiencia/prototipo/README.md#banco), para quem não consegue confirmar a identidade. Nenhuma libera o que a regra bloqueia.

**O que se espera ganhar?** Menos clientes parados e menos contatos na central. No Itaú, o investimento em segurança para empresas [reduziu em 26% os contatos sobre o tema](https://www.mobiletime.com.br/noticias/14/04/2025/itau-controle-app-pj/).

**O que eu levaria ao time:**

- `Planejado` **Discovery · [O que a pessoa faz primeiro, sem ajuda?](00-CIAM-001/01-produto-e-experiencia/teste-com-pessoas.md)** O teste das telas com quem nunca as viu.
- **Delivery · [O que precisa funcionar para a mudança ir ao ar?](00-CIAM-001/01-produto-e-experiencia/hipotese-e-reteste.md)** Os critérios de aceite e como saber se a mudança ajudou.
- `Planejado` **Apresentação · [Qual mudança eu recomendaria primeiro à liderança?](00-CIAM-001/03-comunicacao-executiva/README.md)** Três slides no PowerPoint.

*Falta uma garantia: melhorar a tela sem abrir a porta para quem não deveria entrar.*

<a id="engenharia-ciam"></a>
<a id="login-de-clientes-com-keycloak-e-autorização-no-flask"></a>
<a id="engenharia-de-identidade--como-o-acesso-é-decidido"></a>
<a id="engenharia-iamciam"></a>
<a id="como-a-engenharia-iamciam-testa-as-regras-da-jornada"></a>
<a id="as-regras-de-iamciam-que-sustentam-a-jornada"></a>

## As regras de IAM/CIAM por trás da tela

**A tela orienta, mas quem protege é o servidor.** Antes de abrir o relatório, ele faz três perguntas. Um “não” já mantém o relatório fechado.

<a id="autenticação--quem-está-entrando"></a>
<a id="autorização-e-gestão-de-dispositivos--o-que-a-pessoa-pode-ler-e-em-qual-celular"></a>
<a id="autenticacao"></a>
<a id="keycloak"></a>
<a id="autorizacao-e-dispositivos"></a>

1. **Autenticação · [Quem está entrando?](00-CIAM-001/04-engenharia-iam-ciam/arquitetura-oidc.md)** · [7 testes no navegador](00-CIAM-001/04-engenharia-iam-ciam/login-keycloak/README.md)<br>O Keycloak confirma quem é a pessoa, com OpenID Connect (OIDC) e PKCE.
2. **Autorização · [Ela pode ler os dados dessa empresa?](00-CIAM-001/04-engenharia-iam-ciam/autorizacao-por-empresa.md)** · 4 testes<br>Só enquanto tiver vínculo com ela, mesmo com a conta aberta.
3. **Gestão de dispositivos · [Este celular está autorizado?](00-CIAM-001/04-engenharia-iam-ciam/troca-de-aparelho.md)** · 1 teste<br>O novo abre o relatório, e o antigo não abre mais.

**Outras duas regras cuidam do pedido:**

- **[Quem pode aprovar?](00-CIAM-001/04-engenharia-iam-ciam/alcada-na-confirmacao.md)** · 4 testes<br>Quem ainda tem esse poder na hora de confirmar.
- **[Quando o pedido termina?](00-CIAM-001/04-engenharia-iam-ciam/recuperacao-e-uso-unico.md)** · 3 testes<br>Quando o relatório abre. Depois, ele não vale de novo.

**O código e as provas:**

- **[O que o servidor confere antes de abrir o relatório?](00-CIAM-001/04-engenharia-iam-ciam/regra-de-leitura.md)** A regra em Python e Flask, linha por linha, e o que ela lembra de RBAC e ABAC.
- **[As regras respondem como previsto?](00-CIAM-001/04-engenharia-iam-ciam/testes-de-acesso/README.md)** Sim, nos 12 testes, com sessões e celulares simulados.
- **[Onde procurar quando o acesso é recusado?](00-CIAM-001/04-engenharia-iam-ciam/README.md)** Do que o cliente conta ao motivo no registro.
- **[Qual regra e qual teste protegem cada tela?](00-CIAM-001/README.md)** As três coisas lado a lado.

[![Matriz CIAM-001 · 12 cenários](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/actions/workflows/matriz-ciam-001.yml/badge.svg?branch=main)](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/actions/workflows/matriz-ciam-001.yml) [![Protótipo CIAM-001 · 30 percursos](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/actions/workflows/prototipo-ciam-001.yml/badge.svg?branch=main)](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/actions/workflows/prototipo-ciam-001.yml)

*O GitHub Actions repete os 12 a cada push e os 30 quando o protótipo muda.*

**Até onde vai a prova?** O protótipo e o servidor foram testados separadamente, e um não comprova o outro. A recuperação inteira, de ponta a ponta, continua em aberto.

## Também neste portfólio

<a id="iam-corporativo"></a>
<a id="apêndice--iam-corporativo"></a>
<a id="do-provisionamento-à-autorização"></a>
<a id="iam-corporativo--quem-consegue-entrar-o-que-pode-fazer-e-até-quando"></a>
<a id="investigacoes-iam"></a>
<a id="investigações-iam"></a>
<a id="investigações-de-acesso"></a>
<a id="governança-de-acessos"></a>
<a id="governança-e-automação"></a>
<a id="entra-flask"></a>
<a id="autenticação-com-microsoft-entra-id-e-autorização-no-flask"></a>
<a id="autenticação-corporativa-e-autorização"></a>
<a id="ciclo-de-vida"></a>
<a id="ciclo-de-vida-da-identidade"></a>
<a id="ciclo-de-vida-da-identidade-jml"></a>
<a id="lifecyclejml--joiner--mover--leaver"></a>
<a id="identidade-hibrida"></a>
<a id="identidade-híbrida"></a>
<a id="identidade-híbrida-e-aplicações"></a>
<a id="aplicações-identidade-híbrida-e-governança"></a>
<a id="fila-de-tickets"></a>
<a id="índice-e-escopo"></a>
<a id="automação-e-evidências"></a>

<details>
<summary><b>IAM corporativo</b> · Quem consegue entrar, o que pode fazer e até quando?</summary>

<br>

Em um laboratório separado, com **Active Directory e Microsoft Entra ID**, acompanho contas de funcionários.

- **[Por que Felipe não conseguia entrar, se a senha estava certa?](iam-corporativo/evidencias/sanitizadas/IAM-006/README.md)** Porque ela estava expirada (`50055`). Dois logs, unidos pelo `Request ID`, mostraram onde o login parava.
- **[Tirar o grupo corta a leitura com a conexão aberta?](iam-corporativo/evidencias/sanitizadas/IAM-009/README.md)** Não, só depois de reconectar. [No CIAM-001 é diferente](iam-corporativo/investigacao-iam.md#retirada): o servidor confere o vínculo a cada leitura.
- **[Quem ainda precisa de cada permissão?](iam-corporativo/evidencias/sanitizadas/IAM-010/README.md)** De 15 permissões revisadas, 12 ficaram e 3 saíram, com a retirada confirmada.

**Também testei:** [MFA cadastrado e usado](iam-corporativo/evidencias/sanitizadas/IAM-007/README.md) · [permissão depois do login pelo Entra ID](iam-corporativo/autenticacao-e-autorizacao/README.md)<br>**Ciclo de vida da conta (JML):** [admissão](iam-corporativo/evidencias/sanitizadas/IAM-011/README.md) · [mudança de área](iam-corporativo/evidencias/sanitizadas/IAM-002/README.md) · [desligamento](iam-corporativo/evidencias/sanitizadas/IAM-003/README.md)

**Para ir mais fundo:** [os outros casos, os tickets e os scripts](iam-corporativo/README.md) · [datas e ambientes](CHANGELOG.md)

</details>

<a id="uso-de-ia-generativa"></a>
<a id="como-uso-ia-generativa"></a>

<details>
<summary><b>Como uso IA generativa</b> · Para estudar, programar e revisar, conferindo cada sugestão</summary>

<br>

- **Eu** escolhi o caso, executei o laboratório e o login pelo Keycloak e decido o que entra no portfólio.
- **A IA** implementou o protótipo, as propostas de tela e os percursos de navegação. Também desenhou as imagens, levou os testes para o GitHub Actions e ajudou a escrever e revisar a documentação.

**[A sugestão da IA descreve o que o botão faz?](00-CIAM-001/01-produto-e-experiencia/avaliacao-da-ia.md)** Comparei o que o texto promete com o que o toque faz. A decisão depende do teste com pessoas.

</details>

<a id="entregas-pendentes-do-ciam-001"></a>
<a id="o-que-as-próximas-entregas-vão-esclarecer"></a>
<a id="depois-deste-caso"></a>

**Depois deste caso:** `Planejado` repetir a comparação dos dois períodos em Python e proteger uma API com token de acesso.

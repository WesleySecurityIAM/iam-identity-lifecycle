# Wesley de Sousa Lima · Produtos Digitais e IAM/CIAM

Tenho interesse em **Produtos Digitais com foco em identidade e acesso (IAM/CIAM)**. A **autenticação** confirma quem é a pessoa. A **autorização** decide o que ela pode fazer, em nome de qual empresa e em quais condições. É o tema que mais quero aprofundar.

**Experiência:** 1 ano e 10 meses de estágio na IBM, em desenvolvimento mainframe, com COBOL, SQL, Db2 e métodos ágeis.<br>**Certificação:** AWS Cloud Practitioner · **Contato:** [LinkedIn](https://www.linkedin.com/in/wesley-de-sousa-lima-895a59270)

**Prefere começar pela técnica?** Vá para [As regras de IAM/CIAM que sustentam a jornada](#engenharia-ciam).

<a id="ciam-001--recuperação-de-acesso-pj"></a>
<a id="recuperacao-pj"></a>
<a id="ciam-001--recuperação-de-acesso-pj-após-troca-de-aparelho"></a>

## CIAM-001 · Um celular novo e um relatório que não abre

> “Troquei de celular. A empresa já aprovou meu pedido. Por que ainda não consigo abrir o relatório?”

**Porque aprovado não é recuperado.** Um representante da empresa aprova o pedido, mas o operador, que é quem usa a conta, ainda precisa confirmar a identidade. O acesso só volta quando o relatório abre no celular novo.

**Objetivo:** devolver o acesso ao cliente PJ que troca de celular, sem enfraquecer a segurança. Descubro onde ele trava, meço quantos recuperam o acesso no prazo e escolho o que mudar.

**Proposta:** a tela passa a dizer quem precisa agir e o que falta. As regras de acesso continuam as mesmas.

<p>
  <a href="https://wesleysecurityiam.github.io/iam-identity-lifecycle/">
  <picture>
    <source media="(max-width: 600px)" srcset="00-CIAM-001/onde-o-acesso-para-celular.png">
    <img src="00-CIAM-001/onde-o-acesso-para.png" alt="Por que um cliente PJ continua sem acesso, mesmo com o pedido aprovado? O caminho tem quatro etapas: pedido no celular novo, aprovação pela empresa, verificação de identidade e acesso de volta. A dúvida está nas duas últimas: onde ele parou?">
  </picture>
  </a>
</p>

*As pessoas, as empresas e os dados são fictícios. `Planejado` marca o que ainda não entreguei.*

<a id="produto-e-indicadores"></a>
<a id="1-evoluir-a-jornada-digital-no-celular"></a>
<a id="1-evolução-de-produtos-e-jornadas-digitais"></a>

### 1. Produto · A pessoa sabe o que fazer em cada etapa?

**Só se a tela disser de quem é a vez.** Enquanto a empresa decide, o operador só consulta o pedido. Depois da aprovação, a vez volta para ele. Se isso não estiver claro, ele pode insistir sem precisar ou parar achando que já acabou.

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="00-CIAM-001/01-produto-e-experiencia/prototipo/depois-da-aprovacao-celular.png">
    <img src="00-CIAM-001/01-produto-e-experiencia/prototipo/depois-da-aprovacao.png" width="760" alt="O que a tela diz depois que a empresa aprova. Um, falta confirmar a identidade: a tela diz Falta um passo: confirme sua identidade, e o relatório continua bloqueado. Dois, a verificação falhou: a tela diz Verificação sem sucesso, e o relatório continua bloqueado. Três, o relatório abriu: a tela diz Acesso recuperado.">
  </picture>
</p>

*Só a última tela mostra sucesso.*

**[Abrir o protótipo no navegador](https://wesleysecurityiam.github.io/iam-identity-lifecycle/)**, sem instalar nada.

- **[Quem age em cada etapa da recuperação?](00-CIAM-001/01-produto-e-experiencia/README.md)** O mapa da jornada, do celular ao computador do representante.
- **[O que a tela diz em cada momento da recuperação?](00-CIAM-001/01-produto-e-experiencia/prototipo/README.md)** O motivo de cada texto e os 30 percursos automatizados.

<a id="2-investigar-problemas-e-oportunidades"></a>
<a id="2-investigações-de-problemas-e-oportunidades-identificadas-pelos-clientes"></a>

### 2. Investigação · Em que etapa o pedido parou?

**De quatro pedidos, um parou na verificação, e outro não tem registro depois da aprovação.** Para o cliente, os dois são iguais: “aprovado e sem acesso”. Saber onde cada um parou evita mudar a tela quando falta um registro, ou pedir outro login quando falta permissão.

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="00-CIAM-001/02-dados-e-desempenho/onde-cada-pedido-parou-celular.svg">
    <img src="00-CIAM-001/02-dados-e-desempenho/onde-cada-pedido-parou.svg" alt="Quatro pedidos fictícios, todos aprovados pela empresa, com prazo de 15 minutos. Três já tinham o prazo encerrado, e só um deles registrou o acesso de volta. REC-A parou na verificação, que falhou aos 4 minutos. REC-B teve o acesso de volta aos 4 minutos. REC-C não tem registro depois da aprovação, e não dá para saber se a pessoa parou ou se faltou um registro. REC-D ainda estava no prazo, com 8 minutos restantes.">
  </picture>
</p>

**Eu começaria pelo pedido sem registro, o REC-C.** Se o relatório abriu e o registro se perdeu, o erro está na medição, e não na tela.

- **[Até onde chegou cada pedido aprovado?](00-CIAM-001/02-dados-e-desempenho/aprovacoes-sem-retomada.md)** Os quatro pedidos, evento por evento.
- **[O que conferir com a Engenharia em cada caso?](00-CIAM-001/README.md#onde-o-pedido-parou)** E o que Produto pode melhorar na tela.
- `Planejado` **[Em que etapa os clientes PJ dizem que pararam?](00-CIAM-001/02-dados-e-desempenho/README.md#relatos)** Relatos públicos, sem nomes, contados no Excel.

<a id="3-acompanhar-indicadores-e-desempenho"></a>
<a id="3-acompanhamento-de-indicadores-e-análises-de-desempenho"></a>

### 3. Indicadores · Quantos pedidos terminam com o acesso recuperado no prazo?

**Um de três, na amostra fictícia.** A empresa aprovou quatro pedidos. Três completaram o prazo de 15 minutos, e só um registrou o relatório aberto no celular novo. O quarto ainda estava no prazo. [Veja a conta](00-CIAM-001/02-dados-e-desempenho/aprovacoes-sem-retomada.md#calculo).

**Contar aprovações não mostraria isso.** Por isso, defini duas taxas. A de **recuperação** mostra em quantos pedidos o relatório abriu no prazo. A de **login**, ainda sem dados, mostra quantos logins foram concluídos.

- **[Como medir se o acesso voltou?](00-CIAM-001/02-dados-e-desempenho/README.md)** O que conta como sucesso em cada taxa.
- `Planejado` **Excel · [Onde investigar uma mudança na recuperação?](00-CIAM-001/02-dados-e-desempenho/README.md#excel)** Dois períodos, por tipo de aparelho.
- `Planejado` **SQL · [Os mesmos pedidos explicam a taxa nas duas ferramentas?](00-CIAM-001/02-dados-e-desempenho/README.md#sql)** A lista de pedidos, e não só o total.

<a id="4-discovery-e-delivery-com-produto-e-tecnologia"></a>
<a id="4-participar-de-discovery-e-delivery-o-que-eu-levaria-ao-time-de-produto-e-tecnologia"></a>

### 4. Decisão · O que mudar primeiro?

**Primeiro, eu conferiria se cada pedido fica registrado até o fim. Depois, testaria uma mudança por vez, para saber qual ajudou.** Nos primeiros 30 dias com dados reais, eu também ouviria o suporte. O registro mostra onde o cliente parou, mas não o que ele entendeu.

São três mudanças, uma para cada dúvida do cliente:

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="00-CIAM-001/01-produto-e-experiencia/tres-momentos-celular.svg">
    <img src="00-CIAM-001/01-produto-e-experiencia/tres-momentos.svg" alt="Três momentos do pedido, com a tela de antes e a de depois. Primeiro, esperando a empresa: antes, Pedido em análise, com o botão Continuar recuperação. Na proposta, Aguardando liberação, com o botão Consultar andamento. A tela diz quem aprova e onde. Segundo, depois da aprovação: antes, Pedido aprovado, com o símbolo de sucesso. Agora, Falta um passo: confirme sua identidade. A tela diz que a próxima ação é do operador. Terceiro, quando a leitura é recusada: antes, só Leitura negada. Agora, Você não tem acesso a este relatório no momento. A tela diz quem procurar e qual referência informar.">
  </picture>
</p>

**Duas já estão prontas:** [a tela depois da aprovação](00-CIAM-001/01-produto-e-experiencia/prototipo/README.md#aprovado), no protótipo, e [a mensagem de recusa](00-CIAM-001/04-engenharia-iam-ciam/login-keycloak/README.md#primeira-melhoria-a-tela-diz-o-próximo-passo), no login do laboratório. A da espera ainda é [uma proposta](00-CIAM-001/01-produto-e-experiencia/prototipo/README.md#espera), sugerida pela IA. Nenhuma libera o que a regra bloqueia, e falta testar as três com pessoas.

O caso é individual. Ao time, eu levaria:

- `Planejado` **Discovery · [O que a pessoa faz primeiro, sem ajuda?](00-CIAM-001/01-produto-e-experiencia/prototipo/README.md#teste)** Teste das duas versões com pessoas.
- **Delivery · [O que precisa funcionar para a mudança ir ao ar?](00-CIAM-001/01-produto-e-experiencia/hipotese-e-reteste.md)** História de usuário com critérios de aceite.
- **Resultado · [Como saber se a mudança ajudou?](00-CIAM-001/README.md#acompanhar-melhoria)** A pessoa entendeu, o acesso voltou no prazo e nenhuma regra regrediu.
- `Planejado` **Apresentação · [Qual mudança eu recomendaria primeiro à liderança?](00-CIAM-001/03-comunicacao-executiva/README.md)** Três slides no PowerPoint.

<a id="engenharia-ciam"></a>
<a id="login-de-clientes-com-keycloak-e-autorização-no-flask"></a>
<a id="engenharia-de-identidade--como-o-acesso-é-decidido"></a>
<a id="engenharia-iamciam"></a>
<a id="como-a-engenharia-iamciam-testa-as-regras-da-jornada"></a>

## As regras de IAM/CIAM que sustentam a jornada

**A tela orienta, mas quem protege é o servidor.** Um operador trocou de celular, e o relatório só pode abrir para a pessoa certa, da empresa certa e no celular certo. Uma [regra em Python e Flask](00-CIAM-001/04-engenharia-iam-ciam/testes-de-acesso/primeiro_teste.py#L25-L47) confere isso em três partes, a cada leitura. Basta um “não” para o relatório continuar fechado. Abaixo, cada parte está junto da pergunta que responde, com a explicação à direita de cada linha.

<a id="autenticacao"></a>
<a id="keycloak"></a>

### Autenticação · Quem está entrando?

**O Keycloak confirma quem é o operador, e isso ainda não libera o relatório.** Depois do login, o servidor guarda essa identidade em uma sessão. A regra começa por ela e recusa quem não entrou:

```python
# Propósito: conferir se a pessoa entrou na conta (parte 1 de 3).

operador = session.get("operador_id")                   # Pega, na sessão, quem entrou.
if operador is None:                                    # Ninguém entrou?
    return Response("Entre para consultar.",            # Pede para entrar e para aqui.
                    status=401, mimetype="text/plain")  # 401: ainda não sei quem é.
```

- **[O que o login pelo Keycloak já comprovou no navegador?](00-CIAM-001/04-engenharia-iam-ciam/login-keycloak/README.md)** Sete testes, da senha errada ao acesso que volta.
- **[Quem confirma a identidade e quem decide a leitura?](00-CIAM-001/04-engenharia-iam-ciam/arquitetura-oidc.md)** O login com OpenID Connect (OIDC) e PKCE, em diagramas.

<a id="autorizacao-e-dispositivos"></a>

### Autorização e gestão de dispositivos · O que a pessoa pode ler, e em qual celular?

**Só os dados da empresa dela, e só no celular autorizado.** Essa permissão pode ser retirada com a conta ainda aberta. Por isso, o servidor confere de novo a cada leitura.

**[A pessoa ainda pode ler os dados dessa empresa?](00-CIAM-001/04-engenharia-iam-ciam/autorizacao-por-empresa.md)** Só enquanto tiver vínculo com ela. A empresa vem do próprio relatório, e não do que o celular informa. Assim, trocar o número do relatório não abre os dados de outra empresa.

```python
# Propósito: conferir se a empresa do relatório é a dela (parte 2 de 3).

relatorio = RELATORIOS.get(relatorio_id)                # Procura o relatório no cadastro.
vinculo_ativo = VINCULOS.get(                           # Procura o vínculo do operador
    (operador, relatorio["empresa"]),                   # com a empresa do relatório.
    False)                                              # Se não achar, a resposta é não.
if operador not in LEITORES or not vinculo_ativo:       # Sem permissão ou sem vínculo?
    return Response("Leitura negada.",                  # Recusa e para aqui.
                    status=403, mimetype="text/plain")  # 403: sei quem é, mas não pode ler.
```

**[Qual celular pode abrir o relatório?](00-CIAM-001/04-engenharia-iam-ciam/troca-de-aparelho.md)** O autorizado naquele momento. Depois da troca, o novo lê, e o antigo recebe `403`, mesmo com a conta ainda aberta.

```python
# Propósito: conferir se o celular está autorizado (parte 3 de 3).

chave_aparelho = (operador, relatorio["empresa"],       # Junta o operador, a empresa
                  session.get("aparelho_id"))           # e o celular em uso.
if APARELHOS.get(chave_aparelho) != "autorizado":       # Este celular não está autorizado?
    return Response("Leitura negada.",                  # Recusa, mesmo com a conta aberta.
                    status=403, mimetype="text/plain")  # 403: a conta vale, o celular não.

return Response(relatorio["conteudo"],                  # Passou em tudo: o relatório abre.
                mimetype="text/plain")                  # Vai como texto simples.
```

**O que não está no cadastro também é recusado.** A permissão de leitura lembra o RBAC, em que o papel decide. O vínculo e o celular lembram o ABAC, em que os atributos decidem. Este é o código dos 12 testes, com sessões simuladas, e o do [login pelo Keycloak](00-CIAM-001/04-engenharia-iam-ciam/login-keycloak/README.md#onde-o-acesso-é-decidido) segue a mesma ordem.

<details>
<summary>Ver a regra inteira, como está no arquivo</summary>

Ela decide se o relatório abre para este operador, desta empresa e neste celular. Além das três partes, responde `404` quando o relatório não existe e anota o motivo de cada decisão em `g.motivo`, só no servidor.

```python
@app.get("/relatorios/<relatorio_id>")
def ler_relatorio(relatorio_id):
    operador = session.get("operador_id")
    if operador is None:
        return Response("Entre para consultar.", status=401, mimetype="text/plain")

    relatorio = RELATORIOS.get(relatorio_id)
    if relatorio is None:
        return Response("Relatorio nao encontrado.", status=404, mimetype="text/plain")

    vinculo_ativo = VINCULOS.get((operador, relatorio["empresa"]), False)
    if operador not in LEITORES or not vinculo_ativo:
        # Motivo interno da requisição, nunca incluído na resposta ao operador.
        g.motivo = "sem_permissao" if operador not in LEITORES else "vinculo_ausente_ou_inativo"
        return Response("Leitura negada.", status=403, mimetype="text/plain")

    chave_aparelho = (operador, relatorio["empresa"], session.get("aparelho_id"))
    if APARELHOS.get(chave_aparelho) != "autorizado":
        g.motivo = "aparelho_sem_autorizacao"
        return Response("Leitura negada.", status=403, mimetype="text/plain")

    g.motivo = "leitura_permitida"
    return Response(relatorio["conteudo"], mimetype="text/plain")
```

</details>

**E antes e depois da leitura?** Outras duas regras protegem o pedido:

| Pergunta da jornada | O que o servidor decide |
|---|---|
| **[Quem pode aprovar o pedido?](00-CIAM-001/04-engenharia-iam-ciam/alcada-na-confirmacao.md)** | Quem ainda tem alçada na hora de confirmar, e não só ao abrir. Sem ela, `403`, e o pedido continua pendente. |
| **[Quando o pedido pode ser encerrado?](00-CIAM-001/04-engenharia-iam-ciam/recuperacao-e-uso-unico.md)** | Quando o relatório abre no celular novo. Depois, usar o mesmo pedido retorna `409`. |

- **[As regras respondem como previsto em cada caso?](00-CIAM-001/04-engenharia-iam-ciam/testes-de-acesso/README.md)** Sim, nos 12 cenários, com sessões e celulares simulados.
- **[Onde procurar quando o acesso é recusado?](00-CIAM-001/04-engenharia-iam-ciam/README.md)** Do relato do cliente ao motivo registrado no servidor.
- **[Qual regra e qual teste protegem cada tela?](00-CIAM-001/README.md#evoluir-a-jornada--de-quem-é-a-vez-em-cada-momento)** O caso completo liga os três, etapa por etapa.

[![Matriz CIAM-001 · 12 cenários](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/actions/workflows/matriz-ciam-001.yml/badge.svg?branch=main)](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/actions/workflows/matriz-ciam-001.yml) [![Protótipo CIAM-001 · 30 percursos](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/actions/workflows/prototipo-ciam-001.yml/badge.svg?branch=main)](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/actions/workflows/prototipo-ciam-001.yml)

*O GitHub Actions repete os 12 a cada push e os 30 quando o protótipo muda.*

**Até onde vai a prova?** O protótipo e o servidor foram testados separadamente, e um não comprova o outro. A recuperação inteira, de ponta a ponta, continua em aberto.

<a id="iam-corporativo"></a>
<a id="apêndice--iam-corporativo"></a>
<a id="do-provisionamento-à-autorização"></a>

## IAM corporativo · Quem consegue entrar, o que pode fazer e até quando?

Em um laboratório separado, com **Active Directory e Microsoft Entra ID**, acompanho contas de funcionários.

<a id="investigacoes-iam"></a>
<a id="investigações-iam"></a>
<a id="investigações-de-acesso"></a>
<a id="governança-de-acessos"></a>
<a id="governança-e-automação"></a>
<a id="entra-flask"></a>
<a id="autenticação-com-microsoft-entra-id-e-autorização-no-flask"></a>
<a id="autenticação-corporativa-e-autorização"></a>

- **[Por que Felipe não conseguia entrar, se a senha estava certa?](iam-corporativo/evidencias/sanitizadas/IAM-006/README.md)** Porque ela estava expirada (`50055`). Dois logs, unidos pelo `Request ID`, mostraram onde o login parava.
- **[Tirar o grupo corta a leitura com a conexão aberta?](iam-corporativo/evidencias/sanitizadas/IAM-009/README.md)** Não, só depois de reconectar. [No CIAM-001 é diferente](iam-corporativo/investigacao-iam.md#retirada): o servidor confere o vínculo a cada leitura.
- **[Quem ainda precisa de cada permissão?](iam-corporativo/evidencias/sanitizadas/IAM-010/README.md)** De 15 permissões revisadas, 12 ficaram e 3 saíram, com a retirada confirmada.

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

**Também testei:** [MFA cadastrado e usado](iam-corporativo/evidencias/sanitizadas/IAM-007/README.md) · [permissão depois do login pelo Entra ID](iam-corporativo/autenticacao-e-autorizacao/README.md)<br>**Ciclo de vida da conta (JML):** [admissão](iam-corporativo/evidencias/sanitizadas/IAM-011/README.md) · [mudança de área](iam-corporativo/evidencias/sanitizadas/IAM-002/README.md) · [desligamento](iam-corporativo/evidencias/sanitizadas/IAM-003/README.md)

**Para ir mais fundo:** [os outros casos, os tickets e os scripts](iam-corporativo/README.md) · [datas e ambientes](CHANGELOG.md)

<a id="uso-de-ia-generativa"></a>

## Como uso IA generativa

Uso IA generativa para estudar, programar e revisar. Confiro cada sugestão antes de aceitar.

- **Eu** escolhi o caso, executei o laboratório e o login pelo Keycloak e decido o que entra no portfólio.
- **A IA** implementou o protótipo, as duas versões da tela de espera e os percursos de navegação. Também desenhou as imagens, levou os testes para o GitHub Actions e ajudou a escrever e revisar a documentação.

**[A sugestão da IA descreve o que o botão faz?](00-CIAM-001/01-produto-e-experiencia/avaliacao-da-ia.md)** Comparei o que o texto promete com o que o toque faz. A decisão depende do teste com pessoas.

<a id="entregas-pendentes-do-ciam-001"></a>
<a id="o-que-as-próximas-entregas-vão-esclarecer"></a>

## Depois deste caso

`Planejado` Repetir a comparação dos dois períodos em Python e proteger uma API com token de acesso.

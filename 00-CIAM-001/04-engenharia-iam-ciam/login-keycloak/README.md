# O que o login pelo Keycloak já comprovou no navegador?

[Base técnica](../../../README.md#autenticacao) · **Autenticação e autorização**

> “Entrei na minha conta. Por que o relatório não abre?”

**Porque entrar na conta ainda não libera o relatório.** O Keycloak, programa que cuida do login, confirma quem é a pessoa. Depois, o servidor, feito em Python e Flask, confere se ela pode ver os dados daquela empresa. Nos testes, o operador A e o operador B abriram o relatório da própria empresa. Quando o relatório foi recusado, a tela disse qual é o próximo passo.

**Prefere começar pela técnica?** Cada linha do código está explicada em [Onde o acesso é decidido?](#onde-o-acesso-é-decidido)

<a id="duas-melhorias"></a>

## O que os primeiros testes mostraram

**Nos testes locais e nas primeiras entregas, a regra acertava, mas o cliente ficava sem saída.** A tela dizia só `Leitura negada.`, qualquer que fosse o motivo. Esse texto não conta se é para trocar a senha, esperar ou procurar alguém. E o registro, onde o servidor anota cada pedido, guardava o motivo, mas não dizia quem tinha sido recusado.

Daí vieram duas melhorias, pensadas primeiro para o cliente. As regras de acesso continuam as mesmas.

### Primeira melhoria: a tela diz o próximo passo

Cada motivo ganhou uma mensagem própria. Ela conta o que aconteceu, quem procurar e o que informar, sem dizer de qual empresa é o relatório.

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="imagens/mensagem-antes-e-agora-celular.svg">
    <img src="imagens/mensagem-antes-e-agora.svg" alt="Duas telas para a mesma recusa. Antes, o texto era só: Leitura negada. Não dizia o que fazer. Agora, a tela diz: Você não tem acesso a este relatório no momento. Fale com a pessoa responsável pelos acessos da sua empresa. Se ela não conseguir resolver, procure o atendimento e informe a referência 7f17ebaa. Nunca envie sua senha. Ela diz quem procurar e o que informar.">
  </picture>
</p>

**Para Produto.** A pessoa continua sem ler, porque a regra está certa. O que muda é que a tela diz a quem pedir ajuda, para ela não ficar tentando de novo sem resultado.

**Para a equipe técnica.** O servidor escolhe o texto pelo motivo da recusa. A resposta continua sendo `403`: ele sabe quem pediu, mas não autorizou a leitura.

### Segunda melhoria: cada recusa pode ser encontrada

Com muitos clientes, várias recusas podem ter o mesmo motivo no mesmo minuto. Por isso, cada pedido recebe uma **referência**, uma sequência curta de letras e números. Quando ele é recusado, ela aparece na tela, e a equipe acha a mesma referência no registro.

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="imagens/referencia-na-tela-e-no-registro-celular.svg">
    <img src="imagens/referencia-na-tela-e-no-registro.svg" alt="O operador A pede ajuda e diz: O relatório não abre. A referência é 7f17ebaa. A equipe procura essa referência no registro do servidor e acha o pedido: quem pediu foi o operador-a, o que pediu foi o relatorio-a, em 30/12, às 21:22:50, a resposta foi 403, recusado, e o motivo foi sem vínculo ativo com a empresa.">
  </picture>
</p>

**Para Produto.** O cliente informa a referência, e nunca a senha. O atendimento já parte do pedido certo, com quem pediu, quando e por quê.

**Para a equipe técnica.** A referência é nova a cada pedido e não libera nada. Ela só serve para achar a linha. Senha, token e cookie não entram no registro.

<a id="resultados-no-navegador"></a>
<a id="próxima-verificação"></a>
<a id="reteste-local"></a>

## A história em sete testes

**Nos testes, “o relatório não abre” teve três causas, e cada uma se resolve de um jeito.** A senha estava errada, a pessoa ainda não estava no cadastro ou faltava o vínculo com a empresa. **Cadastro** é a lista do servidor que diz a qual operador cada conta pertence. **Vínculo** é a ligação desse operador com uma empresa.

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="imagens/quem-e-quem-celular.svg">
    <img src="imagens/quem-e-quem.svg" alt="Três operadores. O operador A, da Empresa A, tem login, está no cadastro e tem vínculo com a Empresa A. O operador B, da Empresa B, tem login, está no cadastro e tem vínculo com a Empresa B. O operador C, ainda não liberado, tem login, mas está fora do cadastro e sem vínculo.">
  </picture>
</p>

*Testes de 30/12/2026, com Keycloak 26.8.4 e Flask no meu computador. As telas das imagens são desenhos, com a mensagem que apareceu no navegador. A ordem é a da história, e não a do relógio.*

<a id="senha-errada"></a>

### 1. Quem erra a senha consegue entrar?

**Não. A pessoa fica na tela de login e nem chega ao relatório.** O operador C tentou entrar com a senha errada, e o Keycloak avisou que o usuário ou a senha eram inválidos.

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="imagens/1-senha-errada-celular.svg">
    <img src="imagens/1-senha-errada.svg" alt="O operador C tenta entrar com a senha errada. A conferência para na primeira pergunta, entrou na conta, com a resposta não. Ele nem chega ao cadastro nem ao vínculo com a empresa. A tela de login do Keycloak mostra o texto Invalid username or password, que quer dizer usuário ou senha inválidos.">
  </picture>
</p>

```md
# 22:22:06  Flask     Início de login OIDC no realm ciam-lab.

# 22:22:27  Keycloak  LOGIN_ERROR
#                     error=invalid_user_credentials  username=operador-c
```

**Para Produto.** Dos sete testes, este é o único em que a própria pessoa resolve o problema. Por isso, eu conferiria se a tela oferece um caminho para recuperar a senha. Nesta tela do laboratório, ele não aparece.

**Para a equipe técnica.** A senha é digitada no Keycloak e não passa pelo Flask. O Flask só registra que um login começou, e o erro fica nos eventos do Keycloak. Se o cliente diz “não consigo entrar”, é lá que eu procuraria primeiro.

<a id="propria-empresa"></a>
<a id="extrato-sanitizado-do-login-e-de-l01"></a>

### 2. Quem acerta a senha abre o relatório da própria empresa?

**Sim. O operador A entrou e abriu o relatório da Empresa A.** Foram três conferências, e as três deram certo: ele entrou na conta, está no cadastro e tem vínculo com a empresa.

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="imagens/2-operador-a-abre-celular.svg">
    <img src="imagens/2-operador-a-abre.svg" alt="O operador A, da Empresa A, pede o relatório da Empresa A. As três conferências dão certo: ele entrou na conta, está no cadastro e tem vínculo com a Empresa A. A tela mostra o relatório da Empresa A.">
  </picture>
</p>

```md
# 22:21:06  referencia=20f27351  conta=operador-a  etapa=login
#           resultado=ID token validado e sessão criada

  22:21:07  referencia=2f50a236  conta=operador-a  operador=operador-a
            relatorio=relatorio-a  resultado=200  motivo=leitura permitida
```

**Para Produto.** Este é o caminho que não pode quebrar. Eu repetiria este teste antes de colocar no ar qualquer mudança na tela ou na regra.

**Para a equipe técnica.** São duas decisões, em lugares diferentes. O Keycloak confirma quem é a pessoa, que é a **autenticação**. O Flask decide se ela pode ler, que é a **autorização**. No registro, `conta` é quem entrou, e `operador` é quem o cadastro diz que ela é.

<a id="empresa-b"></a>

### 3. Na outra empresa funciona do mesmo jeito?

**Sim. O operador B entrou e abriu o relatório da Empresa B.** O caminho é igual ao do operador A, com outra conta e outra empresa.

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="imagens/3-operador-b-abre-celular.svg">
    <img src="imagens/3-operador-b-abre.svg" alt="O operador B, da Empresa B, pede o relatório da Empresa B. As três conferências dão certo: ele entrou na conta, está no cadastro e tem vínculo com a Empresa B. A tela mostra o relatório da Empresa B.">
  </picture>
</p>

```md
# 22:21:49  referencia=35274306  conta=operador-b  etapa=login
#           resultado=ID token validado e sessão criada

  22:21:51  referencia=73da74ba  conta=operador-b  operador=operador-b
            relatorio=relatorio-b  resultado=200  motivo=leitura permitida
```

**Para Produto.** Testar uma empresa só não mostra se a regra vale para as outras. Com duas, já dá para comparar.

**Para a equipe técnica.** Este teste também prepara o próximo. Ele mostra que o relatório da Empresa B existe e abre. Assim, quando o operador A for recusado nesse mesmo relatório, já sei que o relatório funciona.

<a id="outra-empresa"></a>

### 4. Um operador consegue ver o relatório de outra empresa?

**Não. O operador A pediu o relatório da Empresa B, e nenhum dado apareceu.** O login dele está certo, mas ele não tem vínculo com a Empresa B.

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="imagens/4-outra-empresa-celular.svg">
    <img src="imagens/4-outra-empresa.svg" alt="O operador A, da Empresa A, pede o relatório da Empresa B. Ele entrou na conta e está no cadastro, mas não tem vínculo com a Empresa B, e o pedido para ali. A tela diz: Você não tem acesso a este relatório no momento. Fale com a pessoa responsável pelos acessos da sua empresa. Se ela não conseguir resolver, procure o atendimento e informe a referência 9c375d08. Nunca envie sua senha.">
  </picture>
</p>

```md
# 22:21:06  referencia=20f27351  conta=operador-a  etapa=login
#           resultado=ID token validado e sessão criada

  22:21:08  referencia=9c375d08  conta=operador-a  operador=operador-a
            relatorio=relatorio-b  resultado=403  motivo=sem vínculo ativo com a empresa
```

**Para Produto.** Entrar de novo não resolveria. Por isso, a tela não pede outro login e aponta para a pessoa que cuida dos acessos na empresa.

**Para a equipe técnica.** O pedido foi feito direto pelo endereço, sem passar por botão. Esconder o botão na tela não protegeria o relatório. Quem protege é o servidor, que descobre a empresa pelo próprio relatório, e não pelo que o navegador informa.

<a id="conta-fora-do-cadastro"></a>

### 5. Ter uma conta basta para ler um relatório?

**Não. Desta vez, o operador C acertou a senha e, mesmo assim, foi recusado.** A conta dele ainda não está no cadastro, então o servidor não sabe a quem ela pertence.

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="imagens/5-conta-fora-do-cadastro-celular.svg">
    <img src="imagens/5-conta-fora-do-cadastro.svg" alt="O operador C acerta a senha e pede o relatório da Empresa A. Ele entrou na conta, mas não está no cadastro, e o pedido para ali, antes de chegar ao vínculo. A tela diz: Você entrou, mas sua conta ainda não foi liberada para consultar relatórios. Trocar a senha não resolve. Fale com a pessoa responsável pelos acessos da sua empresa. Se ela não conseguir resolver, procure o atendimento e informe a referência 731fa462. Nunca envie sua senha.">
  </picture>
</p>

```md
# 22:22:40  referencia=511abba8  conta=operador-c  etapa=login
#           resultado=ID token validado e sessão criada

  22:22:41  referencia=731fa462  conta=operador-c  operador=nenhum
            relatorio=relatorio-a  resultado=403  motivo=identidade sem associação
```

**Para Produto.** Aqui o login funcionou, e é isso que pode confundir. A pessoa pode trocar a senha e continuar sem acesso. A mensagem avisa que esse caminho não resolve. Eu olharia para este motivo quando alguém acabou de receber a conta.

**Para a equipe técnica.** No registro, `operador-c` é o nome da conta no Keycloak. Já `operador=nenhum` mostra que o cadastro ainda não ligou essa conta a ninguém, e por isso o pedido parou antes do vínculo. A resposta é o mesmo `403` do teste 4, mas o conserto é outro. Lá, seria conferir o vínculo do operador com a empresa. Aqui, é ligar a conta ao operador certo.

<a id="vinculo-retirado"></a>

### 6. E se a pessoa perde o acesso sem sair da conta?

**O relatório para de abrir já no pedido seguinte.** O operador A entrou e abriu o relatório da Empresa A. Com ele ainda dentro da conta, o vínculo foi retirado, e o relatório não abriu mais. Quando o vínculo foi devolvido, o relatório abriu de novo, sem outro login.

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="imagens/6-vinculo-retirado-celular.svg">
    <img src="imagens/6-vinculo-retirado.svg" alt="O operador A continua dentro da conta o tempo todo, sem novo login. Às 22:21:07, com o vínculo, o relatório da Empresa A abre. Às 22:21:22, com o vínculo retirado, ele não abre, e a tela mostra a referência 0403917c. Às 22:21:24, com o vínculo devolvido, ele abre de novo.">
  </picture>
</p>

```md
# 22:21:06  referencia=20f27351  conta=operador-a  etapa=login
#           resultado=ID token validado e sessão criada

  22:21:07  referencia=2f50a236  conta=operador-a  operador=operador-a
            relatorio=relatorio-a  resultado=200  motivo=leitura permitida

  22:21:22  referencia=0403917c  conta=operador-a  operador=operador-a
            relatorio=relatorio-a  resultado=403  motivo=sem vínculo ativo com a empresa

  22:21:24  referencia=b0c6547b  conta=operador-a  operador=operador-a
            relatorio=relatorio-a  resultado=200  motivo=leitura permitida
```

**Para Produto.** O caso só termina quando a pessoa abre o relatório de novo, e não quando alguém corrige o cadastro. Enquanto isso, a tela mostra a mesma orientação do teste 4: quem procurar e qual referência informar.

**Para a equipe técnica.** Há um login só para os três pedidos. O servidor confere o vínculo a cada um deles, em vez de guardar a resposta no login. Por isso, a mudança vale no pedido seguinte, sem esperar a pessoa sair da conta.

<a id="outro-operador"></a>

### 7. Tirar o acesso de um operador atrapalha o outro?

**Não. Com o operador A sem vínculo, o operador B continuou abrindo o relatório da Empresa B.** A mudança atingiu só quem devia.

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="imagens/7-outro-operador-celular.svg">
    <img src="imagens/7-outro-operador.svg" alt="Duas situações ao mesmo tempo. O operador A está com o vínculo retirado, e o relatório da Empresa A não abre para ele. O operador B continua com o vínculo ativo, e o relatório da Empresa B abre.">
  </picture>
</p>

```md
# 22:21:49  referencia=35274306  conta=operador-b  etapa=login
#           resultado=ID token validado e sessão criada

  22:21:52  referencia=6ba6e759  conta=operador-b  operador=operador-b
            relatorio=relatorio-b  resultado=200  motivo=leitura permitida
```

**Para Produto.** Isso ajuda a investigar uma reclamação. Se uma pessoa foi recusada, eu começaria pelo acesso dela. Se muitas foram recusadas ao mesmo tempo, procuraria antes uma falha geral.

**Para a equipe técnica.** Cada vínculo junta um operador e uma empresa. Mudar um deles não mexe nos outros.

<a id="o-que-acompanhar"></a>

## O que Produto pode acompanhar depois?

**Por que as pessoas são recusadas e quanto tempo esperam até o relatório abrir.** Cada registro já guarda a conta, o relatório, a hora e o motivo, e isso basta para fazer as duas contas.

| O que medir | Como contar | O que a resposta ajuda a decidir |
|---|---|---|
| **Recusas por motivo** | Quantas houve de cada motivo no período. | Se a maioria é de contas fora do cadastro, melhorar a liberação de quem chega antes de mexer no login. |
| **Tempo até o relatório abrir** | Da primeira recusa até a leitura seguinte que abriu, para a mesma conta e o mesmo relatório. | Se a espera não diminui, só a mensagem não bastou, e o próximo passo é olhar quem libera o acesso. |

**Um exemplo da espera.** Com o operador A sem o vínculo, pedi o relatório duas vezes, e ele foi recusado nas duas. Depois devolvi o vínculo à mão, e o relatório abriu.

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="imagens/tempo-ate-abrir-celular.svg">
    <img src="imagens/tempo-ate-abrir.svg" alt="Linha do tempo do operador A. Às 21:22:50, o relatório não abre, e a contagem começa. Às 21:26:00, continua sem abrir, e a contagem não recomeça. Às 21:28:22, o relatório abre, e a contagem termina. Foram 5 minutos e 32 segundos de espera.">
  </picture>
</p>

```md
  21:22:50  referencia=7f17ebaa  conta=operador-a  operador=operador-a
            relatorio=relatorio-a  resultado=403  motivo=sem vínculo ativo com a empresa

  21:26:00  referencia=a8d27fab  conta=operador-a  operador=operador-a
            relatorio=relatorio-a  resultado=403  motivo=sem vínculo ativo com a empresa

  21:28:22  referencia=17278599  conta=operador-a  operador=operador-a
            relatorio=relatorio-a  resultado=200  motivo=leitura permitida
```

Da primeira recusa até o relatório abrir, foram 5 minutos e 32 segundos. A segunda recusa não recomeça a conta, porque a pessoa já estava esperando. Esse é o tempo do meu teste, e não de um atendimento. **Com clientes, ainda não medi.**

**Para a equipe técnica.** Com clientes reais, o registro guardaria o identificador fixo da conta, porque o nome pode mudar ou se repetir. E só quem investiga teria acesso a ele.

<a id="onde-o-acesso-é-decidido"></a>

## Onde o acesso é decidido?

**No servidor, em duas partes escritas em Python.** Elas fazem as perguntas das imagens, uma por vez, e param na primeira resposta negativa. O teste 1 nem chega aqui, porque a senha errada para no Keycloak. À direita de cada linha está o que ela faz. O programa completo do login não está neste repositório, só estas duas partes.

**Parte 1 · Quem é a pessoa?**

```python
# O que checa: alguém entrou na conta? Essa conta está no cadastro?

identidade = session.get("identidade")                       # Pega quem entrou na conta.
if identidade is None:                                       # Ninguém entrou?
    return Response(MENSAGENS["sem login"],                  # Pede para entrar e para aqui.
                    status=401, mimetype="text/plain")       # 401: ainda não sei quem é.

chave = (identidade.get("iss"), identidade.get("sub"))       # Junta o Keycloak e o ID da conta.
operador = operadores_por_identidade.get(chave)              # Procura essa conta no cadastro.
if operador is None:                                         # Não achou? É o teste 5.
    resposta = Response(status=403, mimetype="text/plain")   # 403: sei quem é, mas não pode ler.
    return registrar_leitura(                                # Anota no registro que a conta
        "nenhum", relatorio_id, resposta,                    # não tem operador e mostra
        "identidade sem associação")                         # a mensagem desse motivo.
```

**Parte 2 · Ela pode ler este relatório?** Além do vínculo, esta parte confere se o relatório existe e se o celular está autorizado.

```python
# O que checa: o relatório existe? O operador tem vínculo com a empresa dele? O celular pode ler?

relatorio = RELATORIOS.get(relatorio_id)                     # Procura o relatório pedido.
if relatorio is None:                                        # Não existe?
    return Response("Relatorio nao encontrado.",             # Avisa e para aqui.
                    status=404, mimetype="text/plain")       # 404: não encontrei.

vinculo_ativo = cadastro_vinculos.get(                       # Procura o vínculo do operador
    (operador, relatorio["empresa"]), False)                 # com a empresa do relatório.
if operador not in LEITORES or not vinculo_ativo:            # Sem permissão ou sem vínculo?
    return Response("Leitura negada.",                       # Recusa. São os testes 4 e 6.
                    status=403, mimetype="text/plain")       # 403: sei quem é, mas não pode ler.

chave_aparelho = (operador, relatorio["empresa"], aparelho)  # Junta operador, empresa e celular.
if APARELHOS.get(chave_aparelho) != "autorizado":            # Esse celular não está autorizado?
    return Response("Leitura negada.",                       # Recusa.
                    status=403, mimetype="text/plain")       # 403 de novo, por outro motivo.

return Response(relatorio["conteudo"],                       # Passou em tudo: entrega o relatório.
                mimetype="text/plain")                       # São os testes 2, 3 e 7.
```

A parte 2 devolve só o texto curto. Antes de responder, o servidor anota o pedido no registro e troca esse texto pela mensagem do motivo, com a referência. O celular é simulado e, neste login, é sempre o já conhecido. Por isso, ele nunca foi o motivo de uma recusa aqui.

**Continue:** [o login e a decisão em diagramas](../arquitetura-oidc.md) · [as mesmas regras em 12 testes automáticos](../testes-de-acesso/README.md) · [voltar ao portfólio](../../../README.md#keycloak)

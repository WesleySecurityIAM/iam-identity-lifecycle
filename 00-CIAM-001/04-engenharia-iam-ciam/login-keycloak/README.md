# O que o login pelo Keycloak já comprovou no navegador?

Regras de IAM/CIAM · **Autenticação e autorização**

**Que entrar na conta ainda não libera o relatório.** O Keycloak, programa que cuida do login, confirma quem é a pessoa. Depois, o servidor confere se ela pode ver os dados daquela empresa.

## “Entrei na minha conta. Por que o relatório não abre?”

**Nos testes, essa reclamação teve três causas, e cada uma se resolve de um jeito:**

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="imagens/tres-causas-celular.png">
    <img src="imagens/tres-causas.png" width="760" alt="O relatório não abre teve três causas. Senha errada: a pessoa nem entra na conta, e ela mesma tenta de novo. Conta fora do cadastro: ela entra, mas ninguém ligou a conta a um operador, e a empresa libera a conta. Sem vínculo com a empresa: ela entra, mas não pode ver os dados daquela empresa, e a empresa confere o vínculo.">
  </picture>
</p>

**Cadastro** é a lista que diz a qual operador cada conta pertence. **Vínculo** é a ligação desse operador com uma empresa.

<a id="resultados-no-navegador"></a>
<a id="próxima-verificação"></a>
<a id="reteste-local"></a>

<a id="a-história-em-sete-testes"></a>

## O que aconteceu em cada teste?

**Quem podia ler leu, e quem não podia foi recusado.** Abra uma pergunta para ver a tela, o registro e o que ela ensina.

<a id="senha-errada"></a>
<a id="1-quem-erra-a-senha-consegue-entrar"></a>

<details>
<summary><b>1. Quem erra a senha consegue entrar?</b> Não. A pessoa fica na tela de login.</summary>

<br>

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="imagens/1-senha-errada-celular.png">
    <img src="imagens/1-senha-errada.png" width="760" alt="O operador C tenta entrar com a senha errada. A conferência para na primeira pergunta, entrou na conta, com a resposta não. Ele nem chega ao cadastro nem ao vínculo com a empresa. A tela de login do Keycloak mostra o texto Invalid username or password, que quer dizer usuário ou senha inválidos.">
  </picture>
</p>

```md
# 22:22:06  Flask     Início de login OIDC no realm ciam-lab.

# 22:22:27  Keycloak  LOGIN_ERROR
#                     error=invalid_user_credentials  username=operador-c
```

**Para Produto.** Quem errou a digitação resolve sozinho. Quem esqueceu a senha pode depender de outra pessoa: no Itaú Empresas, [a nova senha do operador](https://www.itau.com.br/atendimento-itau/para-empresas/acessos/esqueci-minha-senha-eletronica-o-que-faco) é gerada por quem cuida dos acessos da empresa. Eu conferiria se a tela mostra esse caminho. Nesta tela do laboratório, ele não aparece.

**Para a equipe técnica.** A senha é digitada no Keycloak e não passa pelo Flask. O erro fica nos eventos do Keycloak, e é lá que eu procuraria quando o cliente diz “não consigo entrar”.

</details>

<a id="propria-empresa"></a>
<a id="extrato-sanitizado-do-login-e-de-l01"></a>
<a id="2-quem-acerta-a-senha-abre-o-relatório-da-própria-empresa"></a>

<details>
<summary><b>2. Quem acerta a senha abre o relatório da própria empresa?</b> Sim, depois de três conferências.</summary>

<br>

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="imagens/2-operador-a-abre-celular.png">
    <img src="imagens/2-operador-a-abre.png" width="760" alt="O operador A, da Empresa A, pede o relatório da Empresa A. As três conferências dão certo: ele entrou na conta, está no cadastro e tem vínculo com a Empresa A. A tela mostra o relatório da Empresa A.">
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

</details>

<a id="empresa-b"></a>
<a id="3-na-outra-empresa-funciona-do-mesmo-jeito"></a>

<details>
<summary><b>3. Na outra empresa funciona do mesmo jeito?</b> Sim, com outra conta e outra empresa.</summary>

<br>

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="imagens/3-operador-b-abre-celular.png">
    <img src="imagens/3-operador-b-abre.png" width="760" alt="O operador B, da Empresa B, pede o relatório da Empresa B. As três conferências dão certo: ele entrou na conta, está no cadastro e tem vínculo com a Empresa B. A tela mostra o relatório da Empresa B.">
  </picture>
</p>

```md
# 22:21:49  referencia=35274306  conta=operador-b  etapa=login
#           resultado=ID token validado e sessão criada

  22:21:51  referencia=73da74ba  conta=operador-b  operador=operador-b
            relatorio=relatorio-b  resultado=200  motivo=leitura permitida
```

**Para Produto.** Testar uma empresa só não mostra se a regra vale para as outras. Com duas, já dá para comparar.

**Para a equipe técnica.** Este teste prepara o próximo. Ele mostra que o relatório da Empresa B existe e abre. Assim, a recusa do operador A nesse mesmo relatório não é um defeito do relatório.

</details>

<a id="outra-empresa"></a>
<a id="4-um-operador-consegue-ver-o-relatório-de-outra-empresa"></a>

<details>
<summary><b>4. Um operador consegue ver o relatório de outra empresa?</b> Não, e nenhum dado aparece.</summary>

<br>

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="imagens/4-outra-empresa-celular.png">
    <img src="imagens/4-outra-empresa.png" width="760" alt="O operador A, da Empresa A, pede o relatório da Empresa B. Ele entrou na conta e está no cadastro, mas não tem vínculo com a Empresa B, e o pedido para ali. A tela diz: Você não tem acesso a este relatório no momento. Fale com a pessoa responsável pelos acessos da sua empresa. Se ela não conseguir resolver, procure o atendimento e informe a referência 9c375d08. Nunca envie sua senha.">
  </picture>
</p>

```md
# 22:21:06  referencia=20f27351  conta=operador-a  etapa=login
#           resultado=ID token validado e sessão criada

  22:21:08  referencia=9c375d08  conta=operador-a  operador=operador-a
            relatorio=relatorio-b  resultado=403  motivo=sem vínculo ativo com a empresa
```

**Para Produto.** Entrar de novo não resolveria. Por isso, a tela não pede outro login e aponta para a pessoa que cuida dos acessos na empresa.

**Para a equipe técnica.** O pedido foi feito direto pelo endereço, sem passar por botão. Esconder o botão não protegeria o relatório. Quem protege é o servidor, que descobre a empresa pelo próprio relatório, e não pelo que o navegador informa.

</details>

<a id="conta-fora-do-cadastro"></a>
<a id="5-ter-uma-conta-basta-para-ler-um-relatório"></a>

<details>
<summary><b>5. Ter uma conta basta para ler um relatório?</b> Não. Ela também precisa estar no cadastro.</summary>

<br>

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="imagens/5-conta-fora-do-cadastro-celular.png">
    <img src="imagens/5-conta-fora-do-cadastro.png" width="760" alt="O operador C acerta a senha e pede o relatório da Empresa A. Ele entrou na conta, mas não está no cadastro, e o pedido para ali, antes de chegar ao vínculo. A tela diz: Você entrou, mas sua conta ainda não foi liberada para consultar relatórios. Trocar a senha não resolve. Fale com a pessoa responsável pelos acessos da sua empresa. Se ela não conseguir resolver, procure o atendimento e informe a referência 731fa462. Nunca envie sua senha.">
  </picture>
</p>

```md
# 22:22:40  referencia=511abba8  conta=operador-c  etapa=login
#           resultado=ID token validado e sessão criada

  22:22:41  referencia=731fa462  conta=operador-c  operador=nenhum
            relatorio=relatorio-a  resultado=403  motivo=identidade sem associação
```

**Para Produto.** O login funcionou, e é isso que pode confundir. A pessoa pode trocar a senha e continuar sem acesso, e a mensagem avisa que esse caminho não resolve. Eu olharia para este motivo quando alguém acabou de receber a conta.

**Para a equipe técnica.** No registro, `operador=nenhum` mostra que o cadastro ainda não ligou essa conta a ninguém. A resposta é o mesmo `403` do teste 4, mas o conserto é outro. Lá, seria conferir o vínculo. Aqui, é ligar a conta ao operador certo.

</details>

<a id="vinculo-retirado"></a>
<a id="6-e-se-a-pessoa-perde-o-acesso-sem-sair-da-conta"></a>

<details>
<summary><b>6. E se a pessoa perde o acesso sem sair da conta?</b> O relatório para de abrir no pedido seguinte.</summary>

<br>

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="imagens/6-vinculo-retirado-celular.png">
    <img src="imagens/6-vinculo-retirado.png" width="760" alt="O operador A não saiu da conta em nenhum momento. Às 22:21:07, com o vínculo, o relatório abre. Às 22:21:22, sem o vínculo, ele não abre. Às 22:21:24, com o vínculo de volta, ele abre de novo.">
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

**Para Produto.** O caso só termina quando a pessoa abre o relatório de novo, e não quando alguém corrige o cadastro. Enquanto isso, a tela mostra quem procurar e qual referência informar.

**Para a equipe técnica.** Há um login só para os três pedidos. O servidor confere o vínculo em cada um, em vez de guardar a resposta no login. Por isso, a mudança vale sem esperar a pessoa sair da conta.

</details>

<a id="outro-operador"></a>
<a id="7-tirar-o-acesso-de-um-operador-atrapalha-o-outro"></a>

<details>
<summary><b>7. Tirar o acesso de um operador atrapalha o outro?</b> Não. O operador B continuou lendo.</summary>

<br>

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="imagens/7-outro-operador-celular.png">
    <img src="imagens/7-outro-operador.png" width="760" alt="A mudança atingiu só quem devia. O operador A, sem o vínculo, não abre o relatório da Empresa A. O operador B, com o vínculo, continua abrindo o relatório da Empresa B.">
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

</details>

*O operador A é da Empresa A, e o operador B, da Empresa B. O operador C tem conta, mas ainda não foi liberado. Testes de 30/12/2026, com Keycloak 26.8.4 e Flask no meu computador. As telas são desenhos, com a mensagem que apareceu no navegador. A ordem é a da história, e não a do relógio.*

<a id="duas-melhorias"></a>
<a id="o-que-os-primeiros-testes-mostraram"></a>
<a id="primeira-melhoria-a-tela-diz-o-próximo-passo"></a>
<a id="segunda-melhoria-cada-recusa-pode-ser-encontrada"></a>
<a id="o-que-produto-pode-acompanhar-depois"></a>
<a id="o-que-acompanhar"></a>

**A recusa também mudou.** Antes, a tela dizia só `Leitura negada.` Agora, ela diz quem procurar e mostra uma referência. [Veja antes e agora](../../01-produto-e-experiencia/mensagem-de-recusa.md).

<a id="onde-o-acesso-é-decidido"></a>

## Onde o acesso é decidido?

**No servidor, depois do login, em duas partes.** A primeira descobre a qual operador a conta pertence. A segunda é a [regra de leitura](../regra-de-leitura.md), na mesma ordem.

<details>
<summary><b>Para a equipe técnica: que código liga a conta ao operador?</b></summary>

<br>

O teste 1 nem chega aqui, porque a senha errada para no Keycloak.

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

Depois, o servidor confere o relatório, o vínculo e o celular. O vínculo decide os testes 4 e 6. Quando tudo passa, são os testes 2, 3 e 7.

Antes de responder, ele anota o pedido no registro e mostra a mensagem do motivo, com a referência. O celular é simulado e, neste login, é sempre o já conhecido. Por isso, ele nunca foi o motivo de uma recusa aqui. O programa completo do login não está neste repositório, só esta parte.

</details>

**Continue:** [como o login confirma quem é a pessoa](../arquitetura-oidc.md) · [voltar ao portfólio](../../../README.md#engenharia-ciam)

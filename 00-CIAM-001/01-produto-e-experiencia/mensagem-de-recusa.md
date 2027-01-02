# O que a tela diz quando o acesso é recusado?

Parte 4 · **Decisão**

**O que aconteceu, quem procurar e o que informar.** A pessoa continua sem ler, porque a regra está certa, mas sabe a quem pedir ajuda.

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="imagens/mensagem-antes-e-agora-celular.png">
    <img src="imagens/mensagem-antes-e-agora.png" width="760" alt="A mesma recusa, antes e agora. Antes, o texto era só: Leitura negada. Não dizia o que fazer. Agora, a tela diz: Você não tem acesso a este relatório no momento. Fale com a pessoa responsável pelos acessos da sua empresa. Se ela não conseguir resolver, procure o atendimento e informe a referência 7f17ebaa. Nunca envie sua senha. Ela diz quem procurar e o que informar.">
  </picture>
</p>

## Como a equipe acha o pedido do cliente?

**Pela referência que aparece na tela.** É um código curto, e nunca a senha.

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="imagens/referencia-na-tela-e-no-registro-celular.png">
    <img src="imagens/referencia-na-tela-e-no-registro.png" width="760" alt="O cliente informa a referência, e a equipe acha o pedido. O cliente diz: O relatório não abre. A referência é 7f17ebaa. No registro, a equipe encontra a mesma referência: quem pediu foi o operador-a, em 30/12, às 21:22:50, e o motivo foi sem vínculo ativo com a empresa.">
  </picture>
</p>

<a id="o-que-acompanhar"></a>

<a id="o-que-produto-pode-acompanhar"></a>

## Como saber se a mensagem ajudou?

**Pelo tempo entre a recusa e o relatório aberto.** Se ele não diminui, a mensagem sozinha não bastou. No meu teste, o operador A foi recusado duas vezes, e depois o vínculo dele voltou:

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="imagens/tempo-ate-abrir-celular.png">
    <img src="imagens/tempo-ate-abrir.png" width="760" alt="Quanto tempo a pessoa esperou? A primeira recusa foi às 21:22:50, e o relatório abriu às 21:28:22. Foram 5 minutos e 32 segundos. Tentar de novo não zera o tempo.">
  </picture>
</p>

É o tempo do laboratório. Com clientes, ainda não medi.

**O motivo mostra o que consertar.** Se a maioria das recusas é de conta ainda não liberada, o conserto está na liberação, e não no login.

<details>
<summary><b>Para a equipe técnica: o que fica no registro?</b> Quem pediu, o que pediu e o motivo, sem a senha.</summary>

<br>

O servidor escolhe o texto pelo motivo da recusa, e a resposta continua sendo `403`. A mensagem não diz de qual empresa é o relatório. A referência não libera nada, só serve para achar a linha. Senha, token e cookie não entram no registro.

```md
  21:22:50  referencia=7f17ebaa  conta=operador-a  operador=operador-a
            relatorio=relatorio-a  resultado=403  motivo=sem vínculo ativo com a empresa

  21:26:00  referencia=a8d27fab  conta=operador-a  operador=operador-a
            relatorio=relatorio-a  resultado=403  motivo=sem vínculo ativo com a empresa

  21:28:22  referencia=17278599  conta=operador-a  operador=operador-a
            relatorio=relatorio-a  resultado=200  motivo=leitura permitida
```

Com clientes reais, o registro guardaria o identificador fixo da conta, porque o nome pode mudar ou se repetir. E só quem investiga teria acesso a ele.

</details>

**Continue:** [as mensagens em cada teste do login](../04-engenharia-iam-ciam/login-keycloak/README.md#resultados-no-navegador) · [voltar ao portfólio](../../README.md#4-discovery-e-delivery-com-produto-e-tecnologia)

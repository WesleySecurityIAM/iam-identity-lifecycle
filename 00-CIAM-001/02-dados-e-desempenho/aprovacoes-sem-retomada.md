# Onde cada pedido parou?

Parte 2 · **Investigação** · `Planejado` Relatos de clientes

**O primeiro parou na confirmação de identidade. Do segundo, nada foi registrado depois da aprovação.** Os dois clientes reclamam igual. Só o registro de cada etapa mostra a diferença.

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="onde-parou-celular.png">
    <img src="onde-parou.png" width="760" alt="Até onde cada pedido chegou? Cliente 1: enviou o pedido às 23h46, a empresa aprovou às 23h48 e a confirmação de identidade falhou às 23h50. O relatório não abriu. Cliente 2: enviou o pedido às 00h02 e a empresa aprovou às 00h04. Depois disso, nada foi registrado, e não dá para saber se ele parou ali ou se o registro se perdeu.">
  </picture>
</p>

*Dados fictícios, do [arquivo de eventos](tentativas.csv), em horário UTC. O cliente 1 é o pedido REC-A, e o cliente 2, o REC-C.*

<a id="até-onde-chegou-cada-pedido-aprovado"></a>
<a id="onde-o-pedido-parou"></a>
<a id="o-mesmo-relato-duas-investigações"></a>

## O que eu faria em cada caso?

**Primeiro, achar a causa com a Engenharia. Só depois, mexer na tela.**

**1. A confirmação de identidade falhou**

- **Descobrir o motivo,** com a Engenharia. O registro só diz a etapa.
- **Dizer [o que acontece se falhar de novo](../01-produto-e-experiencia/prototipo/README.md#banco),** em Produto. A vez passa a ser do banco.

**2. Nada foi registrado depois da aprovação**

- **Ver no servidor se o relatório abriu,** com a Engenharia.
- **Reforçar o [aviso de que falta um passo](../01-produto-e-experiencia/prototipo/README.md#aprovado),** em Produto, se a pessoa parou ali.

## Por onde eu começaria?

**Pelo pedido sem registro.** Se o relatório abriu e o registro se perdeu, o erro está na medição, e não na tela.

**O que ainda não sei:** por que ele ficou sem registro. Uma hipótese é o celular sem internet. No [Google Analytics](https://support.google.com/analytics/answer/11198161?hl=pt-BR), por exemplo, o registro atrasa e pode ser ignorado.

## Isso pode acontecer com um cliente real?

**Pode. A [página do iToken](https://www.itau.com.br/atendimento-itau/para-empresas/itoken/quais-sao-os-tipos-de-itoken-e-como-faco-o-cadastro), do Itaú Empresas, mostra dois riscos parecidos:**

- **A confirmação pode falhar.** O representante que o banco não identifica pode ter de ir ao caixa eletrônico.
- **A aprovação pode não ser o fim.** No computador, o operador já liberado ainda precisa entrar de novo e pedir o iToken.

<a id="relatos"></a>

## Em que etapa os clientes PJ dizem que pararam?

`Planejado` **É o que os relatos públicos vão mostrar,** contados no Excel. O resultado ajuda a escolher qual tela testar primeiro.

<a id="calculo"></a>
<a id="quantos-pedidos-terminaram-no-prazo"></a>

**Continue:** [quantos recuperaram o acesso no prazo?](README.md#calculo) · [voltar ao portfólio](../../README.md#2-investigar-problemas-e-oportunidades)

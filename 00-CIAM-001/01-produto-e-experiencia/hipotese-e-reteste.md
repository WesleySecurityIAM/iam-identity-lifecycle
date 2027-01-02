# O que precisa funcionar para a mudança ir ao ar?

<a id="o-que-precisa-funcionar-para-a-mudança-entrar"></a>

Parte 4 · **Decisão**

**Três coisas, e duas já passaram nos testes.** Falta ver se a pessoa entende quem aprova, e isso depende de observar pessoas.

**A hipótese.** Enquanto espera a empresa, o operador pode ler “Continuar recuperação” como um convite para avançar sozinho. A nova tela troca o botão por [“Consultar andamento”](prototipo/README.md#espera) e diz quem aprova e onde.

<a id="proposta-para-o-backlog"></a>

## O que entra no backlog?

**Esta história, com três critérios de aceite:**

> **Como** operador, **quero** saber quem pode liberar meu pedido e como retomá-lo no celular, **para** não repetir uma etapa que depende da empresa.

1. **A pessoa reconhece quem aprova, onde e o que ela pode fazer.**<br>Hoje: falta o [teste com pessoas](teste-com-pessoas.md).
2. **Consultar não aprova o pedido.** Só o representante com esse poder aprova.<br>Hoje: passou nas telas e na [regra de quem aprova](../04-engenharia-iam-ciam/alcada-na-confirmacao.md), em testes separados.
3. **O sucesso só aparece com o relatório aberto no celular novo.**<br>Hoje: passou nas telas e na [regra que encerra o pedido](../04-engenharia-iam-ciam/recuperacao-e-uso-unico.md#verificacao), em testes separados.

Ficam fora deste item a análise no banco, a tela completa do representante, a expiração e o cancelamento do pedido.

<a id="decisao"></a>
<a id="o-que-me-faria-mudar-de-ideia"></a>

<a id="acompanhar-melhoria"></a>
<a id="como-saber-se-a-mudança-ajudou"></a>

## Como saber se a mudança ajudou?

**Com três sinais juntos.** Se só a taxa melhorar, a causa pode ser outra, como uma empresa que aprovou mais rápido.

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="tres-sinais-celular.png">
    <img src="tres-sinais.png" width="760" alt="A mudança só ajudou com os três sinais juntos. A pessoa entendeu: repetir o teste com a tela nova e ouvir o suporte. O acesso voltou no prazo: comparar a taxa em dois períodos. Nenhuma regra afrouxou: repetir os 12 testes do servidor.">
  </picture>
</p>

**Se um dos 12 testes falhar, a mudança para.** A taxa de recuperação só vale entre períodos parecidos.

**Continue:** [qual mudança eu recomendaria primeiro à liderança?](../03-comunicacao-executiva/README.md) · [voltar ao portfólio](../../README.md#4-discovery-e-delivery-com-produto-e-tecnologia)

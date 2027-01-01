# O que precisa funcionar para a mudança ir ao ar?

<a id="o-que-precisa-funcionar-para-a-mudança-entrar"></a>

[Capítulo 4](../../README.md#4-discovery-e-delivery-com-produto-e-tecnologia) · **Discovery e delivery**

**Três coisas: a pessoa entende quem aprova, a consulta não libera nada e o sucesso só aparece com o relatório aberto.** As duas últimas já passaram em testes separados, no protótipo e no servidor. A primeira depende de observar pessoas.

**Hipótese.** Enquanto espera a empresa, o operador pode ler “Continuar recuperação” como um convite para avançar sozinho. [“Consultar andamento” e a nova orientação](prototipo/README.md#espera) devem ajudar a identificar quem aprova, em qual canal e como voltar ao pedido.

## Proposta para o backlog

> **Como** operador, **quero** saber quem pode liberar meu pedido e como retomá-lo no celular, **para** não repetir uma etapa que depende da empresa.

| Critério de aceite | Como verificar e a situação de hoje |
|---|---|
| A pessoa reconhece o responsável, o canal e a ação disponível. | [Observar a primeira ação sem dar pistas](prototipo/README.md#teste) e pedir que explique a espera, sem depender da cor da tela.<br>**Hoje:** pendente. |
| Consultar mantém o pedido pendente. Só o representante habilitado aprova. | No protótipo, consultar antes da liberação. No Flask, comparar a [confirmação com e sem alçada](../04-engenharia-iam-ciam/alcada-na-confirmacao.md).<br>**Hoje:** passou nos dois, em testes à parte. |
| O sucesso só aparece depois da leitura permitida no celular novo. | Percorrer os [três desfechos](prototipo/README.md#desfechos) e conferir os [estados do pedido quando a verificação falha e quando passa](../04-engenharia-iam-ciam/recuperacao-e-uso-unico.md#verificacao).<br>**Hoje:** passou nos dois, em testes à parte. |

**Fora deste item.** Tela completa do representante, expiração e cancelamento do pedido.

<a id="decisao"></a>

## O que me faria mudar de ideia?

| Se eu observar que a pessoa... | Eu faria |
|---|---|
| tenta aprovar pelo celular | Rever a orientação e repetir o teste. Para avaliar só o botão, manter o resto do texto igual. |
| identifica o representante e retoma sem ajuda | Manter a proposta para outro teste. Uma a três observações ajudam a escolher o próximo passo e não estimam o efeito em todos os clientes. |
| já recebeu a aprovação e continua bloqueada | [Seguir a verificação e a leitura](../02-dados-e-desempenho/aprovacoes-sem-retomada.md) antes de mexer na espera. |

**Depois da mudança.** Comparar a [recuperação no prazo](../02-dados-e-desempenho/README.md) por aparelho, em períodos equivalentes, e revisar os pedidos aprovados sem retomada. A taxa também muda por demora na aprovação, falha de verificação ou perda de eventos. Se houver aprovação indevida ou bloqueio de acesso legítimo, interromper, corrigir e testar de novo.

**Continue:** [qual mudança eu recomendaria primeiro à liderança?](../03-comunicacao-executiva/README.md) · [a conferência da sugestão da IA](avaliacao-da-ia.md)

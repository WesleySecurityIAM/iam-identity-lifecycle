# Até onde chegou cada pedido aprovado?

[Capítulo 2](../../README.md#2-investigar-problemas-e-oportunidades) · **Investigação de problemas** · `Planejado` Relatos de clientes

**A empresa aprovou quatro pedidos. Dos três que completaram o prazo, só um tem a leitura do relatório registrada.** Os outros dois parecem iguais para o cliente, “aprovado e sem acesso”, mas pedem investigações diferentes.

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="onde-cada-pedido-parou-celular.svg">
    <img src="onde-cada-pedido-parou.svg" alt="Quatro pedidos fictícios, todos aprovados pela empresa, com prazo de 15 minutos. Três já tinham o prazo encerrado, e só um deles registrou o acesso de volta. REC-A parou na verificação, que falhou aos 4 minutos. REC-B teve o acesso de volta aos 4 minutos. REC-C não tem registro depois da aprovação, e não dá para saber se a pessoa parou ou se faltou um registro. REC-D ainda estava no prazo, com 8 minutos restantes.">
  </picture>
</p>

*Dados fictícios, desenhados a partir do [CSV de eventos](tentativas.csv). O prazo de 15 minutos, contado do início do pedido, é uma escolha do laboratório para comparar os pedidos. O corte da análise é 16/12/2026 às 00h20 UTC.*

## O mesmo relato, duas investigações

| Pedido | O que o registro mostra | O que eu faria |
|---|---|---|
| **REC-A** | Aprovado às 23h48 (`EV-002`). A verificação falhou às 23h50 (`EV-003`). O registro diz em que etapa parou, e não por quê. | Conferir o motivo com a equipe de identidade e ver se a [orientação para tentar de novo](../01-produto-e-experiencia/prototipo/README.md#desfechos) está clara. |
| **REC-C** | A aprovação das 00h04 é o último evento (`EV-009`). Não dá para saber se a pessoa parou ou se um registro se perdeu. | Comparar o registro do servidor com o da coleta, pelo mesmo pedido. |

**Por onde eu começaria.** Pelo REC-C. Se o servidor registrou a leitura e a coleta a perdeu, o erro está na taxa, e não na tela. Sem essa conferência, a causa continua aberta.

<a id="calculo"></a>

## Quantos pedidos terminaram no prazo?

**Um de três (1/3).** O quarto pedido ainda estava no prazo, então não conta como falha.

| Pedido | Prazo em UTC | Entra na conta? |
|---|---|---|
| REC-A | 23h46 a 00h01 | Sim, sem retomada. |
| REC-B | 23h59 a 00h14 | Sim, com retomada. Verificação às 00:02:30 e leitura às 00h03. |
| REC-C | 00h02 a 00h17 | Sim, sem retomada registrada. |
| REC-D | 00h13 a 00h28 | Ainda não. Foi aprovado às 00h16, e faltavam oito minutos no corte. |

**Duas armadilhas desta base.** O CSV tem 12 linhas e 11 eventos únicos, porque a leitura `EV-008` aparece duas vezes. E o REC-B começou em 15/12 e terminou em 16/12. Ele conta uma vez, no dia em que começou.

**O que a amostra não prova.** Quatro pedidos conferem a regra de contagem. Eles não medem o efeito da mensagem de espera. O CSV também é independente do Flask, onde [outro teste](../04-engenharia-iam-ciam/recuperacao-e-uso-unico.md#verificacao) simula uma verificação que falha, como a do REC-A.

**Continue:** [como a recuperação é medida](README.md) · [a hipótese para quem ainda espera](../01-produto-e-experiencia/hipotese-e-reteste.md)

# Quando vale mudar a mensagem de espera?

**Hipótese em teste · decisão após observação pendente.** Na leitura guiada, “Continuar recuperação” sugeriu que o operador podia avançar enquanto a empresa ainda precisava agir. Essa interpretação precisa ser confrontada com a primeira ação de um participante.

## Proposta para o backlog

Como operador de uma empresa, quero saber quem pode liberar meu pedido e como voltar à recuperação, para evitar tentativas na etapa errada.

**Mudança proposta.** Enquanto o pedido aguarda a empresa, identificar o representante e o computador habilitado e oferecer “Consultar andamento”. Após a aprovação, orientar a verificação. Manter as regras de acesso durante toda a jornada.

| Critério de aceite | Como conferir |
|---|---|
| A espera deixa claro quem age, onde e o que o operador pode fazer. | [Observar a primeira ação sem dar pistas](prototipo/README.md#teste). Checar também a leitura do estado sem depender da cor. |
| Consultar o pedido não libera o novo celular. | Na interface, o pedido continua pendente. No servidor, [a confirmação sem alçada é recusada](../04-engenharia-iam-ciam/alcada-na-confirmacao.md). |
| A tela só informa sucesso após a primeira leitura permitida. | Repetir os [três desfechos](prototipo/README.md#desfechos) e verificar a orientação em cada falha. |

## O que faria rever a hipótese

Se a pessoa tentar avançar sozinha, revisar o texto e repetir a tarefa. Se ela identificar o responsável e voltar à tela correta, mas continuar bloqueada, investigar a verificação e a leitura. Uma a três observações orientam a próxima decisão, sem estimar impacto na população.

**Acompanhamento proposto.** A cada comparação de períodos equivalentes, conferir a [taxa de recuperação no prazo](../02-dados-e-desempenho/README.md) por aparelho e o último evento das aprovadas sem retomada. Se houver aprovação indevida ou bloqueio de acesso legítimo, interromper a mudança, corrigir e retestar.

[Avaliação da sugestão de IA](avaliacao-da-ia.md) · [Produto](README.md) · [CIAM-001](../README.md)

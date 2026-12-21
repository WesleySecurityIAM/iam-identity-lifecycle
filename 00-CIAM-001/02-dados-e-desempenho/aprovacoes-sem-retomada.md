# A empresa aprovou. Por que o operador continua sem acesso?

**Dois pedidos aprovados ficaram sem retomada registrada no prazo.** Em um deles a verificação falhou. No outro, falta informação para identificar a causa. Eu começaria pela REC-C. Se o servidor registrou uma leitura válida que a coleta perdeu, a contagem precisa ser corrigida. Na REC-A, o próximo passo é investigar a falha de verificação.

## Seguindo uma tentativa no [CSV de eventos fictícios](tentativas.csv)

**REC-A · 15/12/2026, em UTC.** O operador iniciou a recuperação às 23h46 (`EV-001`). A empresa aprovou às 23h48 (`EV-002`). Às 23h50 a verificação falhou (`EV-003`). Não há leitura autorizada até 00h01. O registro localiza a etapa da falha, mas não explica por que a verificação falhou.

| Caso | O que investigar em seguida |
|---|---|
| REC-A · Verificação falhou | Conferir o motivo com a equipe de identidade e verificar se a [orientação para tentar novamente](../01-produto-e-experiencia/prototipo/README.md#desfechos) está clara. |
| REC-C · Último evento é a aprovação (`EV-009`) | Comparar os registros do servidor e da coleta pelo mesmo pedido. Se houve leitura autorizada no servidor, corrigir a medição. Sem essa confirmação, a causa continua aberta. |

Na [tela de falha](../01-produto-e-experiencia/prototipo/README.md#desfechos), o operador pode tentar novamente. A REC-C não permite concluir qual tela a pessoa viu.

O [cenário V01 no Flask](../04-engenharia-iam-ciam/recuperacao-e-uso-unico.md#verificacao) mostra como o servidor trata uma falha como a de REC-A. O CSV é um exercício independente da execução do Flask.

<a id="calculo"></a>

## Como conferir os quatro pedidos

A janela é de **15 minutos a partir do início**. O corte é **16/12/2026 às 00h20 UTC**. Esse prazo serve para a análise e independe da validade do pedido no Flask.

| Pedido | Janela em UTC | Decisão de contagem |
|---|---|---|
| REC-A | 23h46 a 00h01 | Entra sem retomada. |
| REC-B | 23h59 a 00h14 | Entra com retomada. Verificação às 00:02:30 e leitura às 00h03. |
| REC-C | 00h02 a 00h17 | Entra sem retomada registrada após a aprovação das 00h04. |
| REC-D | 00h13 a 00h28 | Fica em aberto. Apesar da aprovação às 00h16, faltam oito minutos no corte. |

**12 linhas, 11 eventos únicos, 4 pedidos.** A leitura `EV-008` aparece duas vezes. REC-B pertence a 15/12, data de início. Das três tentativas com janela completa, **uma terminou no prazo (1/3)**. As outras duas tiveram aprovação sem retomada registrada. A amostra não mede o impacto da mensagem de espera.

**[Próximo passo · conferir como medir a recuperação](README.md)** · [Ver a hipótese para quem ainda aguarda](../01-produto-e-experiencia/hipotese-e-reteste.md) · [Voltar à jornada](../01-produto-e-experiencia/README.md)

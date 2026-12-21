# Quantos pedidos aprovados ficaram sem retomada registrada?

**Dois pedidos na amostra fictícia.** Em REC-A há uma falha de verificação. Em REC-C o registro termina na aprovação. A segunda situação exige conferir a coleta antes de concluir que o operador desistiu ou ficou bloqueado.

## Como conferir no [CSV de quatro tentativas](tentativas.csv)

O exemplo usa uma janela de **15 minutos a partir do início** e corte em **16/12/2026 às 00h20 UTC**. Só entram na taxa tentativas cuja janela inteira já passou. Este prazo é uma convenção de análise, independente da validade do pedido no Flask.

| Tentativa | Janela em UTC | Último marco observado | Entra na taxa? |
|---|---|---|---|
| REC-A | 23h46 a 00h01 | Verificação falhou após a aprovação. | Sim, sem retomada. |
| REC-B | 23h59 a 00h14 | Verificação concluída e relatório aberto às 00h03. | Sim, concluída. |
| REC-C | 00h02 a 00h17 | Aprovação às 00h04, sem evento posterior. | Sim, sem retomada registrada. |
| REC-D | 00h13 a 00h28 | Aprovação às 00h16. Restam oito minutos no corte. | Ainda não. |

**Conferência do exemplo.** Uma das três tentativas elegíveis terminou no prazo (1/3). REC-B pertence a 15/12, dia de início. A leitura `EV-008` aparece duas vezes com os mesmos dados e conta uma vez. REC-D fica em aberto mesmo já tendo aprovação.

**Decisão.** Investigar a verificação de REC-A e a cobertura dos eventos de REC-C. Esses registros não mostram se alguém entendeu a tela de espera. A amostra serve para conferir a regra de cálculo. A comparação de períodos em Excel e SQL permanece pendente.

[Indicadores](README.md) · [CIAM-001](../README.md) · [Portfólio](../../README.md)

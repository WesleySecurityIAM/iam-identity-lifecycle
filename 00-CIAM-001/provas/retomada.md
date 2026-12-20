# Quando a aprovação resulta em acesso?

**A aprovação foi bem-sucedida nos dois testes. Só V02 terminou com a leitura do relatório no celular novo.**

| Etapa | [V01 · verificação falhou](../recuperacao-pj/rodada-02.txt#L87-L94) | [V02 · verificação passou](../recuperacao-pj/rodada-02.txt#L96-L106) |
|---|---|---|
| Aprovação | `200` | `200` |
| Verificação simulada | `403` | `200` |
| Leitura no novo aparelho | `403` | `200` |
| Leitura no antigo | `200` | `403` |
| Estado final | Aguarda verificação | Pedido consumido |

Em V02, após a verificação, o pedido ainda aguardava a leitura. A primeira resposta autorizada para o relatório esperado concluiu a tentativa. Uma nova tentativa de usar o pedido recebeu `409`.

**Como medir.** Na análise planejada, uma aprovação sem leitura registrada exige conferir a coleta e o último evento da tentativa. Os dois testes demonstram regras. As [taxas da jornada](../README.md#indicadores-da-jornada) ainda dependem da análise dos dados sintéticos no Excel e no SQL.

### Como conferir

Na [pasta da matriz](../recuperacao-pj/README.md#como-reproduzir), com o ambiente preparado, execute `python reproduzir.py V01 V02`. Os links nos resultados abrem os trechos da rodada local de 20/12/2026, com sessões simuladas no Flask.

[Regra que registra a retomada](../recuperacao-pj/teste_verificacao.py#L46-L59) · [Voltar à jornada PJ](../README.md)

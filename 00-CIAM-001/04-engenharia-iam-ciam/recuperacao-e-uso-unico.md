# Quando a recuperação termina e o pedido deixa de valer?

**Os dois pedidos de teste receberam aprovação. Só V02 chegou à leitura autorizada no celular novo.** A regra preserva a possibilidade de tentar a verificação novamente após uma falha e recusa o reúso de um pedido já consumido.

**Para Produto.** Após a aprovação, orientar a verificação. Se ela falhar, mostrar como tentar de novo. Anunciar sucesso nessa etapa contaria como recuperado um operador que ainda não consegue trabalhar.

## V01 e V02 · O resultado da verificação muda

| Etapa no Flask local | [V01 · Falha](../recuperacao-pj/rodada-02.txt#L87-L94) | [V02 · Sucesso](../recuperacao-pj/rodada-02.txt#L96-L106) |
|---|---|---|
| Aprovação | `200` | `200` |
| Verificação simulada | `403` | `200` |
| Estado antes de ler | Aguarda verificação | Aguarda retomada |
| Leitura no novo celular | `403` | `200` com o relatório A |
| Leitura no antigo | `200` | `403` sem relatório |
| Pedido ao final | Aguarda verificação | Consumido |

**Para Engenharia.** Uma verificação favorável deixa o pedido em `aguardando_retomada`. O [registro da primeira leitura](../recuperacao-pj/teste_verificacao.py#L46-L59) exige `GET` com `200`, pedido na sessão e correspondência de operador, aparelho e relatório. Repetir a verificação retornou `409` e preservou o horário de conclusão e os estados dos aparelhos.

## V03 · A aprovação pertence ao pedido

Com a REC-001 aprovada, a REC-002 do mesmo operador continuou pendente. A verificação da segunda recebeu `409` e a leitura `403`. Só depois da aprovação própria [as duas operações retornaram `200`](../recuperacao-pj/rodada-02.txt#L108-L113). A REC-001 permaneceu intacta.

**Limite e reprodução.** Pedidos em memória, execução sequencial e verificação simulada. A prova não cobre concorrência ou MFA real. [Preparar o ambiente](../recuperacao-pj/README.md#como-reproduzir) e executar `python reproduzir.py V01 V02 V03`.

[Teste dos dois pedidos](../recuperacao-pj/teste_aprovacao_por_pedido.py#L42-L71) · [Extrato V01–V03](../provas/retomada.md) · [Engenharia](README.md) · [CIAM-001](../README.md)

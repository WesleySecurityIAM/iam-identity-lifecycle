# O representante ainda pode aprovar?

**Abrir o pedido não garante poder de confirmação.** O servidor verifica o vínculo com a empresa e a alçada para aquela operação na abertura e novamente ao confirmar.

| Mesmo pedido, mesmo representante | Abertura | Confirmação | Estado do pedido |
|---|---|---|---|
| [A01 · alçada mantida](../recuperacao-pj/rodada-02.txt#L41-L49) | `200` | `200` | Aprovado, aguardando verificação |
| [A02 · alçada retirada após a abertura](../recuperacao-pj/rodada-02.txt#L51-L60) | `200` | `403` | Pendente |

Em A02, a decisão interna registrou `sem_alcada_vigente`. Nos dois testes, o celular novo continuou pendente e o antigo permaneceu autorizado. A confirmação em A01 libera somente a etapa de verificação.

**Efeito na jornada.** Se a aprovação for recusada, o operador ainda precisa da decisão de um representante habilitado. [A04 mostra outro representante assumindo o mesmo pedido](../recuperacao-pj/rodada-02.txt#L71-L85).

### Como conferir

Na [pasta da matriz](../recuperacao-pj/README.md#como-reproduzir), com o ambiente preparado, execute `python reproduzir.py A01 A02 A04`. Os links nos resultados abrem os trechos da rodada local de 20/12/2026, com sessões simuladas no Flask.

[Regra de aprovação no Flask](../recuperacao-pj/teste_aprovacao.py#L19-L51) · [Voltar à jornada PJ](../README.md)

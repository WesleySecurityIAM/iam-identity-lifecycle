# O representante ainda pode aprovar depois de perder a alçada?

**O representante precisa ter alçada no momento da confirmação.** Alçada é a permissão para aprovar essa operação em nome da empresa. Se ela mudar com a tela aberta, o servidor precisa consultar a regra de novo.

**Para Produto.** Se a confirmação for recusada por falta de alçada, manter “Aguardando liberação” e indicar que outro representante habilitado pode agir. Pedir ao operador que repita a verificação nesse momento seria prematuro.

## A01 e A02 · Mesmo representante e pedido

No Flask local, o representante abriu a REC-001 da Empresa A em sessão própria. Em A02, o teste retirou apenas a alçada entre a abertura (`GET`) e a confirmação (`POST`).

| Cenário | Abertura | Confirmação esperada e observada | Efeito |
|---|---|---|---|
| [A01 · Alçada mantida](../recuperacao-pj/rodada-02.txt#L41-L49) | `200` | Permitir · `200` | Aguarda verificação do operador. |
| [A02 · Alçada retirada](../recuperacao-pj/rodada-02.txt#L51-L60) | `200` | Negar · `403` | Pedido pendente, sem aprovador. |

**Para Engenharia.** O servidor obtém a empresa pelo pedido e exige a combinação de representante, empresa e operação. Em A02, registrou `sem_alcada_vigente` e preservou o pedido sem aprovador. Nos dois casos, o novo aparelho ficou pendente e o antigo permaneceu autorizado.

**Dois controles adicionais.** A [tentativa de aprovação por outra empresa · A03](../recuperacao-pj/rodada-02.txt#L62-L69) resultou em recusa na abertura e na confirmação. Na [substituição do representante · A04](../recuperacao-pj/rodada-02.txt#L71-L85), o servidor registrou o segundo representante como aprovador.

**Limite e reprodução.** A simulação usa alçada simples e sessões preparadas. [Preparar o ambiente](../recuperacao-pj/README.md#como-reproduzir) e executar `python reproduzir.py A01 A02 A03 A04`.

[Regra no Flask](../recuperacao-pj/teste_aprovacao.py#L19-L51) · [Extrato A01–A04](../provas/alcada.md) · [Engenharia](README.md) · [CIAM-001](../README.md)

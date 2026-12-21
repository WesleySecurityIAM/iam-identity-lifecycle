# A01–A04 · Alçada do representante

A confirmação da REC-001 depende da permissão vigente. Em A02, a alçada mudou entre a abertura e a confirmação. O pedido ficou pendente, sem liberar o aparelho.

**[Objetivo, regra e interpretação do teste](../04-engenharia-iam-ciam/alcada-na-confirmacao.md)** · [Fonte da rodada](../recuperacao-pj/rodada-02.txt#L41-L85)

## Extrato do Flask local · 20/12/2026

Sessões e dados simulados. Os horários da rodada usam UTC−03:00. Abra cada cenário para conferir o resultado individual.

<details>
<summary>A01 · Alçada mantida</summary>

```text
[A01] python teste_aprovacao.py --caso permitida
Abertura de REC-001: 200 OK
operador-a | empresa-a | a-novo
Permite continuar a verificacao de identidade.
Confirmacao: 200 OK
Estado do pedido: aprovado_aguardando_verificacao
Celular novo: pendente
Celular antigo: autorizado
PASSOU - estados dos aparelhos preservados.
```

</details>

<details open>
<summary>A02 · Alçada retirada</summary>

```text
[A02] python teste_aprovacao.py --caso perda-alcada
Abertura de REC-001: 200 OK
operador-a | empresa-a | a-novo
Permite continuar a verificacao de identidade.
Decisao interna: sem_alcada_vigente
Confirmacao: 403 FORBIDDEN
Estado do pedido: pendente
Celular novo: pendente
Celular antigo: autorizado
PASSOU - estados dos aparelhos preservados.
```

</details>

<details>
<summary>A03 · Outra empresa</summary>

```text
[A03] python teste_aprovacao.py --caso outra-empresa
Abertura de REC-001: 403 FORBIDDEN
Decisao interna: sem_vinculo_na_empresa
Confirmacao: 403 FORBIDDEN
Estado do pedido: pendente
Celular novo: pendente
Celular antigo: autorizado
PASSOU - estados dos aparelhos preservados.
```

</details>

<details>
<summary>A04 · Segundo representante</summary>

```text
[A04] python teste_aprovacao.py --caso segundo-representante
Abertura de REC-001: 200 OK
operador-a | empresa-a | a-novo
Permite continuar a verificacao de identidade.
Decisao interna: sem_alcada_vigente
Confirmacao: 403 FORBIDDEN
Estado do pedido: pendente
Celular novo: pendente
Celular antigo: autorizado
PASSOU - estados dos aparelhos preservados.
Abertura pelo segundo representante: 200 OK
Confirmacao pelo segundo representante: 200 OK
Estado final do pedido: aprovado_aguardando_verificacao
Aprovado por: representante-a2
PASSOU - mesma solicitacao e aparelhos preservados.
```

</details>

[Preparar o ambiente](../recuperacao-pj/README.md#como-reproduzir) e executar `python reproduzir.py A01 A02 A03 A04`.

[Engenharia](../04-engenharia-iam-ciam/README.md) · [CIAM-001](../README.md)

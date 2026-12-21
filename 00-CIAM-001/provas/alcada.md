# A01–A04 · Alçada do representante

A confirmação da REC-001 depende da permissão vigente. Em A02, a alçada mudou entre a abertura e a confirmação. O pedido ficou pendente, sem liberar o aparelho.

**[Como interpretar a decisão do servidor](../04-engenharia-iam-ciam/alcada-na-confirmacao.md)** · [Código da regra e dos testes](../04-engenharia-iam-ciam/alcada-na-confirmacao.md#codigo) · [Fonte da rodada](../recuperacao-pj/rodada-02.txt#L41-L85)

## Extrato do Flask local · 20/12/2026

Sessões e aparelhos simulados. Cada trecho vem da mesma rodada local, em UTC−03:00.

<a id="a01"></a>

### Representante confirma o pedido com alçada vigente · A01

A confirmação libera a verificação do operador. Os aparelhos continuam como estavam.

[Ver o teste em Python](../recuperacao-pj/teste_aprovacao.py#L80-L100) · [Localizar na rodada completa](../recuperacao-pj/rodada-02.txt#L41-L49)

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

<a id="a02"></a>

### Representante perde a alçada com o pedido aberto · A02

O teste retira a alçada entre a abertura e a confirmação. A leitura anterior do pedido não basta para aprová-lo.

[Ver o teste em Python](../recuperacao-pj/teste_aprovacao.py#L91-L108) · [Localizar na rodada completa](../recuperacao-pj/rodada-02.txt#L51-L60)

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

<a id="a03"></a>

### Representante de outra empresa tenta aprovar o pedido · A03

Sem vínculo com a empresa do pedido, o representante não recebe seus dados nem consegue aprová-lo.

[Ver o teste em Python](../recuperacao-pj/teste_aprovacao.py#L80-L108) · [Localizar na rodada completa](../recuperacao-pj/rodada-02.txt#L62-L69)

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

<a id="a04"></a>

### Outro representante assume o pedido pendente · A04

Após a primeira recusa, outra sessão confirma a mesma solicitação. O registro identifica o segundo representante como aprovador.

[Ver o teste em Python](../recuperacao-pj/teste_aprovacao.py#L116-L131) · [Localizar na rodada completa](../recuperacao-pj/rodada-02.txt#L71-L85)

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

[Reproduzir apenas este grupo](../recuperacao-pj/README.md#como-reproduzir) · Use os identificadores `A01 A02 A03 A04` após `reproduzir.py`.

[Matriz completa](../recuperacao-pj/README.md) · [Engenharia](../04-engenharia-iam-ciam/README.md) · [CIAM-001](../README.md)

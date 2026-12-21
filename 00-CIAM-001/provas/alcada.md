# A01–A04 · Alçada do representante

O representante abriu a solicitação. Antes de permitir que o operador avance, é preciso saber se quem confirma ainda pode agir por aquela empresa. Compare a decisão na abertura com a decisão na confirmação e confira a autoria registrada.

**[Entender quando revalidar a alçada](../04-engenharia-iam-ciam/alcada-na-confirmacao.md)** · [Localizar a regra de aprovação e seus testes](../04-engenharia-iam-ciam/alcada-na-confirmacao.md#codigo) · [Conferir o trecho original da rodada de 20/12](../recuperacao-pj/rodada-02.txt#L41-L85)

## Extrato do Flask local · 20/12/2026

Sessões e aparelhos simulados. Cada trecho vem da mesma rodada local, em UTC−03:00.

<a id="a01"></a>

### Representante confirma o pedido com alçada vigente · A01

**Com a alçada vigente, o que a confirmação libera para o operador?**

A confirmação libera a verificação do operador. Os aparelhos continuam como estavam.

[A01 em Python · Conferir o estado do pedido após a confirmação](../recuperacao-pj/teste_aprovacao.py#L80-L100) · [Conferir a saída original de A01](../recuperacao-pj/rodada-02.txt#L41-L49)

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

**Se o representante perder a alçada com a tela aberta, ainda consegue aprovar?**

O teste retira a alçada entre a abertura e a confirmação. A leitura anterior do pedido não basta para aprová-lo.

[A02 em Python · Localizar a retirada da alçada antes da confirmação](../recuperacao-pj/teste_aprovacao.py#L91-L108) · [Conferir a saída original de A02](../recuperacao-pj/rodada-02.txt#L51-L60)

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

**Um representante de outra empresa pode conhecer ou confirmar este pedido?**

Sem vínculo com a empresa do pedido, o representante não recebe seus dados nem consegue aprová-lo.

[A03 em Python · Conferir a proteção do pedido na abertura e na confirmação](../recuperacao-pj/teste_aprovacao.py#L80-L108) · [Conferir a saída original de A03](../recuperacao-pj/rodada-02.txt#L62-L69)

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

**Se outro representante assumir, a quem o servidor atribui a aprovação?**

Após a primeira recusa, outra sessão confirma a mesma solicitação. O registro identifica o segundo representante como aprovador.

[A04 em Python · Conferir o aprovador registrado na segunda sessão](../recuperacao-pj/teste_aprovacao.py#L116-L131) · [Conferir a saída original de A04](../recuperacao-pj/rodada-02.txt#L71-L85)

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

**Alcance desta prova.** O clique só deve liberar a próxima etapa com uma decisão válida. Estes casos usam alçada simples e não testam dupla aprovação.

[Repetir estes cenários no Flask local](../recuperacao-pj/README.md#como-reproduzir) · Use os identificadores `A01 A02 A03 A04` após `reproduzir.py`.

[Comparar as 12 previsões com as respostas](../recuperacao-pj/README.md) · [Investigar outra causa da recusa](../04-engenharia-iam-ciam/README.md) · [Voltar à jornada do operador](../README.md)

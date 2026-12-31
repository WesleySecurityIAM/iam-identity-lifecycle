# Alçada do representante

<a id="a01a04--alçada-do-representante"></a>

O representante abriu a solicitação. Antes de permitir que o operador avance, é preciso saber se quem confirma ainda pode agir por aquela empresa. Compare a decisão na abertura com a decisão na confirmação e confira a autoria registrada.

**[Entender quando revalidar a alçada](../alcada-na-confirmacao.md)** · [Localizar a regra de aprovação e seus testes](../alcada-na-confirmacao.md#codigo) · [Conferir o trecho original da rodada de 30/12](../testes-de-acesso/rodada-03.txt#L3-L47)

<a id="extrato-do-flask-local--20122026"></a>

## Extrato do Flask local · 30/12/2026

Sessões e aparelhos simulados. Cada trecho vem da mesma rodada local, em UTC−03:00.

<a id="a01"></a>

<a id="representante-confirma-o-pedido-com-alçada-vigente--a01"></a>

### Representante com alçada aprova o pedido

**Com a alçada vigente, o que a confirmação libera para o operador?**

A confirmação libera a verificação do operador. Os aparelhos continuam como estavam.

[Conferir o estado do pedido após a confirmação, em Python](../testes-de-acesso/teste_aprovacao.py#L80-L100) · [Conferir a saída original](../testes-de-acesso/rodada-03.txt#L3-L11)

```text
[Representante com alcada aprova o pedido] python teste_aprovacao.py --caso permitida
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

<a id="representante-perde-a-alçada-com-o-pedido-aberto--a02"></a>

### Representante perde a alçada antes de confirmar

**Se o representante perder a alçada com a tela aberta, ainda consegue aprovar?**

O teste retira a alçada entre a abertura e a confirmação. A leitura anterior do pedido não basta para aprová-lo.

[Localizar a retirada da alçada antes da confirmação, em Python](../testes-de-acesso/teste_aprovacao.py#L91-L108) · [Conferir a saída original](../testes-de-acesso/rodada-03.txt#L13-L22)

```text
[Representante perde a alcada antes de confirmar] python teste_aprovacao.py --caso perda-alcada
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

<a id="representante-de-outra-empresa-tenta-aprovar-o-pedido--a03"></a>

### Representante de outra empresa tenta aprovar

**Um representante de outra empresa pode conhecer ou confirmar este pedido?**

Sem vínculo com a empresa do pedido, o representante não recebe seus dados nem consegue aprová-lo.

[Conferir a proteção do pedido na abertura e na confirmação, em Python](../testes-de-acesso/teste_aprovacao.py#L80-L108) · [Conferir a saída original](../testes-de-acesso/rodada-03.txt#L24-L31)

```text
[Representante de outra empresa tenta aprovar] python teste_aprovacao.py --caso outra-empresa
Abertura de REC-001: 403 FORBIDDEN
Decisao interna: sem_vinculo_na_empresa
Confirmacao: 403 FORBIDDEN
Estado do pedido: pendente
Celular novo: pendente
Celular antigo: autorizado
PASSOU - estados dos aparelhos preservados.
```

<a id="a04"></a>

<a id="outro-representante-assume-o-pedido-pendente--a04"></a>

### Outro representante assume o pedido

**Se outro representante assumir, a quem o servidor atribui a aprovação?**

Após a primeira recusa, outra sessão confirma a mesma solicitação. O registro identifica o segundo representante como aprovador.

[Conferir o aprovador registrado na segunda sessão, em Python](../testes-de-acesso/teste_aprovacao.py#L116-L131) · [Conferir a saída original](../testes-de-acesso/rodada-03.txt#L33-L47)

```text
[Outro representante assume o pedido] python teste_aprovacao.py --caso segundo-representante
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

[Repetir estes cenários no Flask local](../testes-de-acesso/README.md#como-reproduzir) · Use os nomes curtos `aprovacao alcada-retirada outra-empresa outro-representante` depois de `reproduzir.py`.

[Comparar as 12 previsões com as respostas](../testes-de-acesso/README.md) · [Investigar outra causa da recusa](../README.md) · [Voltar à jornada do operador](../../README.md)

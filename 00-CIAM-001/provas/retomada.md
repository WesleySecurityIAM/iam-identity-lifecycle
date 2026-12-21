# V01–V03 · Recuperação e uso único

Em V01, a aprovação foi seguida de uma falha de verificação. Em V02, só a leitura no celular novo concluiu a recuperação. V03 mostra por que a aprovação é específica de cada pedido.

**[Como interpretar a decisão do servidor](../04-engenharia-iam-ciam/recuperacao-e-uso-unico.md)** · [Código da regra e dos testes](../04-engenharia-iam-ciam/recuperacao-e-uso-unico.md#codigo) · [Fonte da rodada](../recuperacao-pj/rodada-02.txt#L87-L113)

## Extrato do Flask local · 20/12/2026

Sessões e aparelhos simulados. Cada trecho vem da mesma rodada local, em UTC−03:00.

<a id="v01"></a>

### Verificação de identidade falha após a aprovação · V01

Apesar da aprovação, a verificação falhou. O novo aparelho continuou pendente e o antigo manteve a leitura.

[Ver o teste em Python](../recuperacao-pj/teste_verificacao.py#L93-L116) · [Localizar na rodada completa](../recuperacao-pj/rodada-02.txt#L87-L94)

```text
[V01] python teste_verificacao.py --resultado falha
Aprovacao do representante: 200 OK
Estado antes da leitura: aprovado_aguardando_verificacao
Verificacao simulada: 403 FORBIDDEN
Estado do pedido: aprovado_aguardando_verificacao
Celular novo: pendente | leitura 403 FORBIDDEN
Celular antigo: autorizado | leitura 200 OK
PASSOU - decisao de acesso coerente com a verificacao.
```

<a id="v02"></a>

### Operador abre o relatório e tenta reutilizar o pedido · V02

A primeira leitura autorizada no novo celular consome o pedido. O teste repete a verificação e confere a preservação do horário e dos aparelhos.

[Ver o teste em Python](../recuperacao-pj/teste_verificacao.py#L104-L129) · [Localizar na rodada completa](../recuperacao-pj/rodada-02.txt#L96-L106)

```text
[V02] python teste_verificacao.py --resultado sucesso --testar-consumo
Aprovacao do representante: 200 OK
Estado antes da leitura: aguardando_retomada
Verificacao simulada: 200 OK
Estado do pedido: consumido
Celular novo: autorizado | leitura 200 OK
Celular antigo: revogado | leitura 403 FORBIDDEN
Estado depois da leitura: consumido
PASSOU - decisao de acesso coerente com a verificacao.
Segunda tentativa na REC-001: 409 CONFLICT
PASSOU - pedido consumido, sem nova troca de aparelho.
```

<a id="v03"></a>

### Operador tenta verificar um segundo pedido sem nova aprovação · V03

A aprovação da REC-001 não libera a REC-002. O teste mantém o resultado da verificação e só muda a aprovação do segundo pedido.

[Ver o teste em Python](../recuperacao-pj/teste_aprovacao_por_pedido.py#L42-L71) · [Localizar na rodada completa](../recuperacao-pj/rodada-02.txt#L108-L113)

```text
[V03] python teste_aprovacao_por_pedido.py
Aprovacao da REC-001: 200 OK
REC-002 sem aprovacao propria: 409 CONFLICT | leitura 403 FORBIDDEN
Estado da REC-002: pendente
REC-002 com aprovacao propria: 200 OK | leitura 200 OK
PASSOU - cada pedido teve sua propria aprovacao.
```

[Reproduzir apenas este grupo](../recuperacao-pj/README.md#como-reproduzir) · Use os identificadores `V01 V02 V03` após `reproduzir.py`.

[Matriz completa](../recuperacao-pj/README.md) · [Engenharia](../04-engenharia-iam-ciam/README.md) · [CIAM-001](../README.md)

# V01–V03 · Recuperação e uso único

Em V01, a aprovação foi seguida de uma falha de verificação. Em V02, só a leitura no celular novo concluiu a recuperação. V03 mostra por que a aprovação é específica de cada pedido.

**[Objetivo, regra e interpretação do teste](../04-engenharia-iam-ciam/recuperacao-e-uso-unico.md)** · [Fonte da rodada](../recuperacao-pj/rodada-02.txt#L87-L113)

## Extrato do Flask local · 20/12/2026

Sessões e dados simulados. Os horários da rodada usam UTC−03:00.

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

```text
[V03] python teste_aprovacao_por_pedido.py
Aprovacao da REC-001: 200 OK
REC-002 sem aprovacao propria: 409 CONFLICT | leitura 403 FORBIDDEN
Estado da REC-002: pendente
REC-002 com aprovacao propria: 200 OK | leitura 200 OK
PASSOU - cada pedido teve sua propria aprovacao.
```

[Preparar o ambiente](../recuperacao-pj/README.md#como-reproduzir) e executar `python reproduzir.py V01 V02 V03`.

[Engenharia](../04-engenharia-iam-ciam/README.md) · [CIAM-001](../README.md)

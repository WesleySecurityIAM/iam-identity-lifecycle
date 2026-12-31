# Recuperação e uso único

<a id="v01v03--recuperação-e-uso-único"></a>

A aprovação já aparece na tela, mas o operador ainda precisa abrir o relatório. Acompanhe os estados do pedido para decidir quando exibir sucesso. Depois confira se uma nova tentativa ou um segundo pedido consegue aproveitar a mesma aprovação.

**[Interpretar o encerramento e o uso único](../recuperacao-e-uso-unico.md)** · [Ver como o servidor confere pedido, operador e aparelho](../recuperacao-e-uso-unico.md#codigo) · [Conferir o trecho original da rodada de 30/12](../testes-de-acesso/rodada-03.txt#L87-L112)

<a id="extrato-do-flask-local--20122026"></a>

## Extrato do Flask local · 30/12/2026

Sessões e aparelhos simulados. Cada trecho vem da mesma rodada local, em UTC−03:00.

<a id="v01"></a>

<a id="verificação-de-identidade-falha-após-a-aprovação--v01"></a>

### A verificação de identidade falha

**Se a verificação falhar, quais aparelhos permanecem com acesso?**

Apesar da aprovação, a verificação falhou. O novo aparelho continuou pendente e o antigo manteve a leitura.

[Ver como o teste compara os aparelhos após a falha, em Python](../testes-de-acesso/teste_verificacao.py#L93-L116) · [Conferir a saída original](../testes-de-acesso/rodada-03.txt#L87-L94)

```text
[A verificacao de identidade falha] python teste_verificacao.py --resultado falha
Aprovacao do representante: 200 OK
Verificacao simulada: 403 FORBIDDEN
Estado antes da leitura: aprovado_aguardando_verificacao
Celular novo: pendente | leitura 403 FORBIDDEN
Celular antigo: autorizado | leitura 200 OK
Estado depois da leitura: aprovado_aguardando_verificacao
PASSOU - decisao de acesso coerente com a verificacao.
```

<a id="v02"></a>

<a id="operador-abre-o-relatório-e-tenta-reutilizar-o-pedido--v02"></a>

### O mesmo pedido é usado de novo

**Qual evento encerra a recuperação e o que acontece quando o pedido é repetido?**

A primeira leitura autorizada no novo celular consome o pedido. O teste repete a verificação e confere a preservação do horário e dos aparelhos.

[Conferir a primeira leitura e a proteção contra repetição, em Python](../testes-de-acesso/teste_verificacao.py#L104-L129) · [Conferir a saída original](../testes-de-acesso/rodada-03.txt#L96-L105)

```text
[O mesmo pedido e usado de novo] python teste_verificacao.py --resultado sucesso --testar-consumo
Aprovacao do representante: 200 OK
Verificacao simulada: 200 OK
Estado antes da leitura: aguardando_retomada
Celular novo: autorizado | leitura 200 OK
Celular antigo: revogado | leitura 403 FORBIDDEN
Estado depois da leitura: consumido
PASSOU - decisao de acesso coerente com a verificacao.
Segunda tentativa na REC-001: 409 CONFLICT
PASSOU - pedido consumido, sem nova troca de aparelho.
```

<a id="v03"></a>

<a id="operador-tenta-verificar-um-segundo-pedido-sem-nova-aprovação--v03"></a>

### Um segundo pedido tenta usar a aprovação do primeiro

**A autorização de um pedido vale para outro pedido do mesmo operador?**

A aprovação da REC-001 não libera a REC-002. O teste mantém o resultado da verificação e só muda a aprovação do segundo pedido.

[Comparar a REC-002 antes e depois da própria aprovação, em Python](../testes-de-acesso/teste_aprovacao_por_pedido.py#L42-L71) · [Conferir a saída original](../testes-de-acesso/rodada-03.txt#L107-L112)

```text
[Um segundo pedido tenta usar a aprovacao do primeiro] python teste_aprovacao_por_pedido.py
Aprovacao da REC-001: 200 OK
REC-002 sem aprovacao propria: 409 CONFLICT | leitura 403 FORBIDDEN
Estado da REC-002: pendente
REC-002 com aprovacao propria: 200 OK | leitura 200 OK
PASSOU - cada pedido teve sua propria aprovacao.
```

**Alcance desta prova.** Os testes comparam requisições em sequência e verificação simulada. A concorrência entre pedidos e um desafio real de autenticação ficam fora da prova.

[Repetir estes cenários no Flask local](../testes-de-acesso/README.md#como-reproduzir) · Use os nomes curtos `verificacao-falha pedido-repetido segundo-pedido` depois de `reproduzir.py`.

[Comparar as 12 previsões com as respostas](../testes-de-acesso/README.md) · [Investigar outra causa da recusa](../README.md) · [Voltar à jornada do operador](../../README.md)

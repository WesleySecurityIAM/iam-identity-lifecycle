# V01–V03 · Recuperação e uso único

A aprovação já aparece na tela, mas o operador ainda precisa abrir o relatório. Acompanhe os estados do pedido para decidir quando exibir sucesso. Depois confira se uma nova tentativa ou um segundo pedido consegue aproveitar a mesma aprovação.

**[Interpretar o encerramento e o uso único](../04-engenharia-iam-ciam/recuperacao-e-uso-unico.md)** · [Ver como o servidor confere pedido, operador e aparelho](../04-engenharia-iam-ciam/recuperacao-e-uso-unico.md#codigo) · [Conferir o trecho original da rodada de 20/12](../recuperacao-pj/rodada-02.txt#L87-L113)

## Extrato do Flask local · 20/12/2026

Sessões e aparelhos simulados. Cada trecho vem da mesma rodada local, em UTC−03:00.

<a id="v01"></a>

### Verificação de identidade falha após a aprovação · V01

**Se a verificação falhar, quais aparelhos permanecem com acesso?**

Apesar da aprovação, a verificação falhou. O novo aparelho continuou pendente e o antigo manteve a leitura.

[V01 em Python · Ver como o teste compara os aparelhos após a falha](../recuperacao-pj/teste_verificacao.py#L93-L116) · [Conferir a saída original de V01](../recuperacao-pj/rodada-02.txt#L87-L94)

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

**Qual evento encerra a recuperação e o que acontece quando o pedido é repetido?**

A primeira leitura autorizada no novo celular consome o pedido. O teste repete a verificação e confere a preservação do horário e dos aparelhos.

[V02 em Python · Conferir a primeira leitura e a proteção contra repetição](../recuperacao-pj/teste_verificacao.py#L104-L129) · [Conferir a saída original de V02](../recuperacao-pj/rodada-02.txt#L96-L106)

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

**Ordem das linhas.** Nas saídas de V01 e V02 desta rodada, o estado antes da leitura aparece antes da verificação. Em V02, `Estado do pedido: consumido` aparece antes das leituras, embora o pedido só seja consumido na leitura do celular novo. Desde 21/12, o executor imprime a verificação, o estado antes da leitura, as duas leituras e o estado depois da leitura, nessa ordem. [Ver a rodada mais recente no GitHub Actions](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/actions/workflows/matriz-ciam-001.yml)

<a id="v03"></a>

### Operador tenta verificar um segundo pedido sem nova aprovação · V03

**A autorização de um pedido vale para outro pedido do mesmo operador?**

A aprovação da REC-001 não libera a REC-002. O teste mantém o resultado da verificação e só muda a aprovação do segundo pedido.

[V03 em Python · Comparar a REC-002 antes e depois da própria aprovação](../recuperacao-pj/teste_aprovacao_por_pedido.py#L42-L71) · [Conferir a saída original de V03](../recuperacao-pj/rodada-02.txt#L108-L113)

```text
[V03] python teste_aprovacao_por_pedido.py
Aprovacao da REC-001: 200 OK
REC-002 sem aprovacao propria: 409 CONFLICT | leitura 403 FORBIDDEN
Estado da REC-002: pendente
REC-002 com aprovacao propria: 200 OK | leitura 200 OK
PASSOU - cada pedido teve sua propria aprovacao.
```

**Alcance desta prova.** Os testes comparam requisições em sequência e verificação simulada. A concorrência entre pedidos e um desafio real de autenticação ficam fora da prova.

[Repetir estes cenários no Flask local](../recuperacao-pj/README.md#como-reproduzir) · Use os identificadores `V01 V02 V03` após `reproduzir.py`.

[Comparar as 12 previsões com as respostas](../recuperacao-pj/README.md) · [Investigar outra causa da recusa](../04-engenharia-iam-ciam/README.md) · [Voltar à jornada do operador](../README.md)

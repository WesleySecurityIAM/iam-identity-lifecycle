# Quando a recuperação termina e a aprovação deixa de valer?

A empresa liberou a próxima etapa e o operador voltou ao celular. **O que a tela precisa confirmar antes de anunciar sucesso?** A prova acompanha o estado do pedido, os dois aparelhos e a leitura. Depois tenta repetir a operação e usar outro pedido para verificar se cada aprovação vale apenas no contexto correto.

**A aprovação permite verificar a identidade. O laboratório só conta a retomada quando o operador consegue abrir o relatório no celular novo.** Essa distinção evita exibir sucesso enquanto o acesso continua bloqueado.

<a id="codigo"></a>
<a id="verificacao"></a>

## V01 e V02 · Mesmo pedido inicial, verificações diferentes

Nas duas execuções locais, o representante aprova a REC-001 antes da verificação. O [servidor consulta um resultado simulado](../recuperacao-pj/teste_verificacao.py#L24-L43) vinculado ao pedido, ao operador e ao aparelho. A previsão é preservar os dois aparelhos em caso de falha e inverter as permissões em caso de sucesso.

| Etapa observada | [V01 · Falha](../recuperacao-pj/rodada-02.txt#L87-L94) | [V02 · Sucesso](../recuperacao-pj/rodada-02.txt#L96-L106) |
|---|---|---|
| Aprovação | `200` | `200` |
| Verificação | `403` | `200` |
| Antes da leitura | Aguarda verificação | Aguarda retomada |
| Celular novo | Pendente · `403` | Autorizado · `200` com relatório A |
| Celular antigo | Autorizado · `200` | Revogado · `403` |
| Pedido ao final | Aguarda verificação | Consumido |

**Por que outro `200` não basta?** Depois da resposta, o [Flask registra a retomada](../recuperacao-pj/teste_verificacao.py#L46-L59) apenas para um `GET` de leitura bem-sucedido com o pedido em espera na sessão e correspondência de operador, aparelho e relatório.

<details>
<summary>Código de V01 e V02 · resultado da verificação e primeira leitura</summary>

[Como o teste simula o resultado e confere a preservação dos aparelhos na falha](../recuperacao-pj/teste_verificacao.py#L93-L102)

```python
sucesso = resultado == "sucesso"
if sucesso:
    VERIFICACOES_SIMULADAS.add(chave)
resposta = cliente_novo.post(f"/recuperacoes/{pedido_id}/verificacao")
estado_esperado = "aguardando_retomada" if sucesso else "aprovado_aguardando_verificacao"
conferir(resposta.status_code == (200 if sucesso else 403), "Resultado de verificacao inesperado.")
conferir(pedido["estado"] == estado_esperado, "Estado do pedido incorreto.")
print(f'Verificacao simulada: {resposta.status}\nEstado antes da leitura: {pedido["estado"]}')
if not sucesso:
    conferir(APARELHOS == anteriores, "Uma verificacao sem sucesso alterou os aparelhos.")
```

[Como a rota altera os aparelhos após a verificação favorável](../recuperacao-pj/teste_verificacao.py#L39-L43)

```python
# Transicao logica em memoria no teste. A persistencia transacional fica fora deste recorte.
APARELHOS.update({novo: "autorizado", antigo: "revogado"})
pedido["estado"] = "aguardando_retomada"
session["recuperacao_id"] = pedido_id
return jsonify(pedido=pedido_id, estado=pedido["estado"])
```

[Critérios para concluir o pedido após a leitura](../recuperacao-pj/teste_verificacao.py#L49-L59)

```python
if request.method != "GET" or request.endpoint != "ler_relatorio" or resposta.status_code != 200:
    return resposta
pedido = PEDIDOS.get(session.get("recuperacao_id"))
if (pedido is not None
        and pedido["estado"] == "aguardando_retomada"
        and (request.view_args or {}).get("relatorio_id") == pedido["relatorio"]
        and session.get("operador_id") == pedido["operador"]
        and session.get("aparelho_id") == pedido["aparelho"]):
    pedido.update(estado="consumido", concluido_em=datetime.now(timezone.utc))
    session.pop("recuperacao_id", None)
return resposta
```

</details>

## Dois testes de uso indevido

- **Repetir o pedido consumido · V02.** O [segundo envio da verificação](../recuperacao-pj/teste_verificacao.py#L121-L129) recebeu `409`. O teste exige que o horário de conclusão e os aparelhos permaneçam iguais.
- **Usar a aprovação em outro pedido · V03.** A REC-001 já estava aprovada. Para a REC-002, o teste [mantém a sessão e a verificação favorável](../recuperacao-pj/teste_aprovacao_por_pedido.py#L42-L71). Sem aprovação própria, [verificação e leitura retornaram `409` e `403`](../recuperacao-pj/rodada-02.txt#L108-L113). Após aprovar a REC-002, ambas retornaram `200` e a REC-001 permaneceu intacta.

<details>
<summary>Código de V02 e V03 · repetição e independência dos pedidos</summary>

[Por que o teste exige mais do que o status 409](../recuperacao-pj/teste_verificacao.py#L121-L129)

```python
if testar_consumo:
    estado_dos_aparelhos = APARELHOS.copy()
    conclusao = pedido["concluido_em"]
    repeticao = cliente_novo.post(f"/recuperacoes/{pedido_id}/verificacao")
    conferir(repeticao.status_code == 409, "A solicitação consumida deveria ser recusada.")
    conferir(pedido["estado"] == "consumido" and pedido["concluido_em"] == conclusao
             and APARELHOS == estado_dos_aparelhos, "A repeticao alterou a conclusao ou os aparelhos.")
    print(f"Segunda tentativa na REC-001: {repeticao.status}")
    print("PASSOU - pedido consumido, sem nova troca de aparelho.")
```

[Verificação da REC-002 sem aprovação própria](../recuperacao-pj/teste_aprovacao_por_pedido.py#L49-L56)

```python
primeira = cliente_rec002.post("/recuperacoes/REC-002/verificacao")
leitura_negada = cliente_rec002.get(caminho_relatorio)
conferir(primeira.status_code == 409 and primeira.get_json() == {"resultado": "Pedido indisponivel"},
         "A REC-002 pendente deveria ser recusada.")
conferir(leitura_negada.status_code == 403 and leitura_negada.get_data(as_text=True) == "Leitura negada.",
         "O aparelho da REC-002 pendente nao deveria receber o relatorio.")
conferir(APARELHOS == estados_antes and all(PEDIDOS[k] == v for k, v in pedidos_antes.items()),
         "O teste recusado alterou os pedidos ou os aparelhos.")
```

[Reteste após aprovar a REC-002 e conferência da REC-001](../recuperacao-pj/teste_aprovacao_por_pedido.py#L60-L70)

```python
aprovacao_dois = representante.post("/recuperacoes/REC-002/aprovacao")
conferir(aprovacao_dois.status_code == 200, "A aprovacao propria da REC-002 deveria passar.")
segunda = cliente_rec002.post("/recuperacoes/REC-002/verificacao")
leitura_permitida = cliente_rec002.get(caminho_relatorio)
conferir(segunda.status_code == 200 and leitura_permitida.status_code == 200
         and leitura_permitida.get_data(as_text=True) == "Relatorio A - Empresa A",
         "A REC-002 com aprovacao propria deveria liberar a leitura.")
conferir(PEDIDOS["REC-001"] == pedidos_antes["REC-001"]
         and APARELHOS[operador, empresa, aparelho_um] == "pendente",
         "A conclusao da REC-002 alterou a REC-001 ou seu aparelho.")
conferir(PEDIDOS["REC-002"]["estado"] == "consumido", "A REC-002 deveria ficar consumida.")
```

</details>

**Limite.** A sequência em memória não comprova MFA real nem uso único sob requisições simultâneas. V01 não testa uma segunda verificação bem-sucedida após a falha.

[Reproduzir V01 a V03](../recuperacao-pj/README.md#como-reproduzir) · [Extrato dos pedidos](../provas/retomada.md) · [Ver a contagem em Produto](../02-dados-e-desempenho/aprovacoes-sem-retomada.md#calculo) · [Investigar outras causas da recusa](README.md)

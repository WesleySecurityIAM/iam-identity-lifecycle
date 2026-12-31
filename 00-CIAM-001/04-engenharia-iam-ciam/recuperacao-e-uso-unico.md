# Quando o pedido pode ser encerrado?

[Base técnica](../../README.md#autorizacao-e-dispositivos) · **Segurança da recuperação**

**Quando o operador abre o relatório no celular novo, depois de verificar a identidade.** A aprovação só permite a verificação. Depois da primeira leitura, o pedido fica consumido, e tentar usá-lo de novo retorna `409`.

**Para o cliente,** isso evita a tela de sucesso enquanto o acesso continua bloqueado. **Para a empresa,** evita que uma aprovação antiga libere outra troca.

**Prefere começar pela técnica?** Veja no código: [Qual regra encerra o pedido?](testes-de-acesso/teste_verificacao.py#L46-L59)

<a id="codigo"></a>
<a id="verificacao"></a>

<a id="v01-e-v02--a-verificação-falha-ou-passa"></a>

## A verificação falha ou passa

Nas duas execuções locais, o representante aprova a REC-001 antes da verificação. O [servidor consulta um resultado simulado](testes-de-acesso/teste_verificacao.py#L24-L43), ligado ao pedido, ao operador e ao aparelho. Se a verificação falha, nada muda nos aparelhos. Se passa, a permissão troca de celular.

| Etapa observada | [Verificação que falha](testes-de-acesso/rodada-03.txt#L87-L94) | [Verificação que passa](testes-de-acesso/rodada-03.txt#L96-L105) |
|---|---|---|
| Aprovação | `200` | `200` |
| Verificação | `403` | `200` |
| Antes da leitura | Aguarda verificação | Aguarda retomada |
| Celular novo | Pendente · `403` | Autorizado · `200` com relatório A |
| Celular antigo | Autorizado · `200` | Revogado · `403` |
| Pedido ao final | Aguarda verificação | Consumido |

**Por que outro `200` não basta?** Depois da resposta, o Flask registra a retomada apenas para um `GET` de leitura bem-sucedido com o pedido em espera na sessão e correspondência de operador, aparelho e relatório.

<details>
<summary>Código dos dois testes · resultado da verificação e primeira leitura</summary>

[Como o teste simula o resultado e confere a preservação dos aparelhos na falha](testes-de-acesso/teste_verificacao.py#L93-L102)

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

[Como a rota altera os aparelhos após a verificação favorável](testes-de-acesso/teste_verificacao.py#L39-L43)

```python
# Transicao logica em memoria no teste. A persistencia transacional fica fora deste recorte.
APARELHOS.update({novo: "autorizado", antigo: "revogado"})
pedido["estado"] = "aguardando_retomada"
session["recuperacao_id"] = pedido_id
return jsonify(pedido=pedido_id, estado=pedido["estado"])
```

[Critérios para concluir o pedido após a leitura](testes-de-acesso/teste_verificacao.py#L49-L59)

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

<a id="dois-testes-de-uso-indevido"></a>

## Uma aprovação serve para um pedido só

- **O mesmo pedido é usado de novo.** O [segundo envio da verificação](testes-de-acesso/teste_verificacao.py#L121-L129) recebeu `409`. O teste exige que o horário de conclusão e os aparelhos permaneçam iguais.
- **Um segundo pedido tenta usar a aprovação do primeiro.** A REC-001 já estava aprovada. Para a REC-002, o teste [mantém a sessão e a verificação favorável](testes-de-acesso/teste_aprovacao_por_pedido.py#L42-L71). Sem aprovação própria, [verificação e leitura retornaram `409` e `403`](testes-de-acesso/rodada-03.txt#L107-L112). Após aprovar a REC-002, ambas retornaram `200` e a REC-001 permaneceu intacta.

<details>
<summary>Código destes dois testes · repetição e independência dos pedidos</summary>

[Por que o teste exige mais do que o status 409](testes-de-acesso/teste_verificacao.py#L121-L129)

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

[Verificação da REC-002 sem aprovação própria](testes-de-acesso/teste_aprovacao_por_pedido.py#L49-L56)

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

[Reteste após aprovar a REC-002 e conferência da REC-001](testes-de-acesso/teste_aprovacao_por_pedido.py#L60-L70)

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

**Limite.** A sequência em memória não comprova MFA real nem uso único sob requisições simultâneas. O teste da falha não inclui uma segunda verificação bem-sucedida.

**Continue:** [como Produto conta a retomada](../02-dados-e-desempenho/aprovacoes-sem-retomada.md#calculo) · [reproduzir os três testes](testes-de-acesso/README.md#como-reproduzir) · [extrato dos pedidos](registros-dos-testes/retomada.md) · [outras causas de recusa](README.md)

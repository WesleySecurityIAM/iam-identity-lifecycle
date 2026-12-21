# Quem pode aprovar a recuperação em nome da empresa?

O representante abriu o pedido no computador e a empresa retirou sua permissão antes do clique em aprovar. **O operador deve seguir para a verificação ou aguardar outra pessoa?** A prova compara o que o servidor permite na abertura e na confirmação, incluindo quem fica registrado como aprovador.

**Abrir a solicitação não reserva o direito de aprová-la.** Alçada é a permissão para confirmar uma operação pela empresa. Se ela for retirada com a tela aberta, o operador deve continuar aguardando um representante habilitado.

<a id="codigo"></a>

## A01 e A02 · A permissão mudou entre a abertura e a confirmação

No Flask local, os dois testes começam com o mesmo representante, empresa e pedido REC-001. A abertura (`GET`) identifica o operador, o aparelho e o efeito da aprovação. Só em A02 o teste [retira a alçada antes de confirmar](../recuperacao-pj/teste_aprovacao.py#L80-L106).

| Registro | Resultado esperado | Resultado observado |
|---|---|---|
| [A01 · Alçada mantida](../recuperacao-pj/rodada-02.txt#L41-L49) | Aprovar e aguardar a verificação. | `GET 200` e `POST 200`. Pedido aprovado. |
| [A02 · Alçada retirada](../recuperacao-pj/rodada-02.txt#L51-L60) | Recusar e manter o pedido pendente. | `GET 200` e `POST 403`. Pedido pendente, sem aprovador. |

**Como identificar a causa.** Em A02, o motivo interno foi `sem_alcada_vigente`. A [rota de confirmação](../recuperacao-pj/teste_aprovacao.py#L19-L51) obtém a empresa do pedido e revalida o vínculo e a alçada para a operação antes de gravar a decisão. Isso aplica a [verificação no momento da execução descrita pela OWASP, seção 2.8](https://cheatsheetseries.owasp.org/cheatsheets/Transaction_Authorization_Cheat_Sheet.html). Em ambos os testes o aparelho novo continuou pendente e o antigo autorizado.

<details>
<summary>Código de A01 e A02 · alçada vigente na confirmação</summary>

[Regra aplicada na abertura e novamente na confirmação](../recuperacao-pj/teste_aprovacao.py#L27-L32)

```python
empresa = pedido["empresa"]
if ((representante, empresa) not in VINCULOS_REPRESENTANTES
        or (representante, empresa, pedido["operacao"]) not in ALCADAS):
    g.motivo = ("sem_vinculo_na_empresa" if (representante, empresa) not in VINCULOS_REPRESENTANTES
                else "sem_alcada_vigente")
    return jsonify(resultado="Aprovacao negada"), 403
```

[Como o teste altera a alçada e compara a resposta com o resultado previsto](../recuperacao-pj/teste_aprovacao.py#L91-L100)

```python
if caso in ("perda-alcada", "segundo-representante"):
    ALCADAS.remove(alcada)
try:
    resposta = cliente.post(caminho)
    esperado = 200 if caso == "permitida" else 403
    conferir(resposta.status_code == esperado, f"Era esperado HTTP {esperado}.")
    conferir(APARELHOS == aparelhos_antes, "A confirmacao alterou um aparelho.")
    if caso == "permitida":
        conferir(pedido["estado"] == "aprovado_aguardando_verificacao", "Estado incorreto.")
        conferir(pedido["aprovado_por"] == representante, "Aprovador incorreto.")
```

</details>

## Outra empresa e troca de representante

- [A03 · Representante de B tenta aprovar por A](../recuperacao-pj/rodada-02.txt#L62-L69). A abertura e a confirmação retornaram `403`. O motivo foi `sem_vinculo_na_empresa`. O teste confere que a abertura oculta os dados do pedido.
- [A04 · Outro representante assume](../recuperacao-pj/rodada-02.txt#L71-L85). Após a recusa, outra sessão confirmou a mesma solicitação. O [teste de autoria](../recuperacao-pj/teste_aprovacao.py#L116-L131) exige `representante-a2` como aprovador e preserva os aparelhos.

<details>
<summary>Código de A03 e A04 · recusa sem dados e autoria da aprovação</summary>

[Como o teste protege a abertura contra outra empresa](../recuperacao-pj/teste_aprovacao.py#L82-L84)

```python
if caso == "outra-empresa":
    conferir(tela.status_code == 403 and tela.get_json() == {"resultado": "Aprovacao negada"},
             "A abertura deveria negar acesso sem mostrar dados do pedido.")
```

[Como o teste separa falta de vínculo de perda de alçada na confirmação](../recuperacao-pj/teste_aprovacao.py#L102-L108)

```python
motivo = "sem_vinculo_na_empresa" if caso == "outra-empresa" else "sem_alcada_vigente"
conferir(g.get("motivo") == motivo, "Motivo da negativa incorreto.")
print(f"Decisao interna: {g.motivo}")
conferir(pedido["estado"] == "pendente" and "aprovado_por" not in pedido,
         "A negativa modificou a aprovacao.")
conferir(resposta.get_json() == {"resultado": "Aprovacao negada"},
         "A negativa retornou dados alem da mensagem generica.")
```

[Como o teste identifica quem aprovou na segunda sessão](../recuperacao-pj/teste_aprovacao.py#L122-L129)

```python
segunda_confirmacao = segundo.post(caminho)
print(f"Abertura pelo segundo representante: {segunda_abertura.status}")
print(f"Confirmacao pelo segundo representante: {segunda_confirmacao.status}")
conferir(segunda_confirmacao.status_code == 200
         and pedido["estado"] == "aprovado_aguardando_verificacao"
         and pedido.get("aprovado_por") == "representante-a2",
         "O segundo representante deveria aprovar a mesma REC-001.")
conferir(APARELHOS == aparelhos_antes, "A segunda confirmacao alterou um aparelho.")
```

</details>

**Limite.** Alçada simples em memória. A04 testa a substituição de um representante, sem exigir duas assinaturas.

[Reproduzir A01 a A04](../recuperacao-pj/README.md#como-reproduzir) · [Extrato das quatro decisões](../provas/alcada.md) · [Voltar à matriz](../recuperacao-pj/README.md#aprovação-pelo-representante) · [Investigar outras causas da recusa](README.md)

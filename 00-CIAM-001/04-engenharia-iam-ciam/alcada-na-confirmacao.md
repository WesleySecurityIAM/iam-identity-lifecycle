# Quem pode aprovar o pedido?

[Base técnica](../../README.md#autorizacao-e-dispositivos) · **Autorização**

**Só quem tem a alçada no momento de confirmar.** Alçada é a permissão para aprovar uma operação pela empresa. No teste, o representante abriu o pedido com permissão e a perdeu antes do clique. O servidor respondeu `403`, e o pedido continuou pendente.

**Para o cliente,** isso significa que o operador continua aguardando um representante habilitado. Abrir a solicitação não reserva o direito de aprová-la.

**Prefere começar pela técnica?** Veja no código: [Qual regra decide quem pode aprovar?](testes-de-acesso/teste_aprovacao.py#L19-L51)

<a id="codigo"></a>

<a id="a01-e-a02--a-permissão-mudou-entre-abrir-e-confirmar"></a>

## A permissão mudou entre abrir e confirmar

Os dois testes rodam no Flask local, com o mesmo representante, empresa e pedido REC-001. A abertura (`GET`) mostra o operador, o aparelho e o efeito da aprovação. Só no segundo, o teste [retira a alçada antes de confirmar](testes-de-acesso/teste_aprovacao.py#L80-L106).

| Registro e resultado esperado | Resultado observado |
|---|---|
| [Representante com alçada aprova o pedido](testes-de-acesso/rodada-03.txt#L3-L11)<br>Esperado: aprovar e aguardar a verificação. | `GET 200` e `POST 200`. Pedido aprovado. |
| [Representante perde a alçada antes de confirmar](testes-de-acesso/rodada-03.txt#L13-L22)<br>Esperado: recusar e manter o pedido pendente. | `GET 200` e `POST 403`. Pedido pendente, sem aprovador. |

**Por que conferir duas vezes.** Entre abrir e confirmar, a permissão pode mudar. Essa brecha tem nome em segurança: **TOCTOU**, do inglês *time of check to time of use*, quando algo muda entre a conferência e o uso. A [OWASP, na seção 2.8](https://cheatsheetseries.owasp.org/cheatsheets/Transaction_Authorization_Cheat_Sheet.html#28-system-should-check-each-transaction-execution-and-make-sure-it-has-been-properly-authorized), pede uma conferência final no momento da execução.

**O que o servidor fez.** A rota de confirmação obtém a empresa do pedido e confere de novo o vínculo e a alçada antes de gravar a decisão. Com a alçada retirada, o motivo interno foi `sem_alcada_vigente`. Nos dois testes, o aparelho novo continuou pendente e o antigo, autorizado.

<details>
<summary>Código dos dois testes · alçada vigente na confirmação</summary>

[Regra aplicada na abertura e novamente na confirmação](testes-de-acesso/teste_aprovacao.py#L27-L32)

```python
empresa = pedido["empresa"]
if ((representante, empresa) not in VINCULOS_REPRESENTANTES
        or (representante, empresa, pedido["operacao"]) not in ALCADAS):
    g.motivo = ("sem_vinculo_na_empresa" if (representante, empresa) not in VINCULOS_REPRESENTANTES
                else "sem_alcada_vigente")
    return jsonify(resultado="Aprovacao negada"), 403
```

[Como o teste altera a alçada e compara a resposta com o resultado previsto](testes-de-acesso/teste_aprovacao.py#L91-L100)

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

- **[Representante de outra empresa tenta aprovar](testes-de-acesso/rodada-03.txt#L24-L31).** A abertura e a confirmação retornaram `403`. O motivo foi `sem_vinculo_na_empresa`. O teste confere que a abertura oculta os dados do pedido.
- **[Outro representante assume o pedido](testes-de-acesso/rodada-03.txt#L33-L47).** Após a recusa, outra sessão confirmou a mesma solicitação. O [teste de autoria](testes-de-acesso/teste_aprovacao.py#L116-L131) exige `representante-a2` como aprovador e preserva os aparelhos.

<details>
<summary>Código destes dois testes · recusa sem dados e autoria da aprovação</summary>

[Como o teste protege a abertura contra outra empresa](testes-de-acesso/teste_aprovacao.py#L82-L84)

```python
if caso == "outra-empresa":
    conferir(tela.status_code == 403 and tela.get_json() == {"resultado": "Aprovacao negada"},
             "A abertura deveria negar acesso sem mostrar dados do pedido.")
```

[Como o teste separa falta de vínculo de perda de alçada na confirmação](testes-de-acesso/teste_aprovacao.py#L102-L108)

```python
motivo = "sem_vinculo_na_empresa" if caso == "outra-empresa" else "sem_alcada_vigente"
conferir(g.get("motivo") == motivo, "Motivo da negativa incorreto.")
print(f"Decisao interna: {g.motivo}")
conferir(pedido["estado"] == "pendente" and "aprovado_por" not in pedido,
         "A negativa modificou a aprovacao.")
conferir(resposta.get_json() == {"resultado": "Aprovacao negada"},
         "A negativa retornou dados alem da mensagem generica.")
```

[Como o teste identifica quem aprovou na segunda sessão](testes-de-acesso/teste_aprovacao.py#L122-L129)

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

**Limite.** Alçada simples em memória. O último teste troca o representante, sem exigir duas assinaturas.

**Continue:** [qual celular pode abrir o relatório?](troca-de-aparelho.md) · [reproduzir os quatro testes](testes-de-acesso/README.md#como-reproduzir) · [extrato das quatro decisões](registros-dos-testes/alcada.md)

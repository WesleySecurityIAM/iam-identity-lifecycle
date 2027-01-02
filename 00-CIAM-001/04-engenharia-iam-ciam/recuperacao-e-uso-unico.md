# Quando o pedido pode ser encerrado?

Regras de IAM/CIAM · **Segurança da recuperação**

**Quando o relatório abre no celular novo.** Antes disso, o acesso continua bloqueado, e a tela não pode mostrar sucesso.

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="fim-do-pedido-celular.png">
    <img src="fim-do-pedido.png" width="760" alt="O pedido só termina quando o relatório abre. A empresa aprovou: ainda não acabou. A identidade foi confirmada: ainda não acabou. O relatório abriu no celular novo: o pedido termina aqui. Usar o mesmo pedido de novo? O servidor recusa.">
  </picture>
</p>

<a id="codigo"></a>
<a id="verificacao"></a>
<a id="v01-e-v02--a-verificação-falha-ou-passa"></a>
<a id="a-verificação-falha-ou-passa"></a>

## E se a confirmação de identidade falhar?

**Nada muda nos celulares.** Só quando ela passa, a permissão sai do antigo e vai para o novo.

- **[Se falha](testes-de-acesso/rodada-03.txt#L87-L94),** o novo não lê (`403`), o antigo continua lendo (`200`), e o pedido segue à espera.
- **[Se passa](testes-de-acesso/rodada-03.txt#L96-L103),** o novo lê (`200`), o antigo para de ler (`403`), e o pedido termina com a leitura.

<a id="dois-testes-de-uso-indevido"></a>
<a id="uma-aprovação-serve-para-um-pedido-só"></a>

## Uma aprovação serve para outro pedido?

**Não. Cada aprovação vale para um pedido só, e uma vez.** A OWASP também pede uma [autorização para cada operação](https://cheatsheetseries.owasp.org/cheatsheets/Transaction_Authorization_Cheat_Sheet.html#210-authorization-credentials-should-be-unique-for-every-operation).

- **Usar de novo o pedido que terminou.** [Foi recusado](testes-de-acesso/rodada-03.txt#L104-L105), com `409`. Os celulares e a hora do fim ficaram iguais.
- **Usar a aprovação de outro pedido.** [Foi recusado](testes-de-acesso/rodada-03.txt#L107-L112) também. Depois de ganhar a própria aprovação, o segundo pedido funcionou, e o primeiro ficou como estava.

<a id="regra-do-fim"></a>

<details>
<summary><b>Para a equipe técnica: que código troca o celular e encerra o pedido?</b></summary>

<br>

**Parte 1 · O celular pode ser trocado?** Esta regra roda quando o operador termina a verificação. [A função inteira](testes-de-acesso/teste_verificacao.py#L14-L43) também confere se os dois celulares estão como deveriam antes da troca.

```python
# Propósito: trocar de celular só com o pedido aprovado e a identidade confirmada.

if (operador, aparelho) != (                         # O operador ou o celular
        pedido["operador"], pedido["aparelho"]):     # não são os do pedido?
    return jsonify(                                  # Recusa e para aqui.
        resultado="Verificacao negada"), 403         # 403: não pode usar este pedido.

if (pedido["estado"]                                 # O pedido não está
        != "aprovado_aguardando_verificacao"         # à espera da verificação,
        or datetime.now(timezone.utc)                # ou o prazo dele
        >= pedido["expira_em"]):                     # já acabou?
    return jsonify(                                  # Recusa e para aqui.
        resultado="Pedido indisponivel"), 409        # 409: o pedido não está nessa etapa.

if ((pedido_id, operador, aparelho)                  # A identidade não foi confirmada
        not in VERIFICACOES_SIMULADAS):              # para este pedido e este celular?
    return jsonify(                                  # Recusa, e nada muda
        resultado="Verificacao nao concluida"), 403  # nos dois celulares.

APARELHOS.update({novo: "autorizado",                # Libera o celular novo
                  antigo: "revogado"})               # e bloqueia o antigo.
pedido["estado"] = "aguardando_retomada"             # Agora falta abrir o relatório.
```

**Parte 2 · O pedido terminou?** Esta regra roda depois de cada resposta do servidor. [A função inteira](testes-de-acesso/teste_verificacao.py#L46-L59) também limpa a sessão no fim.

```python
# Propósito: encerrar o pedido só quando o relatório dele abre no celular novo.

if (request.method != "GET"                            # Não foi uma leitura
        or request.endpoint != "ler_relatorio"         # do relatório
        or resposta.status_code != 200):               # que deu certo?
    return resposta                                    # Então o pedido não muda.

pedido = PEDIDOS.get(session.get("recuperacao_id"))    # Pega o pedido desta sessão.
if (pedido is not None                                 # Existe um pedido
        and pedido["estado"] == "aguardando_retomada"  # à espera desta leitura?
        and (request.view_args or {}).get(             # O relatório que abriu
            "relatorio_id") == pedido["relatorio"]     # é o do pedido?
        and session.get("operador_id")                 # Quem abriu
            == pedido["operador"]                      # é o operador do pedido?
        and session.get("aparelho_id")                 # E foi no celular
            == pedido["aparelho"]):                    # do pedido?
    pedido.update(                                     # Tudo certo:
        estado="consumido",                            # encerra o pedido
        concluido_em=datetime.now(timezone.utc))       # e anota a hora.
```

**Os testes:** [a verificação que falha e a que passa](testes-de-acesso/teste_verificacao.py#L62-L129) · [os dois pedidos](testes-de-acesso/teste_aprovacao_por_pedido.py#L35-L72)

**Limite.** A verificação é simulada e não comprova MFA real. Os pedidos ficam em memória e foram testados em sequência, sem requisições ao mesmo tempo. O teste da falha não tenta uma segunda verificação.

</details>

**Continue:** [o que o servidor confere antes de abrir o relatório?](regra-de-leitura.md) · [voltar ao portfólio](../../README.md#engenharia-ciam)

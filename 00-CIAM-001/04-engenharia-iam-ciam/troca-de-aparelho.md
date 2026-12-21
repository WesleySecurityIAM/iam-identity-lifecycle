# O celular antigo ainda consegue ler depois da troca?

O operador já tem o celular novo. O antigo continua com uma sessão aberta. **Como confirmar que a troca devolve o acesso no aparelho certo sem manter uma segunda via de leitura?** O teste repete a mesma consulta nas duas sessões, antes e depois da mudança.

**Em D01, o antigo perdeu a leitura mesmo com a sessão aberta. O novo recebeu o relatório depois da autorização.** Conferir os dois lados evita tratar a troca como concluída enquanto o aparelho anterior ainda pode consultar os dados da empresa.

<a id="codigo"></a>

## D01 · Mesmo operador em duas sessões

Dois clientes de teste do Flask representam celulares diferentes do operador A. A empresa, o relatório, a permissão e o vínculo permanecem iguais. O [teste altera os dois estados no cadastro](../recuperacao-pj/primeiro_teste.py#L128-L156) e repete a mesma leitura em cada sessão.

| Aparelho e expectativa | [Antes da troca](../recuperacao-pj/rodada-02.txt#L30-L34) | [Depois da troca](../recuperacao-pj/rodada-02.txt#L35-L39) |
|---|---|---|
| Novo · ler só quando autorizado | Pendente · `403` | Autorizado · `200` |
| Antigo · perder a leitura | Autorizado · `200` | Revogado · `403` |

**Por que a recusa indica o aparelho?** O servidor [consulta o estado pela combinação de operador, empresa e aparelho](../recuperacao-pj/primeiro_teste.py#L35-L47). As duas negativas tiveram o motivo interno `aparelho_sem_autorizacao`. O [teste compara o corpo exato](../recuperacao-pj/primeiro_teste.py#L159-L166) com `Leitura negada.` e verifica que o cookie antigo permaneceu igual. Uma sessão ausente daria `401` nessa rota.

<details>
<summary>Código de D01 · regra do aparelho e reteste com o cookie antigo</summary>

[Onde o Flask consulta o estado do aparelho](../recuperacao-pj/primeiro_teste.py#L41-L47)

```python
chave_aparelho = (operador, relatorio["empresa"], session.get("aparelho_id"))
if APARELHOS.get(chave_aparelho) != "autorizado":
    g.motivo = "aparelho_sem_autorizacao"
    return Response("Leitura negada.", status=403, mimetype="text/plain")

g.motivo = "leitura_permitida"
return Response(relatorio["conteudo"], mimetype="text/plain")
```

[Como o teste compara as quatro leituras e a sessão antiga](../recuperacao-pj/primeiro_teste.py#L138-L153)

```python
conferir_leitura(celular_novo, caminho, "Novo pendente", 403)
conferir_leitura(celular_antigo, caminho, "Antigo ainda autorizado", 200)
nome_cookie = app.config["SESSION_COOKIE_NAME"]
cookie_antes = celular_antigo.get_cookie(nome_cookie)
if cookie_antes is None:
    raise SystemExit("Falhou. Sessao do aparelho antigo ausente antes da revogacao.")

# Representa as transições no cadastro. Aprovação e verificação são modeladas.
APARELHOS[novo] = "autorizado"
APARELHOS[antigo] = "revogado"
conferir_leitura(celular_novo, caminho, "Novo autorizado", 200)
conferir_leitura(celular_antigo, caminho, "Antigo revogado, mesma sessao", 403)
cookie_depois = celular_antigo.get_cookie(nome_cookie)
if cookie_depois is None or cookie_antes.value != cookie_depois.value:
    raise SystemExit("Falhou. Cookie da sessao do aparelho antigo mudou.")
print("PASSOU - Mesmo cookie de sessao antes e depois da revogacao.")
```

</details>

**O que falta demonstrar.** D01 altera o cadastro diretamente. [V01 e V02](recuperacao-e-uso-unico.md#verificacao) verificam quando a troca pode acontecer. Os aparelhos são identificadores simulados. O teste não demonstra posse física, vínculo criptográfico com o dispositivo ou encerramento da sessão no provedor.

[Reproduzir D01](../recuperacao-pj/README.md#como-reproduzir) · [Extrato das quatro leituras](../provas/aparelhos.md) · [Voltar à matriz](../recuperacao-pj/README.md#leitura-e-aparelhos) · [Investigar outras causas da recusa](README.md)

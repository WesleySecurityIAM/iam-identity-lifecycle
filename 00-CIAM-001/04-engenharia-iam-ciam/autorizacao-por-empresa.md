# O que muda quando o operador perde o vínculo com a empresa?

O operador está conectado, mas a empresa encerrou seu vínculo. **Pedir outro login ajudaria?** Primeiro comparo o acesso de duas pessoas ao mesmo relatório. Depois mantenho o operador, a sessão, a permissão e o aparelho e altero apenas o vínculo. Assim consigo atribuir a mudança de leitura à condição testada.

**No Flask local, a sessão ainda identificava A, mas o relatório A deixou de abrir.** Nesse caso, eu orientaria o operador a conferir o vínculo com a empresa. Um novo login, por si só, não restabelece esse direito.

<a id="codigo"></a>

## L01 a L03 · Quem pode ler o relatório B?

[A leu o relatório A](../recuperacao-pj/rodada-02.txt#L3-L7) e [B leu o relatório B](../recuperacao-pj/rodada-02.txt#L9-L13). Ao solicitar o mesmo relatório B, [A recebeu `403` sem o conteúdo](../recuperacao-pj/rodada-02.txt#L15-L19). Os dois estavam na lista de leitores, cada um com seu aparelho.

A [regra do servidor](../recuperacao-pj/primeiro_teste.py#L25-L47) obtém a empresa pelo relatório e exige permissão de leitura e vínculo ativo antes de conferir o aparelho. O motivo interno identifica a primeira condição que falhou. A comparação entre operadores, sozinha, não isola o vínculo.

<details>
<summary>Código de L01 a L03 · vínculo da empresa e proteção do conteúdo</summary>

[Como o servidor avalia o vínculo e responde sem expor o motivo](../recuperacao-pj/primeiro_teste.py#L35-L39)

```python
vinculo_ativo = VINCULOS.get((operador, relatorio["empresa"]), False)
if operador not in LEITORES or not vinculo_ativo:
    # Motivo interno da requisição, nunca incluído na resposta ao operador.
    g.motivo = "sem_permissao" if operador not in LEITORES else "vinculo_ausente_ou_inativo"
    return Response("Leitura negada.", status=403, mimetype="text/plain")
```

[Como o teste confere a leitura de A, a de B e a tentativa entre empresas](../recuperacao-pj/primeiro_teste.py#L77-L84)

```python
caminho = f"/relatorios/{relatorio_id}"
motivo = "leitura_permitida" if operador == empresa else "vinculo_ausente_ou_inativo"
resposta = ler_e_conferir(cliente, caminho, motivo)
conteudo = resposta.get_data(as_text=True)
print(f"GET {caminho} -> {resposta.status}")
print(conteudo)
if resposta.status_code != status_esperado or conteudo != corpo_esperado:
    raise SystemExit(f"Falhou. Era esperado {status_esperado} com o corpo previsto.")
```

</details>

<a id="vinculo"></a>

## L04 · O mesmo operador na mesma sessão

O [reteste em Python](../recuperacao-pj/primeiro_teste.py#L92-L118) mantém operador, aparelho, permissão e relatório. Apenas o vínculo de A com a Empresa A muda. O Flask consulta o cadastro a [cada requisição, conforme orienta a OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html#validate-the-permissions-on-every-request).

| Vínculo e expectativa | [Resposta observada](../recuperacao-pj/rodada-02.txt#L21-L28) |
|---|---|
| Ativo · permitir | `200` com `Relatorio A - Empresa A` |
| Inativo · negar | `403` com `Leitura negada.` |

O motivo interno mudou de `leitura_permitida` para `vinculo_ausente_ou_inativo`.

**Como descartar outra causa.** O teste confirma A na sessão, o corpo exato da resposta e os [cadastros preservados a cada leitura](../recuperacao-pj/primeiro_teste.py#L50-L58). Um `403` por [aparelho revogado](troca-de-aparelho.md) falharia nessa comparação.

<details>
<summary>Código de L04 · retirar o vínculo e conferir a identidade na mesma sessão</summary>

[Mudança controlada, nova leitura e restauração do cadastro](../recuperacao-pj/primeiro_teste.py#L106-L118)

```python
vinculo_original = VINCULOS[chave_vinculo]
try:
    VINCULOS[chave_vinculo] = False
    depois = ler_e_conferir(cliente, caminho, "vinculo_ausente_ou_inativo")
    print(f"Depois da inativacao: {depois.status}")
    print(depois.get_data(as_text=True))
    if depois.status_code != 403 or depois.get_data(as_text=True) != "Leitura negada.":
        raise SystemExit("Falhou. A leitura deveria ser negada sem retornar o relatorio.")
    if session.get("operador_id") != "operador-a":
        raise SystemExit("Falhou. A identidade da sessao mudou durante o reteste.")
    print("PASSOU - Mesma sessao, vinculo inativo e relatorio protegido.")
finally:
    VINCULOS[chave_vinculo] = vinculo_original
```

[Como o teste detecta um motivo diferente ou uma alteração de cadastro](../recuperacao-pj/primeiro_teste.py#L52-L58)

```python
cadastros = (LEITORES, VINCULOS, APARELHOS, RELATORIOS)
antes = deepcopy(cadastros)
resposta = cliente.get(caminho)
if g.get("motivo") != motivo or cadastros != antes:
    raise SystemExit("Falhou. Motivo inesperado ou cadastro alterado na leitura.")
print(f"Decisao interna: {g.motivo} | cadastros preservados")
return resposta
```

</details>

**Limite.** O teste restaura o vínculo ao sair, sem fazer uma terceira leitura. A consulta a `/sessao` foi verificada [em outra execução com sessão preparada](../login-clientes/README.md#reteste-local). O [L04 após login pelo Keycloak](../login-clientes/README.md#próxima-verificação) segue pendente.

[Reproduzir L01 a L04](../recuperacao-pj/README.md#como-reproduzir) · [Extrato das leituras](../provas/vinculo.md) · [Comparar com a retirada de grupo no SMB](../../evidencias/sanitizadas/IAM-009/README.md#reconexao) · [Investigar outras causas da recusa](README.md)

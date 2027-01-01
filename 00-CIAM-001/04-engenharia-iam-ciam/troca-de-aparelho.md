# Qual celular pode abrir o relatório?

[Base técnica](../../README.md#autorizacao-e-dispositivos) · **Gestão de dispositivos**

**Só o aparelho autorizado naquele momento.** Depois da troca, o celular novo abriu o relatório. O antigo recebeu `403`, mesmo com a sessão ainda aberta.

**Por que testar os dois.** Se a equipe olhar só o celular novo, a troca parece concluída enquanto o antigo ainda pode consultar os dados da empresa.

**Prefere começar pela técnica?** Veja, linha por linha: [Qual regra decide se o celular pode abrir o relatório?](#regra-do-celular)

<a id="codigo"></a>

<a id="d01--mesmo-operador-em-duas-sessões"></a>

## O mesmo operador em duas sessões

Dois clientes de teste do Flask representam celulares diferentes do operador A. A empresa, o relatório, a permissão e o vínculo permanecem iguais. O [teste altera os dois estados no cadastro](testes-de-acesso/primeiro_teste.py#L128-L156) e repete a mesma leitura em cada sessão.

**O que eu esperava:** o novo só lê quando autorizado, e o antigo perde a leitura.

| Celular | [Antes da troca](testes-de-acesso/rodada-03.txt#L49-L53) | [Depois da troca](testes-de-acesso/rodada-03.txt#L54-L58) |
|---|---|---|
| Novo | Pendente · `403` | Autorizado · `200` |
| Antigo | Autorizado · `200` | Revogado · `403` |

**Por que a recusa indica o aparelho?** O servidor [consulta o estado pela combinação de operador, empresa e aparelho](testes-de-acesso/primeiro_teste.py#L35-L47). As duas negativas tiveram o motivo interno `aparelho_sem_autorizacao`. O [teste compara o corpo exato](testes-de-acesso/primeiro_teste.py#L159-L166) com `Leitura negada.` e verifica que o cookie antigo permaneceu igual. Uma sessão ausente daria `401` nessa rota.

<a id="regra-do-celular"></a>

<details>
<summary>Qual regra decide se o celular pode abrir o relatório? · o código, linha por linha</summary>

É o fim da [regra de leitura](testes-de-acesso/primeiro_teste.py#L41-L47). Ela só chega aqui depois de conferir a pessoa e a empresa.

```python
# Propósito: conferir se o celular está autorizado naquele momento.

chave_aparelho = (operador, relatorio["empresa"],       # Junta o operador, a empresa
                  session.get("aparelho_id"))           # e o celular em uso.
if APARELHOS.get(chave_aparelho) != "autorizado":       # Este celular não está autorizado?
    g.motivo = "aparelho_sem_autorizacao"               # Anota o motivo no servidor.
    return Response("Leitura negada.",                  # Recusa, mesmo com a conta aberta.
                    status=403, mimetype="text/plain")  # 403: a conta vale, o celular não.

g.motivo = "leitura_permitida"                          # Passou em tudo. Anota
return Response(relatorio["conteudo"],                  # e entrega o relatório
                mimetype="text/plain")                  # como texto simples.
```

</details>

<details>
<summary>Código do teste · reteste com o cookie antigo</summary>

[Como o teste compara as quatro leituras e a sessão antiga](testes-de-acesso/primeiro_teste.py#L138-L153)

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

**E se o aparelho for um computador?** A pergunta do servidor é a mesma: este aparelho está autorizado para esta pessoa e esta empresa? A regra não olha o tipo do aparelho. Aqui, testei só celulares.

**O que falta demonstrar.** Este teste altera o cadastro diretamente. [Outros dois](recuperacao-e-uso-unico.md#verificacao) verificam quando a troca pode acontecer. Os aparelhos são identificadores simulados. O teste não demonstra posse física, vínculo criptográfico com o dispositivo ou encerramento da sessão no provedor.

**Continue:** [a pessoa ainda pode ler os dados dessa empresa?](autorizacao-por-empresa.md) · [reproduzir este teste](testes-de-acesso/README.md#como-reproduzir) · [extrato das quatro leituras](registros-dos-testes/aparelhos.md)

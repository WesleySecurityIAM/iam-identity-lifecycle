# A pessoa ainda pode ler os dados dessa empresa?

[Base técnica](../../README.md#autorizacao-e-dispositivos) · **Autorização**

**Só enquanto o vínculo estiver ativo, mesmo que a sessão continue aberta.** No Flask local, retirei apenas o vínculo do operador A. A sessão ainda o identificava, mas a mesma leitura passou de `200` para `403`, sem expor o relatório.

**Para o cliente,** a orientação é conferir o vínculo com a empresa. Um novo login, por si só, não devolve esse direito.

**Prefere começar pela técnica?** A regra e o código estão em [O que o servidor confere a cada leitura?](#o-que-o-servidor-confere-a-cada-leitura)

<a id="codigo"></a>

<a id="l01-a-l03--trocar-o-número-do-relatório-não-abre-outra-empresa"></a>

## Trocar o número do relatório não abre outra empresa

[O operador A leu o relatório da Empresa A](testes-de-acesso/rodada-03.txt#L60-L64) e [o operador B leu o da Empresa B](testes-de-acesso/rodada-03.txt#L66-L70). Quando o operador A pediu o relatório da Empresa B, [recebeu `403` sem o conteúdo](testes-de-acesso/rodada-03.txt#L72-L76). Os dois estavam na lista de leitores, cada um com seu aparelho.

**Por que isso importa.** O servidor descobre a empresa pelo próprio relatório, e não pelo que o navegador informa. É a **autorização por objeto**. A falta dela é o [primeiro risco da lista da OWASP para APIs](https://api-security.owasp.org/editions/2023/en/0xa1-broken-object-level-authorization/), conhecido como BOLA.

A comparação entre dois operadores, sozinha, não isola o vínculo. Para isso existe o próximo teste.

<details>
<summary>Código das três leituras · vínculo da empresa e proteção do conteúdo</summary>

[Como o servidor avalia o vínculo e responde sem expor o motivo](testes-de-acesso/primeiro_teste.py#L35-L39)

```python
# Propósito: conferir se a empresa do relatório é a do operador.

vinculo_ativo = VINCULOS.get(                           # Procura o vínculo do operador
    (operador, relatorio["empresa"]),                   # com a empresa do relatório.
    False)                                              # Se não achar, a resposta é não.
if operador not in LEITORES or not vinculo_ativo:       # Sem permissão ou sem vínculo?
    g.motivo = ("sem_permissao"                         # Anota no servidor qual
                if operador not in LEITORES             # dos dois motivos
                else "vinculo_ausente_ou_inativo")      # barrou a leitura.
    return Response("Leitura negada.",                  # O operador recebe só a recusa.
                    status=403, mimetype="text/plain")  # 403: sei quem é, mas não pode ler.
```

[Como o teste confere a leitura do operador A, a do operador B e a tentativa entre empresas](testes-de-acesso/primeiro_teste.py#L77-L84)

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

<a id="l04--a-mesma-pessoa-na-mesma-sessão-sem-o-vínculo"></a>

## A mesma pessoa, na mesma sessão, sem o vínculo

O [teste em Python](testes-de-acesso/primeiro_teste.py#L92-L118) mantém operador, sessão, aparelho, permissão e relatório. Só o vínculo do operador A com a Empresa A muda. O Flask consulta o cadastro a [cada requisição, como orienta a OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html#validate-the-permissions-on-every-request).

| Vínculo e expectativa | [Resposta observada](testes-de-acesso/rodada-03.txt#L78-L85) |
|---|---|
| Ativo · permitir | `200` com `Relatorio A - Empresa A` |
| Inativo · negar | `403` com `Leitura negada.` |

O motivo interno mudou de `leitura_permitida` para `vinculo_ausente_ou_inativo`.

**Como descartar outra causa.** O teste confirma o operador A na sessão, o corpo exato da resposta e os [cadastros preservados a cada leitura](testes-de-acesso/primeiro_teste.py#L50-L58). Um `403` por [aparelho revogado](troca-de-aparelho.md) falharia nessa comparação.

<details>
<summary>Código do teste · retirar o vínculo e conferir a identidade na mesma sessão</summary>

[Mudança controlada, nova leitura e restauração do cadastro](testes-de-acesso/primeiro_teste.py#L106-L118)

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

[Como o teste detecta um motivo diferente ou uma alteração de cadastro](testes-de-acesso/primeiro_teste.py#L52-L58)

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

**Limite.** Este teste devolve o vínculo ao sair, sem fazer uma terceira leitura. No [teste com login pelo Keycloak](login-keycloak/README.md#vinculo-retirado), o vínculo foi devolvido e o relatório abriu de novo.

## O que o servidor confere a cada leitura

| Pergunta | Dado consultado e ideia de controle de acesso |
|---|---|
| A pessoa pode ler relatórios? | **Dado:** lista de leitores<br>**Ideia:** permissão por papel, como no **RBAC** |
| Ela tem vínculo ativo com a empresa **dona deste relatório**? | **Dado:** vínculo entre operador e empresa<br>**Ideia:** atributo da relação, como no **ABAC** |
| Este aparelho está autorizado para ela nessa empresa? | **Dado:** estado do aparelho<br>**Ideia:** atributo do aparelho, como no **ABAC** |

É uma [regra escrita em Python](testes-de-acesso/primeiro_teste.py#L25-L47), sem motor de políticas. Ela ilustra o raciocínio dos dois modelos, sem implementar nenhum por completo. As [três partes dela](../../README.md#engenharia-ciam), linha por linha, estão na página principal.

**Continue:** [quando o pedido pode ser encerrado?](recuperacao-e-uso-unico.md) · [reproduzir os quatro testes](testes-de-acesso/README.md#como-reproduzir) · [extrato das leituras](registros-dos-testes/vinculo.md) · [a mesma pergunta com grupo do Active Directory](../../iam-corporativo/evidencias/sanitizadas/IAM-009/README.md#reconexao)

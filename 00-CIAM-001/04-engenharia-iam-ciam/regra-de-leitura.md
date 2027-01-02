# O que o servidor confere antes de abrir o relatório?

Regras de IAM/CIAM · **Autenticação, autorização e gestão de dispositivos**

**Quem entrou, se pode ler os dados daquela empresa e se o celular está autorizado.** No primeiro “não”, a regra para, e o relatório continua fechado.

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="tres-perguntas-celular.png">
    <img src="tres-perguntas.png" width="760" alt="O relatório só abre com três respostas sim. A pessoa entrou na conta? Se não entrou, o servidor pede o login. Ela pode ler os dados desta empresa? Sem permissão ou sem vínculo, ele recusa. Este celular está autorizado? No celular antigo ou pendente, ele recusa. Com as três respostas sim, o Relatório A, da Empresa A, abre.">
  </picture>
</p>

É uma [regra em Python e Flask](testes-de-acesso/primeiro_teste.py#L25-L47), que roda a cada leitura. A explicação de cada linha fica à direita dela.

## 1. A pessoa entrou na conta?

**Se não entrou, o servidor pede o login.** Quem confirma a identidade é o Keycloak, e a sessão guarda quem entrou.

```python
# Propósito: conferir se a pessoa entrou na conta (parte 1 de 3).

operador = session.get("operador_id")                   # Pega, na sessão, quem entrou.
if operador is None:                                    # Ninguém entrou?
    return Response("Entre para consultar.",            # Pede para entrar e para aqui.
                    status=401, mimetype="text/plain")  # 401: ainda não sei quem é.
```

## 2. Ela pode ler os dados desta empresa?

**Só com permissão para ler e vínculo com a empresa.** A empresa vem do próprio relatório, e não do que o celular informa. Por isso, trocar o número não abre os dados de outra empresa.

```python
# Propósito: conferir se a empresa do relatório é a dela (parte 2 de 3).

relatorio = RELATORIOS.get(relatorio_id)                # Procura o relatório no cadastro.
vinculo_ativo = VINCULOS.get(                           # Procura o vínculo do operador
    (operador, relatorio["empresa"]),                   # com a empresa do relatório.
    False)                                              # Se não achar, a resposta é não.
if operador not in LEITORES or not vinculo_ativo:       # Sem permissão ou sem vínculo?
    return Response("Leitura negada.",                  # Recusa e para aqui.
                    status=403, mimetype="text/plain")  # 403: sei quem é, mas não pode ler.
```

## 3. Este celular está autorizado?

**Só o que está autorizado naquele momento.** Depois da troca, o novo lê, e o antigo é recusado, mesmo com a conta ainda aberta.

```python
# Propósito: conferir se o celular está autorizado (parte 3 de 3).

chave_aparelho = (operador, relatorio["empresa"],       # Junta o operador, a empresa
                  session.get("aparelho_id"))           # e o celular em uso.
if APARELHOS.get(chave_aparelho) != "autorizado":       # Este celular não está autorizado?
    return Response("Leitura negada.",                  # Recusa, mesmo com a conta aberta.
                    status=403, mimetype="text/plain")  # 403: a conta vale, o celular não.

return Response(relatorio["conteudo"],                  # Passou em tudo: o relatório abre.
                mimetype="text/plain")                  # Vai como texto simples.
```

<details>
<summary><b>Como a regra inteira aparece no arquivo?</b></summary>

<br>

Além das três partes, ela responde `404` quando o relatório não existe e anota o motivo de cada decisão em `g.motivo`, só no servidor.

```python
@app.get("/relatorios/<relatorio_id>")
def ler_relatorio(relatorio_id):
    operador = session.get("operador_id")
    if operador is None:
        return Response("Entre para consultar.", status=401, mimetype="text/plain")

    relatorio = RELATORIOS.get(relatorio_id)
    if relatorio is None:
        return Response("Relatorio nao encontrado.", status=404, mimetype="text/plain")

    vinculo_ativo = VINCULOS.get((operador, relatorio["empresa"]), False)
    if operador not in LEITORES or not vinculo_ativo:
        # Motivo interno da requisição, nunca incluído na resposta ao operador.
        g.motivo = "sem_permissao" if operador not in LEITORES else "vinculo_ausente_ou_inativo"
        return Response("Leitura negada.", status=403, mimetype="text/plain")

    chave_aparelho = (operador, relatorio["empresa"], session.get("aparelho_id"))
    if APARELHOS.get(chave_aparelho) != "autorizado":
        g.motivo = "aparelho_sem_autorizacao"
        return Response("Leitura negada.", status=403, mimetype="text/plain")

    g.motivo = "leitura_permitida"
    return Response(relatorio["conteudo"], mimetype="text/plain")
```

</details>

## Por que conferir a cada leitura?

**Porque a permissão pode acabar com a conta ainda aberta.** Havia duas opções:

- **Conferir a cada leitura,** a escolhida. A retirada vale na leitura seguinte, como [orienta a OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html#validate-the-permissions-on-every-request). O custo é uma consulta a mais.
- **Guardar a permissão no login.** São menos consultas, mas a pessoa pode continuar lendo depois de perder o direito.

Uma leitura indevida pesa mais do que uma consulta extra.

<a id="modelos-de-acesso"></a>

<details>
<summary><b>Para a equipe técnica: que modelos de acesso a regra lembra?</b></summary>

<br>

**O que não está no cadastro também é recusado.** A permissão de leitura lembra o **RBAC**, em que o papel decide. O vínculo e o celular lembram o **ABAC**, em que os atributos decidem. É uma regra escrita em Python, sem motor de políticas, e não implementa nenhum dos dois por completo.

Este é o código dos 12 testes, com sessões simuladas, e o do [login pelo Keycloak](login-keycloak/README.md#onde-o-acesso-é-decidido) segue a mesma ordem. No laboratório, os cadastros ficam em memória.

</details>

**Continue:** [as regras respondem como previsto?](testes-de-acesso/README.md) · [voltar ao portfólio](../../README.md#engenharia-ciam)

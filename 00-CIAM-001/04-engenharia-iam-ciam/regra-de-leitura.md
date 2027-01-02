# O que o servidor confere antes de abrir o relatório?

Regras de IAM/CIAM · **Autenticação, autorização e gestão de dispositivos**

**Quem entrou, se pode ler os dados daquela empresa e se o celular está autorizado.** No primeiro “não”, a regra para, e o relatório continua fechado.

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="tres-perguntas-celular.png">
    <img src="tres-perguntas.png" width="760" alt="O relatório só abre com três respostas sim. A pessoa entrou na conta? Se não entrou, o servidor pede o login. Ela pode ler os dados desta empresa? Sem permissão ou sem vínculo, ele recusa. Este celular está autorizado? No celular antigo ou pendente, ele recusa. Com as três respostas sim, o Relatório A, da Empresa A, abre.">
  </picture>
</p>

É uma [regra em Python e Flask](testes-de-acesso/primeiro_teste.py#L25-L47), que roda a cada leitura. A explicação de cada linha fica à direita dela. No celular, deslize o código para o lado.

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

**Só com permissão para ler e vínculo com a empresa.** A empresa vem do próprio relatório, e não do que o celular informa.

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

## Por que conferir a cada leitura?

**Porque a permissão pode acabar com a conta ainda aberta.** Guardada no login, ela continuaria valendo depois de retirada. Conferir sempre custa uma consulta a mais, e é o que [a OWASP orienta](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html#validate-the-permissions-on-every-request).

<a id="modelos-de-acesso"></a>

## Isso é RBAC ou ABAC?

**Lembra os dois, sem seguir nenhum por completo.** A permissão para ler vem do papel da pessoa, como no **RBAC**. O vínculo com a empresa e o celular são atributos, como no **ABAC**.

<details>
<summary><b>Para a equipe técnica: como a regra inteira aparece no arquivo?</b> As três partes juntas, com o motivo de cada decisão.</summary>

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

**O que não está no cadastro também é recusado.** Este é o código dos 12 cenários, com sessões simuladas. O do [login pelo Keycloak](login-keycloak/README.md#onde-o-acesso-é-decidido) segue a mesma ordem.

**Limite.** É uma regra escrita em Python, sem motor de políticas. No laboratório, os cadastros ficam em memória.

</details>

**Continue:** [o que o login pelo Keycloak já comprovou?](login-keycloak/README.md) · [voltar ao portfólio](../../README.md#engenharia-ciam)

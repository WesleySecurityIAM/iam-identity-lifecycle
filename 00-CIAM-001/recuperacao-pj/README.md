# Matriz automatizada · Autorização e recuperação PJ

**12 de 12 cenários passaram no Flask local.** A [rodada de 15/12](rodada-01.txt) e o [reteste de 20/12/2026](rodada-02.txt) produziram os mesmos resultados. O executor prepara sessões com identidades e aparelhos fictícios. Não precisa de Keycloak.

[Como reproduzir](#como-reproduzir) · [Leitura e aparelhos](#leitura-e-aparelhos) · [Aprovação](#aprovação-pelo-representante) · [Recuperação](#verificação-retomada-e-uso-único)

<a id="decisão-de-produto"></a>

**Para Produto.** Uma recusa esperada protege o relatório e pode deixar a recuperação incompleta. Os 12 cenários medem o comportamento das regras. A [conclusão da jornada](../02-dados-e-desempenho/README.md) é medida por tentativa.

<a id="onde-o-flask-decide"></a>

**Para Engenharia.** Os testes comparam a resposta com a regra para o ator, a ação e o recurso. Conforme o cenário, conferem o corpo da resposta, o motivo interno e o estado dos cadastros após a ação. [Decisão de leitura no servidor](primeiro_teste.py#L25-L47) · [Fluxo de autorização](../04-engenharia-iam-ciam/decisao-leitura.svg)

## Matriz de testes

**12/12 passaram no Flask local com sessões simuladas.** O nome do cenário abre o trecho do reteste de 20/12/2026. Cada cenário conta uma vez, mesmo quando contém várias requisições. O [executor](reproduzir.py) interrompe a rodada na primeira divergência.

### Leitura e aparelhos

[Regra e testes de leitura](primeiro_teste.py) · Os dois operadores estão na lista de leitores. Cada um começa vinculado à própria empresa. As negativas retornam apenas `Leitura negada.`. Nos cenários abaixo, o teste confere o motivo interno e verifica se a consulta preservou os cadastros.

| Cenário e registro da execução | Esperado | Observado |
|---|---|---|
| [A lê o relatório A · L01](rodada-02.txt#L3-L7) | Permitir | `200` com o relatório A |
| [B lê o relatório B · L02](rodada-02.txt#L9-L13) | Permitir | `200` com o relatório B |
| [A pede o relatório de outra empresa · L03](rodada-02.txt#L15-L19) | Negar por falta de vínculo com B | `403` sem relatório |
| [A perde o vínculo com a própria empresa na mesma sessão · L04](rodada-02.txt#L21-L28) | Negar na próxima leitura | `200 → 403`. Operador, aparelho e recurso mantidos |
| [Troca de celular e bloqueio do aparelho antigo · D01](rodada-02.txt#L30-L39) | Permitir apenas no autorizado | Novo `403 → 200`. Antigo `200 → 403`, com o mesmo cookie antes e depois |

### Aprovação pelo representante

[Abertura e confirmação](teste_aprovacao.py) · O representante atua em sessão própria. A alçada é o poder de aprovar aquela operação pela empresa do pedido. O servidor verifica vínculo e alçada tanto na abertura (`GET`) quanto na confirmação (`POST`). Nos quatro cenários, o novo aparelho permaneceu pendente e o antigo autorizado.

| Cenário e registro da execução | Esperado | Observado |
|---|---|---|
| [Representante habilitado da empresa A · A01](rodada-02.txt#L41-L49) | Liberar a verificação | `200` na confirmação. Pedido aguarda verificação |
| [Perda de alçada entre abrir e confirmar · A02](rodada-02.txt#L51-L60) | Recusar a confirmação | Abertura `200`, confirmação `403`. Pedido pendente |
| [Representante de B tenta aprovar por A · A03](rodada-02.txt#L62-L69) | Ocultar o pedido e negar a ação | `403` nas duas operações. Pedido pendente |
| [Outro representante assume o pedido recusado · A04](rodada-02.txt#L71-L85) | Registrar quem aprovou | Primeiro `403`, segundo `200`. Aprovador registrado como `representante-a2` |

### Verificação, retomada e uso único

[Verificação e conclusão](teste_verificacao.py) · [Aprovação por pedido](teste_aprovacao_por_pedido.py). O teste prepara no servidor o resultado da verificação para o pedido, operador e aparelho. A mudança de aparelho ocorre após verificação favorável. O pedido passa a `aguardando_retomada` e só fica `consumido` quando a sessão correspondente recebe o relatório esperado.

| Cenário e registro da execução | Esperado | Observado |
|---|---|---|
| [Pedido aprovado, verificação falha · V01](rodada-02.txt#L87-L94) | Preservar os aparelhos e aguardar verificação | Verificação `403`. Novo `403`, antigo `200` |
| [Primeira leitura e tentativa de reúso da REC-001 · V02](rodada-02.txt#L96-L106) | Trocar os estados e concluir uma vez | Novo `200`, antigo `403`. Repetição `409` sem alterar aparelhos nem horário de conclusão |
| [Dois pedidos para aparelhos diferentes · V03](rodada-02.txt#L108-L113) | Exigir aprovação própria da REC-002 | Bloqueado até a própria aprovação. [Por que o segundo pedido ficou pendente?](#por-que-comparar-dois-pedidos-em-python) |

<a id="por-que-comparar-dois-pedidos-em-python"></a>

**V03 · por que comparar dois pedidos?** O teste mantém a sessão e a verificação favorável da REC-002. Antes da própria aprovação, ela recebe `409` na verificação e `403` na leitura. Depois, ambas retornam `200`. A REC-001 segue aprovada e seu aparelho continua pendente. [Conferir os estados em Python](teste_aprovacao_por_pedido.py#L42-L71).

## Como reproduzir

Usei Python 3.12.16 e Flask 3.1.3. Baixe o repositório e abra o terminal em `00-CIAM-001/recuperacao-pj`. O [executor](reproduzir.py) usa o cliente de testes do Flask em processos isolados. Dispensa navegador, servidor em execução, conta e credenciais.

**Windows · PowerShell**

```powershell
py -3.12 -m venv .venv
& '.\.venv\Scripts\python.exe' -m pip install Flask==3.1.3
& '.\.venv\Scripts\python.exe' reproduzir.py
```

**Linux ou macOS**

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install Flask==3.1.3
.venv/bin/python reproduzir.py
```

A última linha esperada é `12/12 cenarios passaram.` Para repetir só a perda de alçada, a conclusão e a separação dos pedidos, acrescente `A02 V02 V03` depois de `reproduzir.py`. Compare cada ID com o [reteste de 20/12](rodada-02.txt).

**Alcance da prova.** Os pedidos começam em memória. A troca planejada foi testada em sequência, sem concorrência ou persistência transacional. A simulação não comprova identidade real, posse criptográfica do aparelho, revogação emergencial, expiração ou cancelamento.

[Engenharia](../04-engenharia-iam-ciam/README.md) · [CIAM-001](../README.md) · [Portfólio](../../README.md#recuperacao-pj)

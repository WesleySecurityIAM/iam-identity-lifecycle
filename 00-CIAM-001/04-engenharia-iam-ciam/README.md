# Onde procurar quando o acesso é recusado?

[Base técnica](../../README.md#engenharia-ciam) · **Autenticação, autorização e gestão de dispositivos**

**Comece por uma pergunta: o servidor já sabe quem é o operador?** Se já sabe, pedir outro login não resolve. A recusa está na permissão, no vínculo com a empresa, no aparelho ou no estado do pedido.

<a id="como-localizar-uma-recusa"></a>

## Do relato ao registro

| O que o cliente relata | O que confirmar primeiro | Prova relacionada |
|---|---|---|
| **“Não consigo entrar.”** | Há identidade na sessão depois do retorno do Keycloak? | [Login e sessão no navegador](login-keycloak/README.md#resultados-no-navegador) |
| **“Entrei e o relatório não abre.”** | Qual motivo o servidor registrou? Vínculo e aparelho mostram o mesmo `403` ao operador. | [Vínculo retirado · L04](autorizacao-por-empresa.md#vinculo) e [aparelho revogado · D01](troca-de-aparelho.md) |
| **“O representante não consegue aprovar.”** | Ele ainda tem vínculo e alçada na hora de confirmar? | [Alçada retirada · A02](alcada-na-confirmacao.md) |
| **“A empresa aprovou e nada mudou.”** | Em que estado estão o pedido e cada aparelho? Se não houver evento, [conferir a coleta](../02-dados-e-desempenho/aprovacoes-sem-retomada.md) antes de culpar uma regra. | [Falha e sucesso na verificação · V01 e V02](recuperacao-e-uso-unico.md#verificacao) |

O motivo fica só no servidor. O operador recebe `Leitura negada.`, sem a regra e sem dados da outra empresa. A [ordem das condições](testes-de-acesso/primeiro_teste.py#L25-L47) está no código.

<a id="regras-testadas-no-flask-local"></a>

## O que já foi testado em cada ambiente

| Ambiente | Situação |
|---|---|
| **Flask local**, com sessões e celulares simulados | [12 de 12 cenários](testes-de-acesso/README.md) passaram. O GitHub Actions repete a cada push. |
| **Navegador**, com login pelo Keycloak | L01 comprovado, L02 e L03 parciais, L04 pendente. |
| **Protótipo** | Simula a jornada, sem conexão com o servidor. |

Cada resultado vale só para o ambiente em que aconteceu.

<a id="keycloak"></a>
<a id="autenticação-e-sessão"></a>

## Plano de testes com Keycloak

Dos 12 cenários, quatro são prioridade no navegador, três são extensões e cinco ficam na simulação.

<a id="propria-empresa"></a>
<a id="outra-empresa"></a>
<a id="perda-de-vinculo"></a>

**Prioridade · Leitura por empresa**

| Teste | O que falta registrar |
|---|---|
| **L01** · A abre o relatório da própria empresa | Nada. [Leitura confirmada no navegador](login-keycloak/README.md#extrato-sanitizado-do-login-e-de-l01). |
| **L02** · B abre o relatório da própria empresa | O corpo da resposta. O status foi anotado. |
| **L03** · A tenta abrir o relatório da Empresa B | O corpo sanitizado e o motivo interno. O status foi anotado. |
| **L04** · A perde o vínculo durante a sessão | As leituras com vínculo, sem vínculo e com vínculo restaurado, na mesma sessão. Um novo login torna a comparação inconclusiva. |

<a id="dois-celulares"></a>
<a id="confirmacao"></a>

**Extensões · Dependem de ajustes na aplicação**

- **D01.** Hoje o login associa um aparelho conhecido a cada operador. Para comparar os [dois celulares](troca-de-aparelho.md) no navegador, a aplicação precisa distingui-los em sessões independentes.
- **A01 e A02.** Para testar a [alçada na confirmação](alcada-na-confirmacao.md#codigo), faltam uma conta de representante e as rotas de aprovação integradas ao login. Cada teste usa um pedido novo, e A01 serve de controle para A02.

<a id="apenas-local"></a>

**Só no Flask local**

[A03 · outra empresa tenta aprovar](registros-dos-testes/alcada.md#a03) · [A04 · outro representante assume](registros-dos-testes/alcada.md#a04) · [V01 · a verificação falha](registros-dos-testes/retomada.md#v01) · [V02 · o pedido é reutilizado](registros-dos-testes/retomada.md#v02) · [V03 · um segundo pedido sem aprovação](registros-dos-testes/retomada.md#v03)

**Continue:** [login e decisão em diagramas](arquitetura-oidc.md) · [voltar ao portfólio](../../README.md#engenharia-ciam)

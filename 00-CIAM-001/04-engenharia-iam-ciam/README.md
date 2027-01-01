# Onde procurar quando o acesso é recusado?

[Base técnica](../../README.md#engenharia-ciam) · **Autenticação, autorização e gestão de dispositivos**

**Comece por uma pergunta: o servidor já sabe quem é o operador?** Se já sabe, pedir outro login não resolve. A recusa está na permissão, no vínculo com a empresa, no aparelho ou no estado do pedido.

<a id="como-localizar-uma-recusa"></a>

## Do relato ao registro

| O que o cliente relata | O que confirmar primeiro, com a prova |
|---|---|
| **“Não consigo entrar.”** | Há identidade na sessão depois do retorno do Keycloak?<br>**Prova:** [senha errada no login](login-keycloak/README.md#senha-errada). |
| **“Entrei e o relatório não abre.”** | Qual motivo o servidor registrou? Cadastro, vínculo e celular dão o mesmo `403`.<br>**Prova:** [conta fora do cadastro](login-keycloak/README.md#conta-fora-do-cadastro), [vínculo retirado](autorizacao-por-empresa.md#vinculo) e [celular sem autorização](troca-de-aparelho.md). |
| **“O representante não consegue aprovar.”** | Ele ainda tem vínculo e alçada na hora de confirmar?<br>**Prova:** [alçada retirada antes de confirmar](alcada-na-confirmacao.md). |
| **“A empresa aprovou e nada mudou.”** | Em que estado estão o pedido e cada aparelho? Se não houver evento, [conferir a coleta](../02-dados-e-desempenho/aprovacoes-sem-retomada.md) antes de culpar uma regra.<br>**Prova:** [falha e sucesso na verificação](recuperacao-e-uso-unico.md#verificacao). |

O motivo técnico fica só no servidor. No login pelo Keycloak, a tela diz [o próximo passo e mostra uma referência](login-keycloak/README.md#duas-melhorias), sem revelar a regra nem dados da outra empresa. A [ordem das condições](../../README.md#engenharia-ciam) está na regra, linha por linha.

<a id="regras-testadas-no-flask-local"></a>

## O que já foi testado em cada ambiente

| Ambiente | Situação |
|---|---|
| **Navegador**, com login pelo Keycloak | [Sete testes](login-keycloak/README.md#resultados-no-navegador), da senha errada ao vínculo retirado com a conta aberta. |
| **Flask local**, com sessões e celulares simulados | [12 de 12 cenários](testes-de-acesso/README.md) passaram. O GitHub Actions repete a cada push. |
| **Protótipo** | Simula a jornada, sem conexão com o servidor. |

Cada resultado vale só para o ambiente em que aconteceu.

<a id="keycloak"></a>
<a id="autenticação-e-sessão"></a>

## Plano de testes com Keycloak

Dos 12 testes, quatro já foram feitos no navegador, três dependem de ajustes na aplicação e cinco ficam na simulação.

<a id="propria-empresa"></a>
<a id="outra-empresa"></a>
<a id="perda-de-vinculo"></a>

**Feitos no navegador · Leitura por empresa**

| O teste | O que aconteceu |
|---|---|
| Operador A abre o relatório da Empresa A | [Abriu](login-keycloak/README.md#propria-empresa) |
| Operador B abre o relatório da Empresa B | [Abriu](login-keycloak/README.md#empresa-b) |
| Operador A pede o relatório da Empresa B | [Recusado](login-keycloak/README.md#outra-empresa), sem mostrar o relatório |
| Operador A perde o vínculo sem sair da conta | [Parou de abrir no pedido seguinte](login-keycloak/README.md#vinculo-retirado) e voltou quando o vínculo foi devolvido |

<a id="dois-celulares"></a>
<a id="confirmacao"></a>

**Dependem de ajustes na aplicação**

- **Operador A troca de celular.** Hoje o login associa um celular já conhecido a cada operador. Para comparar os [dois celulares](troca-de-aparelho.md) no navegador, a aplicação precisa distingui-los em sessões independentes.
- **Representante aprova com alçada e sem alçada.** Para testar a [alçada na confirmação](alcada-na-confirmacao.md#codigo), faltam uma conta de representante e as rotas de aprovação integradas ao login. Cada teste usa um pedido novo, e a aprovação com alçada serve de comparação.

<a id="apenas-local"></a>

**Só no Flask local**

- [Representante de outra empresa tenta aprovar](registros-dos-testes/alcada.md#a03)
- [Outro representante assume o pedido](registros-dos-testes/alcada.md#a04)
- [A verificação de identidade falha](registros-dos-testes/retomada.md#v01)
- [O mesmo pedido é usado de novo](registros-dos-testes/retomada.md#v02)
- [Um segundo pedido tenta usar a aprovação do primeiro](registros-dos-testes/retomada.md#v03)

**Continue:** [login e decisão em diagramas](arquitetura-oidc.md) · [voltar ao portfólio](../../README.md#engenharia-ciam)

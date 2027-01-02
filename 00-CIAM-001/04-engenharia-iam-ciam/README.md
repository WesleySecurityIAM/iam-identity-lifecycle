# Onde procurar quando o acesso é recusado?

Regras de IAM/CIAM · **Do relato ao registro**

**Comece por uma pergunta: o servidor já sabe quem é a pessoa?** Se já sabe, pedir outro login não resolve. O problema está na permissão, no vínculo com a empresa, no celular ou no próprio pedido.

<a id="como-localizar-uma-recusa"></a>
<a id="do-relato-ao-registro"></a>

## O que o cliente diz, e onde procurar?

**“Não consigo entrar.”**

- **Confirme:** a pessoa passou da tela de login?
- **Procure** nos eventos do Keycloak, como no teste da [senha errada](login-keycloak/README.md#senha-errada).

**“Entrei e o relatório não abre.”**

- **Confirme:** qual motivo o servidor anotou? Cadastro, vínculo e celular dão a mesma resposta, `403`.
- **Procure** no registro do servidor, como na [conta fora do cadastro](login-keycloak/README.md#conta-fora-do-cadastro), no [vínculo retirado](autorizacao-por-empresa.md#vinculo) e no [celular sem autorização](troca-de-aparelho.md).

**“O representante não consegue aprovar.”**

- **Confirme:** ele ainda tem vínculo e poder de aprovar na hora do clique?
- **Procure** na regra de aprovação, como no teste do [poder retirado](alcada-na-confirmacao.md).

**“A empresa aprovou e nada mudou.”**

- **Confirme:** em que etapa o pedido está? Sem registro, [confira a coleta dos dados](../02-dados-e-desempenho/aprovacoes-sem-retomada.md) antes de culpar uma regra.
- **Procure** na verificação, como nos testes em que ela [falha e em que passa](recuperacao-e-uso-unico.md#verificacao).

O motivo técnico fica só no servidor. Para o cliente, a tela diz [o próximo passo e uma referência](../01-produto-e-experiencia/mensagem-de-recusa.md).

<a id="regras-testadas-no-flask-local"></a>
<a id="o-que-já-foi-testado-em-cada-ambiente"></a>
<a id="keycloak"></a>
<a id="autenticação-e-sessão"></a>
<a id="plano-de-testes-com-keycloak"></a>
<a id="propria-empresa"></a>
<a id="outra-empresa"></a>
<a id="perda-de-vinculo"></a>
<a id="dois-celulares"></a>
<a id="confirmacao"></a>
<a id="apenas-local"></a>

**Continue:** [qual regra e qual teste protegem cada tela?](../README.md) · [voltar ao portfólio](../../README.md#engenharia-ciam)

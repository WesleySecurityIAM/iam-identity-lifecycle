# As regras respondem como previsto?

Regras de IAM/CIAM · **12 testes em Python e Flask**

**Sim, nos 12 testes.** Cada um muda uma condição só, como tirar o poder de aprovar de um representante. Depois, compara o que eu esperava com o que o servidor fez.

<a id="decisão-de-produto"></a>
<a id="onde-o-flask-decide"></a>
<a id="as-regras-respondem-como-previsto-em-cada-caso"></a>
<a id="matriz-de-testes"></a>
<a id="a-história-em-quatro-perguntas"></a>

## O que foi testado?

**Quatro perguntas.** Cada uma leva à página com a imagem e os resultados.

<a id="1-quem-pode-aprovar-o-pedido"></a>
<a id="quem-aprova"></a>
<a id="aprovação-pelo-representante"></a>

**1. [Quem pode aprovar o pedido?](../alcada-na-confirmacao.md)** · 4 testes<br>Só quem tem esse poder na hora de confirmar.

<a id="2-qual-celular-pode-abrir-o-relatório"></a>
<a id="qual-celular"></a>
<a id="leitura-e-aparelhos"></a>

**2. [Qual celular pode abrir o relatório?](../troca-de-aparelho.md)** · 1 teste, com quatro leituras<br>Só o que está autorizado naquele momento.

<a id="3-a-pessoa-ainda-pode-ler-os-dados-dessa-empresa"></a>
<a id="qual-empresa"></a>

**3. [A pessoa pode ler os dados dessa empresa?](../autorizacao-por-empresa.md)** · 4 testes<br>Só enquanto tiver vínculo com ela.

<a id="4-quando-o-pedido-pode-ser-encerrado"></a>
<a id="fim-do-pedido"></a>
<a id="verificação-retomada-e-uso-único"></a>
<a id="por-que-comparar-dois-pedidos-em-python"></a>

**4. [Quando o pedido pode ser encerrado?](../recuperacao-e-uso-unico.md)** · 3 testes<br>Quando o relatório abre no celular novo.

**Uma recusa esperada é um teste que passou.** As pessoas, as contas e os celulares são simulados. Os quatro da pergunta 3 também já rodaram no navegador, com [login pelo Keycloak](../login-keycloak/README.md).

<details>
<summary><b>Do que os outros oito dependem para rodar com o login?</b></summary>

<br>

- **Troca de celular.** Hoje o login associa um celular já conhecido a cada operador. A aplicação precisa distinguir os dois.
- **Aprovação com e sem alçada.** Faltam uma conta de representante e a rota de aprovação ligada ao login.
- **Os outros cinco** ficam só na simulação.

</details>

<a id="como-reproduzir"></a>

## Como repetir os 12 testes?

**Com três comandos, sem conta nem senha.** Usei Python 3.12.16 e Flask 3.1.3, versão fixada em [requirements.txt](requirements.txt). Baixe o repositório e abra o terminal em `00-CIAM-001/04-engenharia-iam-ciam/testes-de-acesso`.

**Windows · PowerShell**

```powershell
py -3.12 -m venv .venv
& '.\.venv\Scripts\python.exe' -m pip install -r requirements.txt
& '.\.venv\Scripts\python.exe' reproduzir.py
```

<details>
<summary><b>E no Linux ou no macOS?</b></summary>

<br>

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python reproduzir.py
```

</details>

A última linha esperada é `12/12 cenarios passaram.` Veja [a saída completa de 30/12](rodada-03.txt).

[![Matriz CIAM-001 · 12 cenários](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/actions/workflows/matriz-ciam-001.yml/badge.svg?branch=main)](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/actions/workflows/matriz-ciam-001.yml)

O GitHub Actions repete os 12 no Linux a cada mudança. Se uma regra quebrar, a rodada falha.

<a id="codigo-completo"></a>
<a id="código-e-resultados-por-assunto"></a>
<a id="rodar-um-teste-só-ver-o-código-e-a-saída"></a>

<details>
<summary><b>Como rodar um teste só e ver o código dele?</b></summary>

<br>

Acrescente o nome curto do teste no fim do comando. Por exemplo, `reproduzir.py alcada-retirada`. O [executor](reproduzir.py#L29-L43) roda cada teste em um processo separado e para no primeiro resultado diferente.

| Pergunta e nomes curtos | Código e saída de 30/12 |
|---|---|
| **1. Quem aprova**<br>`aprovacao`<br>`alcada-retirada`<br>`outra-empresa`<br>`outro-representante` | **Código:** [confirmação pelo representante](teste_aprovacao.py#L59-L135)<br>**Saída:** [quatro decisões](rodada-03.txt#L3-L47) |
| **2. Qual celular**<br>`troca-de-celular` | **Código:** [duas sessões e a troca](primeiro_teste.py#L128-L166)<br>**Saída:** [quatro leituras](rodada-03.txt#L49-L58) |
| **3. Qual empresa**<br>`operador-a`<br>`operador-b`<br>`relatorio-de-outra-empresa`<br>`vinculo-retirado` | **Código:** [leitura por empresa](primeiro_teste.py#L61-L89) e [vínculo retirado](primeiro_teste.py#L92-L118)<br>**Saída:** [cinco leituras](rodada-03.txt#L60-L85) |
| **4. Fim do pedido**<br>`verificacao-falha`<br>`pedido-repetido`<br>`segundo-pedido` | **Código:** [verificação e fim do pedido](teste_verificacao.py#L62-L129) e [dois pedidos](teste_aprovacao_por_pedido.py#L35-L72)<br>**Saída:** [três pedidos](rodada-03.txt#L87-L112) |

As rodadas de [15/12](rodada-01.txt) e [20/12](rodada-02.txt) deram os mesmos resultados. Nelas, cada teste aparece com um código, na mesma ordem do quadro acima. São `A01` a `A04` na pergunta 1, `D01` na 2, `L01` a `L04` na 3 e `V01` a `V03` na 4.

</details>

**Limite.** Os pedidos ficam em memória, sem banco de dados, e foram testados em sequência. A simulação não comprova a identidade real, a posse do celular, a revogação emergencial, a expiração nem o cancelamento.

**Continue:** [onde procurar quando o acesso é recusado?](../README.md) · [voltar ao portfólio](../../../README.md#engenharia-ciam)

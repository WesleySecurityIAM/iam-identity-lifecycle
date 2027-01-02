# As regras respondem como previsto?

Regras de IAM/CIAM · **12 cenários de teste, em Python e Flask**

**Sim, nos 12 cenários.** Cada um cria uma situação e compara a resposta do servidor com a que eu esperava:

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="um-cenario-celular.png">
    <img src="um-cenario.png" width="760" alt="Um cenário, do começo ao fim. A situação: a empresa tirou do representante o poder de aprovar. O que eu esperava: que o servidor recusasse, e o pedido continuasse à espera. O que aconteceu: exatamente isso. O cenário passou.">
  </picture>
</p>

**Ser recusado pode ser o resultado certo.** É o servidor protegendo os dados da empresa.

<a id="decisão-de-produto"></a>
<a id="onde-o-flask-decide"></a>
<a id="as-regras-respondem-como-previsto-em-cada-caso"></a>
<a id="matriz-de-testes"></a>
<a id="a-história-em-quatro-perguntas"></a>
<a id="o-que-foi-testado"></a>

## O que os 12 cenários conferem?

**Quatro perguntas.** Cada uma leva à página com os resultados.

<a id="1-quem-pode-aprovar-o-pedido"></a>
<a id="quem-aprova"></a>
<a id="aprovação-pelo-representante"></a>
<a id="2-qual-celular-pode-abrir-o-relatório"></a>
<a id="qual-celular"></a>
<a id="leitura-e-aparelhos"></a>
<a id="3-a-pessoa-ainda-pode-ler-os-dados-dessa-empresa"></a>
<a id="qual-empresa"></a>
<a id="4-quando-o-pedido-pode-ser-encerrado"></a>
<a id="fim-do-pedido"></a>
<a id="verificação-retomada-e-uso-único"></a>
<a id="por-que-comparar-dois-pedidos-em-python"></a>

1. **[Quem pode aprovar o pedido?](../alcada-na-confirmacao.md)** · 4 cenários<br>Só quem tem esse poder na hora de confirmar.
2. **[Qual celular pode abrir o relatório?](../troca-de-aparelho.md)** · 1 cenário, com quatro leituras<br>Só o que está autorizado naquele momento.
3. **[A pessoa pode ler os dados dessa empresa?](../autorizacao-por-empresa.md)** · 4 cenários<br>Só enquanto tiver vínculo com ela.
4. **[Quando o pedido pode ser encerrado?](../recuperacao-e-uso-unico.md)** · 3 cenários<br>Quando o relatório abre no celular novo.

## O que eles não provam?

**Que a recuperação inteira funciona com clientes.** As contas, os celulares e a verificação são simulados. Só os quatro da pergunta 3 já rodaram também com o [login pelo Keycloak](../login-keycloak/README.md). A expiração e o cancelamento do pedido ainda não têm cenário.

<a id="como-reproduzir"></a>
<a id="como-repetir-os-12-testes"></a>

## Como repetir os 12?

**Com três comandos, sem conta nem senha.** O GitHub Actions faz o mesmo quando algo muda. Se uma regra quebrar, a rodada falha.

[![Matriz CIAM-001 · 12 cenários](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/actions/workflows/matriz-ciam-001.yml/badge.svg?branch=main)](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/actions/workflows/matriz-ciam-001.yml)

<a id="codigo-completo"></a>
<a id="código-e-resultados-por-assunto"></a>
<a id="rodar-um-teste-só-ver-o-código-e-a-saída"></a>

<details>
<summary><b>Para a equipe técnica: quais são os comandos?</b> Para rodar os 12 ou um só, em Windows, Linux e macOS.</summary>

<br>

Usei Python 3.12.16 e Flask 3.1.3. Baixe o repositório e abra o terminal em `00-CIAM-001/04-engenharia-iam-ciam/testes-de-acesso`.

**Windows · PowerShell**

```powershell
py -3.12 -m venv .venv
& '.\.venv\Scripts\python.exe' -m pip install -r requirements.txt
& '.\.venv\Scripts\python.exe' reproduzir.py
```

**Linux e macOS**

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python reproduzir.py
```

A última linha esperada é `12/12 cenarios passaram.` Veja [a saída completa de 30/12](rodada-03.txt).

**Para rodar um só,** acrescente o nome curto dele no fim, como `reproduzir.py alcada-retirada`. O código de cada um está na página da pergunta.

1. **Quem aprova:** `aprovacao`, `alcada-retirada`, `outra-empresa`, `outro-representante`
2. **Qual celular:** `troca-de-celular`
3. **Qual empresa:** `operador-a`, `operador-b`, `relatorio-de-outra-empresa`, `vinculo-retirado`
4. **Fim do pedido:** `verificacao-falha`, `pedido-repetido`, `segundo-pedido`

As rodadas de [15/12](rodada-01.txt) e [20/12](rodada-02.txt) deram os mesmos resultados. Nelas, os cenários aparecem nesta ordem, com códigos: `A01` a `A04`, `D01`, `L01` a `L04` e `V01` a `V03`.

**Limite.** Os pedidos ficam em memória, sem banco de dados, e foram testados em sequência. A simulação não comprova a identidade real, a posse do celular nem a revogação emergencial.

</details>

**Continue:** [onde procurar quando o acesso é recusado?](../README.md) · [voltar ao portfólio](../../../README.md#engenharia-ciam)

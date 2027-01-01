# As regras respondem como previsto em cada caso?

[Base técnica](../../../README.md#autorizacao-e-dispositivos) · **Autorização e gestão de dispositivos**

> “Pedi meu acesso de volta no celular novo. Quem garante que ninguém mais usa esse pedido?”

**Quem garante são as regras do servidor, e nos 12 testes todas responderam como previsto.** Elas não deixam outra empresa aprovar o pedido, nem o pedido valer duas vezes, nem o relatório abrir para quem não tem acesso. Cada teste muda uma condição só, como tirar o poder de aprovar de um representante. Depois, compara o que eu esperava com o que o servidor fez. As pessoas, as contas e os celulares são simulados em Python e Flask, sem navegador.

**Prefere começar pela técnica?** Veja, linha por linha: [Qual regra decide quem pode ler?](../../../README.md#engenharia-ciam) · No arquivo: [Qual regra decide quem pode aprovar?](teste_aprovacao.py#L19-L51)

<a id="decisão-de-produto"></a>
<a id="onde-o-flask-decide"></a>

**Uma recusa esperada é um teste que passou.** Por isso, estes resultados ficam fora da [taxa de recuperação dos clientes](../../02-dados-e-desempenho/README.md).

<a id="matriz-de-testes"></a>

## A história em quatro perguntas

O operador A troca de celular e pede o acesso de volta. Até o relatório abrir, quatro perguntas precisam da resposta certa. Quem aprova? Qual celular vale? De qual empresa são os dados? E quando o pedido termina?

<a id="quem-aprova"></a>
<a id="aprovação-pelo-representante"></a>

### 1. Quem pode aprovar o pedido?

**Só quem tem alçada na hora de confirmar.** Alçada é o poder de aprovar aquele tipo de pedido em nome da empresa. O representante pode abrir o pedido com esse poder e perdê-lo antes do clique.

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="imagens/alcada-retirada-celular.svg">
    <img src="imagens/alcada-retirada.svg" alt="Três momentos. Primeiro, o representante tem alçada, abre o pedido e vê o que vai aprovar. Depois, a empresa retira esse poder, com o pedido ainda aberto na tela. Por fim, ele toca em confirmar, o servidor confere de novo e recusa. O pedido continua pendente.">
  </picture>
</p>

| O teste e o que eu esperava | O que o servidor fez |
|---|---|
| **[Representante com alçada aprova o pedido](../registros-dos-testes/alcada.md#a01)**<br>Esperado: aprovar | `200`. O pedido passou a aguardar a verificação do operador |
| **[Representante perde a alçada antes de confirmar](../registros-dos-testes/alcada.md#a02)**<br>Esperado: recusar | `403`. O pedido continuou pendente |
| **[Representante de outra empresa tenta aprovar](../registros-dos-testes/alcada.md#a03)**<br>Esperado: recusar sem mostrar o pedido | `403` ao abrir e ao confirmar |
| **[Outro representante assume o pedido](../registros-dos-testes/alcada.md#a04)**<br>Esperado: recusar o primeiro e aprovar o segundo | `403` e depois `200`, com o segundo registrado como aprovador |

**Para Produto.** Abrir o pedido não garante a aprovação. Enquanto ninguém com alçada confirma, o operador continua esperando, e a tela não pode mostrar que deu certo.

**Para a equipe técnica.** A alçada é conferida duas vezes, ao abrir e ao confirmar, porque ela pode mudar nesse intervalo. [Como funciona a segunda conferência](../alcada-na-confirmacao.md)

<a id="qual-celular"></a>
<a id="leitura-e-aparelhos"></a>

### 2. Qual celular pode abrir o relatório?

**Só o que está autorizado naquele momento.** Depois da troca, o relatório abre no celular novo. No antigo, ele para de abrir, mesmo com a conta ainda aberta ali.

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="imagens/depois-da-troca-celular.svg">
    <img src="imagens/depois-da-troca.svg" alt="O operador A está com a mesma conta aberta em dois celulares, depois da troca. No celular novo, que foi autorizado, o relatório da Empresa A abre. No celular antigo, que perdeu a autorização, o relatório não abre, mesmo com a conta ainda aberta.">
  </picture>
</p>

| O teste e o que eu esperava | O que o servidor fez |
|---|---|
| **[Operador A troca de celular](../registros-dos-testes/aparelhos.md#d01)**<br>Esperado: abrir só no celular autorizado | Novo: `403` antes da troca e `200` depois. Antigo: `200` antes e `403` depois |

**Para Produto.** Se a equipe olhar só o celular novo, a troca parece pronta enquanto o antigo ainda pode mostrar os dados da empresa. Por isso, o teste confere os dois.

**Para a equipe técnica.** O cookie do celular antigo não mudou, então a conta continuou aberta. Quem recusou a leitura foi o estado do celular no cadastro. [As quatro leituras, nos dois celulares](../troca-de-aparelho.md)

<a id="qual-empresa"></a>

### 3. A pessoa ainda pode ler os dados dessa empresa?

**Só enquanto o vínculo com essa empresa estiver ativo.** Vínculo é a ligação do operador com a empresa. Ele pode acabar com a conta ainda aberta, e por isso o servidor confere a cada leitura.

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="imagens/quem-abre-qual-relatorio-celular.svg">
    <img src="imagens/quem-abre-qual-relatorio.svg" alt="Quatro pedidos. O operador A, da Empresa A, pede o relatório da Empresa A, e ele abre, porque há vínculo. O operador B, da Empresa B, pede o relatório da Empresa B, e ele abre, porque há vínculo. O operador A pede o relatório da Empresa B, e ele não abre, porque nunca houve vínculo. O operador A, com o vínculo retirado, pede o relatório da Empresa A, e ele não abre, porque o vínculo foi perdido.">
  </picture>
</p>

| O teste e o que eu esperava | O que o servidor fez |
|---|---|
| **[Operador A abre o relatório da Empresa A](../registros-dos-testes/vinculo.md#l01)**<br>Esperado: abrir | `200`, com o relatório da Empresa A |
| **[Operador B abre o relatório da Empresa B](../registros-dos-testes/vinculo.md#l02)**<br>Esperado: abrir | `200`, com o relatório da Empresa B |
| **[Operador A pede o relatório da Empresa B](../registros-dos-testes/vinculo.md#l03)**<br>Esperado: recusar sem mostrar o relatório | `403` |
| **[Operador A perde o vínculo sem sair da conta](../registros-dos-testes/vinculo.md#l04)**<br>Esperado: recusar na leitura seguinte | `200` e depois `403`, com a mesma conta e o mesmo celular |

**Para Produto.** Quem perdeu o vínculo não ganha nada entrando de novo. O caminho é conferir o vínculo com a empresa. [Estes quatro testes com login pelo Keycloak e a mensagem que a pessoa lê](../login-keycloak/README.md#resultados-no-navegador)

**Para a equipe técnica.** Os testes conferem também o motivo interno. Assim, uma recusa por causa do celular não passa por recusa de vínculo. [Como o servidor decide por empresa](../autorizacao-por-empresa.md)

<a id="fim-do-pedido"></a>
<a id="verificação-retomada-e-uso-único"></a>

### 4. Quando o pedido pode ser encerrado?

**Quando o relatório abre no celular novo.** A aprovação da empresa só libera a verificação de identidade. Depois da primeira leitura, o pedido termina e não vale mais para nada.

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="imagens/fim-do-pedido-celular.svg">
    <img src="imagens/fim-do-pedido.svg" alt="Quatro etapas do pedido. A empresa aprova, e a aprovação vale só para aquele pedido. A identidade é verificada e, se falhar, nada muda nos celulares. O relatório abre, e só aqui o acesso foi recuperado, no celular novo. O pedido termina, e usar o mesmo pedido de novo é recusado.">
  </picture>
</p>

| O teste e o que eu esperava | O que o servidor fez |
|---|---|
| **[A verificação de identidade falha](../registros-dos-testes/retomada.md#v01)**<br>Esperado: não trocar de celular | `403`. Nada mudou nos dois celulares |
| **[O mesmo pedido é usado de novo](../registros-dos-testes/retomada.md#v02)**<br>Esperado: recusar a repetição | `409`. Os celulares e a hora em que o pedido terminou ficaram iguais |
| **[Um segundo pedido tenta usar a aprovação do primeiro](../registros-dos-testes/retomada.md#v03)**<br>Esperado: exigir uma aprovação própria | `409` sem ela e `200` depois de aprovado |

**Para Produto.** Mostrar sucesso na hora da aprovação seria cedo demais, porque o acesso ainda pode travar na verificação. O sucesso é o relatório aberto.

<a id="por-que-comparar-dois-pedidos-em-python"></a>

**Para a equipe técnica.** No último teste, a conta e a verificação são iguais nos dois momentos, e só a aprovação muda. É isso que mostra que cada pedido depende da própria aprovação. [Os estados conferidos em Python](teste_aprovacao_por_pedido.py#L42-L71) · [como o pedido termina](../recuperacao-e-uso-unico.md)

## Como reproduzir

Usei Python 3.12.16 e Flask 3.1.3, versão fixada em [requirements.txt](requirements.txt). Baixe o repositório e abra o terminal em `00-CIAM-001/04-engenharia-iam-ciam/testes-de-acesso`. O [executor](reproduzir.py#L29-L43) roda cada teste em um processo separado e para no primeiro resultado diferente. Não precisa de navegador, servidor, conta nem senha.

**Windows · PowerShell**

```powershell
py -3.12 -m venv .venv
& '.\.venv\Scripts\python.exe' -m pip install -r requirements.txt
& '.\.venv\Scripts\python.exe' reproduzir.py
```

**Linux ou macOS**

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python reproduzir.py
```

A última linha esperada é `12/12 cenarios passaram.`

[![Matriz CIAM-001 · 12 cenários](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/actions/workflows/matriz-ciam-001.yml/badge.svg?branch=main)](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/actions/workflows/matriz-ciam-001.yml)

O [GitHub Actions](../../../.github/workflows/matriz-ciam-001.yml) repete os 12 no Linux, com Python 3.12, a cada mudança enviada ao repositório. Se uma regra de acesso quebrar, a rodada falha.

<a id="codigo-completo"></a>
<a id="código-e-resultados-por-assunto"></a>

### Rodar um teste só, ver o código e a saída

Para rodar um teste, acrescente o nome curto dele no fim do comando. Por exemplo, `reproduzir.py alcada-retirada`.

| Pergunta e nomes curtos | Código e saída de 30/12 |
|---|---|
| **1. Quem aprova**<br>`aprovacao`<br>`alcada-retirada`<br>`outra-empresa`<br>`outro-representante` | **Código:** [confirmação pelo representante](teste_aprovacao.py#L59-L135)<br>**Saída:** [quatro decisões](rodada-03.txt#L3-L47) |
| **2. Qual celular**<br>`troca-de-celular` | **Código:** [duas sessões e a troca](primeiro_teste.py#L128-L166)<br>**Saída:** [quatro leituras](rodada-03.txt#L49-L58) |
| **3. Qual empresa**<br>`operador-a`<br>`operador-b`<br>`relatorio-de-outra-empresa`<br>`vinculo-retirado` | **Código:** [leitura por empresa](primeiro_teste.py#L61-L89) e [vínculo retirado](primeiro_teste.py#L92-L118)<br>**Saída:** [cinco leituras](rodada-03.txt#L60-L85) |
| **4. Fim do pedido**<br>`verificacao-falha`<br>`pedido-repetido`<br>`segundo-pedido` | **Código:** [verificação e fim do pedido](teste_verificacao.py#L62-L129) e [dois pedidos](teste_aprovacao_por_pedido.py#L35-L72)<br>**Saída:** [três pedidos](rodada-03.txt#L87-L112) |

As rodadas de [15/12](rodada-01.txt) e [20/12](rodada-02.txt) deram os mesmos resultados. Nelas, cada teste aparece com um código, na mesma ordem dos quadros acima. São `A01` a `A04` na pergunta 1, `D01` na 2, `L01` a `L04` na 3 e `V01` a `V03` na 4.

**Limite.** Os pedidos ficam em memória, e a troca foi testada em sequência, sem pedidos ao mesmo tempo nem banco de dados. A simulação não comprova a identidade real, a posse criptográfica do aparelho, a revogação emergencial, a expiração nem o cancelamento.

**Continue:** [onde procurar uma recusa](../README.md) · [saída completa dos 12 testes](rodada-03.txt) · [voltar ao portfólio](../../../README.md#autorizacao-e-dispositivos)

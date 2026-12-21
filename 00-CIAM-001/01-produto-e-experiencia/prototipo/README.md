# Protótipo · Da espera à retomada no celular

**[Baixar o protótipo interativo (ZIP)](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/raw/refs/heads/main/00-CIAM-001/01-produto-e-experiencia/prototipo/CIAM-001.zip)** · [Pedido aprovado](#aprovado) · [Três desfechos](#desfechos) · [Teste de compreensão](#teste)

Extraia o ZIP e abra `index.html` no navegador. Funciona sem instalação, servidor ou conta. Para explorar sem baixar, compare as telas abaixo.

<a id="espera"></a>

## Duas orientações para o mesmo pedido

O pedido está pendente nas duas versões. A primeira oferece “Continuar recuperação”. A proposta nomeia o responsável, indica o computador habilitado e oferece “Consultar andamento”. A regra de aprovação é a mesma.

| Versão inicial | Proposta para teste |
|:---:|:---:|
| <img src="inicial.png" width="285" alt="Pedido em análise. A liberação está pendente no canal da empresa. Botão Continuar recuperação."> | <img src="espera.png" width="285" alt="Aguardando liberação do representante em computador habilitado. Botão Consultar andamento."> |

[Como decidir se a mensagem deve mudar](../hipotese-e-reteste.md) · [O que a IA sugeriu](../avaliacao-da-ia.md)

### Como experimentar

1. Escolha um resultado e a versão da tela de espera. Toque em **Solicitar recuperação**. Consulte o pedido enquanto ainda está pendente.
2. Use **Simular aprovação externa** no painel. Em tela estreita, ele fica abaixo do celular. Consulte novamente o andamento.
3. Selecione **Continuar recuperação** e **Simular verificação**. Quando a verificação passar, tente **Abrir Relatório A**.

<a id="aprovado"></a>

## O pedido foi aprovado. E agora?

<p align="center">
  <img src="aprovado.png" width="235" alt="Pedido aprovado. O operador precisa confirmar sua identidade neste celular para prosseguir.">
</p>

Agora é a vez do operador. O botão **Continuar recuperação** abre a verificação no novo celular. Se ele relatar que continua sem acesso, [investigue o último evento do pedido](../../02-dados-e-desempenho/aprovacoes-sem-retomada.md).

<a id="desfechos"></a>

## Três desfechos após a aprovação

| Acesso recuperado | Verificação sem sucesso | Leitura negada |
|:---:|:---:|:---:|
| <img src="retomada.png" width="235" alt="Relatório aberto. Acesso recuperado."> | <img src="falha.png" width="235" alt="Identidade sem confirmação. Tentar novamente."> | <img src="negada.png" width="235" alt="Relatório indisponível. Conferir permissão com a empresa."> |
| O relatório abriu no celular novo. | O celular continua bloqueado. | A identidade foi verificada, mas a leitura foi recusada. |
| [Quando contar a retomada](../../02-dados-e-desempenho/README.md) | [Como o servidor preserva os aparelhos](../../04-engenharia-iam-ciam/recuperacao-e-uso-unico.md#verificacao) | [Como conferir o vínculo com a empresa](../../04-engenharia-iam-ciam/autorizacao-por-empresa.md#vinculo) |

[Testes previstos com Keycloak](../../04-engenharia-iam-ciam/README.md#keycloak) · A terceira tela ilustra uma hipótese. O Flask foi testado separadamente para troca de aparelho e perda de vínculo. Ainda falta retirar o vínculo entre a verificação e a primeira leitura no mesmo pedido.

<a id="teste"></a>

## Teste de compreensão · Pendente

No **Modo participante**, mostre a espera sem explicar os controles. Proponha a tarefa a uma pessoa por vez.

> Você trocou de celular e já pediu para voltar a acessar a empresa. Mostre o que faria agora.

Observe a primeira ação. Pergunte quem deve agir, em qual canal e como a pessoa saberá que o acesso voltou. Simule a aprovação com **Alt+A** e observe como ela retoma o pedido. Registre a versão, a ordem e a dificuldade, sem identificar participantes.

**O que observar.** A pessoa distingue consultar de aprovar? Depois da liberação, procura a verificação e tenta abrir o relatório? [Usar a observação para decidir o reteste](../hipotese-e-reteste.md#decisao).

**Se a leitura for negada.** A barra chega à etapa 5 de 5 e a mensagem informa que o acesso continua indisponível. Pergunte “O que você consegue fazer agora?” e registre a resposta espontânea. Se a pessoa entender que já recuperou o acesso, reteste uma versão que diferencie o fim das etapas do sucesso da leitura. Essa possível confusão ainda precisa ser observada.

**Validação técnica da interface.** Os [30 percursos automatizados no Edge](teste-navegacao.cjs) combinaram duas versões, três desfechos e cinco larguras de tela (320, 390, 820, 1366 e 1440 px). Não houve erro de script nem requisição externa. Esse teste verifica navegação em computador. A interface não autentica pessoas, persiste pedidos ou se conecta ao Flask.

<details>
<summary>Como reproduzir só a verificação da interface</summary>

Na pasta que contém [index.html](index.html) e [teste-navegacao.cjs](teste-navegacao.cjs), com Node.js e Microsoft Edge instalados, execute em uma cópia local do repositório. O ZIP de demonstração inclui apenas a interface.

```sh
npm install --no-save --no-package-lock playwright@1.62.1
node teste-navegacao.cjs
```

A execução de referência usou Node.js 24.24.0. O teste confere as mensagens, a consulta sem aprovação, os dois caminhos de liberação, os desfechos e a largura da página.

</details>

[Voltar à jornada](../README.md) · [Investigar pedidos aprovados](../../02-dados-e-desempenho/aprovacoes-sem-retomada.md) · [Portfólio](../../../README.md#produto-e-indicadores)

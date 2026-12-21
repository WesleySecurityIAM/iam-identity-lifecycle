# Protótipo · Da espera à retomada no celular

**Se você estivesse com o celular novo na mão, saberia o que fazer agora?** Compare como a tela orienta o operador enquanto ele depende da empresa e depois que pode agir. O objetivo é escolher que instrução testar sem dar a impressão de que um toque no celular substitui a aprovação do representante.

As telas simulam a experiência. Os testes de navegação conferem o comportamento dos botões. A decisão sobre qual versão é mais clara depende de observar uma pessoa usando o protótipo.

**[Abrir o protótipo no navegador](https://wesleysecurityiam.github.io/iam-identity-lifecycle/)** para percorrer a jornada, inclusive no celular.

Funciona sem instalação nem conta. A página publica o mesmo `index.html` desta pasta, e só depois que os 30 percursos passam. Para usar sem internet, [baixe o ZIP](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/raw/refs/heads/main/00-CIAM-001/01-produto-e-experiencia/prototipo/CIAM-001.zip), extraia e abra `index.html`. Para ler sem abrir, veja [quando o operador volta a agir](#aprovado), [o que muda nas três respostas finais](#desfechos) e [como observar a compreensão sem dar pistas](#teste).

<a id="espera"></a>

## Duas orientações para o mesmo pedido

O pedido está pendente nas duas versões. A primeira oferece “Continuar recuperação”. A proposta nomeia o responsável, indica o computador habilitado e oferece “Consultar andamento”. A regra de aprovação é a mesma.

| Versão inicial | Proposta para teste |
|:---:|:---:|
| <img src="inicial.png" width="285" alt="Pedido em análise. A liberação está pendente no canal da empresa. Botão Continuar recuperação."> | <img src="espera.png" width="285" alt="Aguardando liberação do representante em computador habilitado. Botão Consultar andamento."> |

A [revisão do texto sugerido pela IA](../avaliacao-da-ia.md) compara o que cada botão promete com a ação que executa. Os [critérios de aceite](../hipotese-e-reteste.md) indicam qual comportamento justificaria rever a mensagem.

### Como experimentar

1. Escolha um resultado e a versão da tela de espera. Toque em **Solicitar recuperação**. Consulte o pedido enquanto ainda está pendente.
2. Use **Simular aprovação externa** no painel. Em tela estreita, ele fica abaixo do celular. Consulte novamente o andamento.
3. Selecione **Continuar recuperação** e **Simular verificação**. Quando a verificação passar, tente **Abrir Relatório A**.

<a id="aprovado"></a>

## O pedido foi aprovado. E agora?

<p align="center">
  <img src="aprovado.png" width="235" alt="Falta um passo: confirme sua identidade. A Empresa A aprovou o pedido e o acesso continua bloqueado até a verificação.">
</p>

Agora é a vez do operador. O botão **Continuar recuperação** abre a verificação no novo celular. Se ele relatar que continua sem acesso, [investigue o último evento do pedido](../../02-dados-e-desempenho/aprovacoes-sem-retomada.md).

**Mudança de 21/12.** Até 20/12, esta tela se chamava “Pedido aprovado” e usava o mesmo símbolo de sucesso da tela final. O risco era a pessoa entender a aprovação como acesso de volta. Agora o título diz o que falta, e o símbolo de sucesso aparece só em “Acesso recuperado”. A nova versão ainda precisa passar pelo [teste de compreensão](#teste).

<a id="desfechos"></a>

## Três desfechos após a aprovação

Compare o que o operador pode fazer em cada tela. Cada link abaixo leva à regra que a equipe precisa conferir antes de comunicar sucesso, recomendar nova tentativa ou pedir uma revisão da permissão.

| Acesso recuperado | Verificação sem sucesso | Leitura negada |
|:---:|:---:|:---:|
| <img src="retomada.png" width="235" alt="Relatório aberto. Acesso recuperado."> | <img src="falha.png" width="235" alt="Identidade sem confirmação. Tentar novamente."> | <img src="negada.png" width="235" alt="Relatório indisponível. Conferir permissão com a empresa."> |
| O relatório abriu no celular novo. | O celular continua bloqueado. | A identidade foi verificada, mas a leitura foi recusada. |
| [Quando contar a retomada](../../02-dados-e-desempenho/README.md) | [Como o servidor preserva os aparelhos](../../04-engenharia-iam-ciam/recuperacao-e-uso-unico.md#verificacao) | [Como conferir o vínculo com a empresa](../../04-engenharia-iam-ciam/autorizacao-por-empresa.md#vinculo) |

[Testes previstos com Keycloak](../../04-engenharia-iam-ciam/README.md#keycloak) · A terceira tela ilustra uma hipótese. O Flask foi testado separadamente para troca de aparelho e perda de vínculo. Ainda falta retirar o vínculo entre a verificação e a primeira leitura no mesmo pedido.

<a id="teste"></a>

## Teste de compreensão · Pendente

A decisão é manter a orientação ou mudar o trecho que deixa a pessoa em dúvida. Observe separadamente a primeira ação durante a espera e a interpretação do resultado final.

No **Modo participante**, mostre a espera sem explicar os controles. Proponha a tarefa a uma pessoa por vez.

> Você trocou de celular e já pediu para voltar a acessar a empresa. Mostre o que faria agora.

Observe a primeira ação. Pergunte quem deve agir, em qual canal e como a pessoa saberá que o acesso voltou. Simule a aprovação com **Alt+A** e observe como ela retoma o pedido. Registre a versão, a ordem e a dificuldade, sem identificar participantes.

**O que observar.** A pessoa distingue consultar de aprovar? Depois da liberação, procura a verificação e tenta abrir o relatório? [Usar a observação para decidir o reteste](../hipotese-e-reteste.md#decisao).

**Se a leitura for negada.** A barra chega à etapa 5 de 5, mas a última etapa aparece em outra cor, e a mensagem informa que o acesso continua indisponível. Na falha de verificação, a etapa 4 recebe a mesma marcação. Só a leitura permitida completa a barra em verde. Pergunte “O que você consegue fazer agora?” e registre a resposta espontânea. Se a pessoa ainda entender que recuperou o acesso, reveja a mensagem antes de mudar a barra outra vez. Essa compreensão ainda precisa ser observada.

<a id="validacao-tecnica"></a>

**Validação técnica da interface.** Os [30 percursos automatizados no Edge](teste-navegacao.cjs) combinaram duas versões, três desfechos e cinco larguras de tela (320, 390, 820, 1366 e 1440 px). Não houve erro de script nem requisição externa. Desde 21/12, o [GitHub Actions](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/actions/workflows/prototipo-ciam-001.yml) repete os 30 percursos a cada mudança no protótipo. Ele também confere que o símbolo de sucesso e a barra completa aparecem só no acesso recuperado. Esse teste verifica navegação em computador. A interface não autentica pessoas, persiste pedidos ou se conecta ao Flask.

[![Protótipo CIAM-001 · 30 percursos](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/actions/workflows/prototipo-ciam-001.yml/badge.svg?branch=main)](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/actions/workflows/prototipo-ciam-001.yml)

<details>
<summary>Como reproduzir só a verificação da interface</summary>

Na pasta que contém [index.html](index.html) e [teste-navegacao.cjs](teste-navegacao.cjs), com Node.js e Microsoft Edge instalados, execute em uma cópia local do repositório. O ZIP de demonstração inclui apenas a interface.

```sh
npm install --no-save --no-package-lock --ignore-scripts playwright@1.62.1
node teste-navegacao.cjs
```

A execução de referência usou Node.js 24.24.0, a mesma versão fixada no [workflow](../../../.github/workflows/prototipo-ciam-001.yml). O teste confere as mensagens, a consulta sem aprovação, os dois caminhos de liberação, os desfechos, o símbolo de sucesso, a barra de etapas e a largura da página.

</details>

[Voltar à jornada](../README.md) · [Investigar pedidos aprovados](../../02-dados-e-desempenho/aprovacoes-sem-retomada.md) · [Voltar ao portfólio](../../../README.md#produto-e-indicadores)

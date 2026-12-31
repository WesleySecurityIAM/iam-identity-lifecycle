# O que a tela diz em cada momento da recuperação?

[Capítulo 1](../../../README.md#produto-e-indicadores) · **Jornada digital no celular** · `Planejado` Teste com pessoas

**A tela separa duas situações que o cliente pode confundir: esperar a empresa e voltar a agir.** O símbolo de sucesso só aparece quando o relatório abre no celular novo.

**Objetivo do protótipo:** ver se a pessoa entende o que fazer em cada etapa, inclusive quando algo falha. Quem vai responder é o [teste com pessoas](#teste).

**Prefere começar pela técnica?** Vá para [O que os 30 percursos automatizados conferem?](#o-que-os-30-percursos-automatizados-conferem)

<p align="center">
  <a href="https://wesleysecurityiam.github.io/iam-identity-lifecycle/"><img src="compartilhar.png" width="72%" alt="Abrir o protótipo. O cliente entende o que fazer em cada etapa? Ao lado, a primeira tela no celular, com o botão Solicitar recuperação."></a>
</p>

**[Abrir o protótipo no navegador](https://wesleysecurityiam.github.io/iam-identity-lifecycle/)** · Funciona no computador e no celular, sem instalação nem conta. Marca neutra e dados fictícios.

<details>
<summary>Roteiro de três passos para percorrer as telas</summary>

1. No painel, escolha um final ou um texto de espera. A tela aparece no celular na hora.
2. Para seguir o pedido inteiro, use **Ver desde o começo** e **Solicitar recuperação**. Consulte o andamento, use **Simular aprovação externa** e consulte de novo. Em tela estreita, a aprovação fica logo abaixo do celular.
3. Selecione **Continuar recuperação** e **Simular verificação**. Se a verificação passar, tente **Abrir Relatório A**.

Para usar sem internet, [baixe o ZIP](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/raw/refs/heads/main/00-CIAM-001/01-produto-e-experiencia/prototipo/CIAM-001.zip), extraia e abra `index.html`.

</details>

<a id="espera"></a>

## Qual mensagem de espera deixa claro quem aprova?

Nas duas versões, o pedido está pendente e a regra de aprovação é a mesma. Muda só o que a tela diz.

| Versão inicial | Proposta para teste |
|:---:|:---:|
| <img src="inicial.png" width="285" alt="Pedido em análise. A liberação está pendente no canal da empresa. Botão Continuar recuperação."> | <img src="espera.png" width="285" alt="Aguardando liberação do representante em computador habilitado. Botão Consultar andamento."> |
| “Continuar recuperação” pode sugerir que o avanço depende do operador. | Diz quem aprova e onde. “Consultar andamento” descreve o que o toque faz. |

A proposta veio da IA, e a [conferência do texto](../avaliacao-da-ia.md) está em outra página. A escolha depende do [teste com pessoas](#teste).

<a id="aprovado"></a>

## O que a tela diz depois da aprovação?

<p align="center">
  <img src="aprovado.png" width="235" alt="Falta um passo: confirme sua identidade. A Empresa A aprovou o pedido e o acesso continua bloqueado até a verificação.">
</p>

**Que ainda falta um passo, e que a vez é do operador.** O botão **Continuar recuperação** abre a verificação no celular novo. Se ele relatar que continua sem acesso, o caminho é [investigar o último evento do pedido](../../02-dados-e-desempenho/aprovacoes-sem-retomada.md).

**O que mudou em 21/12.** Até 20/12, esta tela se chamava “Pedido aprovado” e usava o mesmo símbolo de sucesso da tela final. A pessoa podia entender a aprovação como acesso de volta. Agora o título diz o que falta. A nova versão ainda precisa passar pelo [teste com pessoas](#teste).

<a id="desfechos"></a>

## O que a pessoa pode fazer em cada desfecho?

| Acesso recuperado | Verificação sem sucesso | Leitura negada |
|:---:|:---:|:---:|
| <img src="retomada.png" width="235" alt="Relatório aberto. Acesso recuperado."> | <img src="falha.png" width="235" alt="Identidade sem confirmação. Tentar novamente."> | <img src="negada.png" width="235" alt="Relatório indisponível. Conferir permissão com a empresa."> |
| O relatório abriu no celular novo. | O celular continua bloqueado. A pessoa pode tentar de novo. | A identidade foi verificada, mas a leitura foi recusada. A empresa precisa conferir a permissão. |
| [Quando contar a retomada](../../02-dados-e-desempenho/README.md) | [Como o servidor preserva os aparelhos](../../04-engenharia-iam-ciam/recuperacao-e-uso-unico.md#verificacao) | [Como conferir o vínculo com a empresa](../../04-engenharia-iam-ciam/autorizacao-por-empresa.md#vinculo) |

A terceira tela ilustra uma hipótese. No Flask, a troca de aparelho e a perda de vínculo foram testadas em separado. Ainda falta retirar o vínculo entre a verificação e a primeira leitura do mesmo pedido.

<a id="teste"></a>

## Teste com pessoas

`Planejado` O teste vai decidir entre manter a orientação ou mudar o trecho que deixa a pessoa em dúvida. Escolher o texto de espera e usar **Mostrar só o celular**, que esconde o painel. Sem explicar os controles, propor a tarefa a uma pessoa por vez.

> Você trocou de celular e já pediu para voltar a acessar a empresa. Mostre o que faria agora.

| Momento | O que observar ou perguntar |
|---|---|
| **Espera** | Qual foi a primeira ação? Quem deve agir, em qual canal, e como a pessoa saberá que o acesso voltou? |
| **Depois da aprovação** (**Alt+A** simula) | Ela procura a verificação e tenta abrir o relatório? |
| **Leitura negada** | “O que você consegue fazer agora?” A última etapa aparece em outra cor. Se ela achar que recuperou o acesso, rever a mensagem antes de mexer na barra. |

Registrar a versão, a ordem e a dificuldade, sem identificar participantes. A observação alimenta os [critérios do backlog](../hipotese-e-reteste.md#decisao).

<a id="validacao-tecnica"></a>

## O que os 30 percursos automatizados conferem

[![Protótipo CIAM-001 · 30 percursos](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/actions/workflows/prototipo-ciam-001.yml/badge.svg?branch=main)](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/actions/workflows/prototipo-ciam-001.yml)

Duas versões, três desfechos e cinco larguras de tela (320, 390, 820, 1366 e 1440 px). O [teste](teste-navegacao.cjs) confere que cada escolha do painel muda a tela na hora, as mensagens, a consulta sem aprovação e que o símbolo de sucesso e a barra completa só aparecem no acesso recuperado. O GitHub Actions repete tudo a cada mudança no protótipo e só publica a página se os 30 passarem.

**O que o uso mostrou em 22/12.** Na página publicada, escolher um final ou um texto parecia não fazer nada, porque a mudança só aparecia etapas depois. Os 30 percursos passavam, pois sempre seguiam o caminho completo. A tela agora muda na hora, e o teste confere cada escolha.

**Limite.** Os percursos conferem botões no Edge, em computador. Não provam que uma pessoa entende a tela. A interface não autentica ninguém, não guarda pedidos e não se conecta ao Flask.

<details>
<summary>Como reproduzir os 30 percursos</summary>

Em uma cópia do repositório, com Node.js e Microsoft Edge instalados, abra a pasta que contém [index.html](index.html) e [teste-navegacao.cjs](teste-navegacao.cjs). O ZIP de demonstração inclui apenas a interface.

```sh
npm install --no-save --no-package-lock --ignore-scripts playwright@1.62.1
node teste-navegacao.cjs
```

A execução de referência usou Node.js 24.24.0, a mesma versão fixada no [workflow](../../../.github/workflows/prototipo-ciam-001.yml). Não houve erro de script nem requisição externa.

</details>

**Continue:** [até onde chegou cada pedido aprovado?](../../02-dados-e-desempenho/aprovacoes-sem-retomada.md) · [voltar ao portfólio](../../../README.md#produto-e-indicadores)

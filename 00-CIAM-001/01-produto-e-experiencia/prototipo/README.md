# O que a tela diz em cada momento da recuperação?

[Capítulo 1](../../../README.md#produto-e-indicadores) · **Jornada digital no celular** · `Planejado` Teste com pessoas

**A tela separa duas situações que o cliente pode confundir: esperar a empresa e voltar a agir.** O símbolo de sucesso só aparece quando o relatório abre no celular novo.

**Objetivo do protótipo:** ver se a pessoa entende o que fazer em cada etapa, inclusive quando algo falha. Quem vai responder é o [teste com pessoas](#teste).

**Prefere começar pela técnica?** Vá para [O que os 30 percursos automatizados conferem?](#o-que-os-30-percursos-automatizados-conferem)

<p align="center">
  <a href="https://wesleysecurityiam.github.io/iam-identity-lifecycle/"><picture>
    <source media="(max-width: 600px)" srcset="compartilhar-celular.png">
    <img src="compartilhar.png" width="600" alt="Abrir o protótipo. O cliente entende o que fazer em cada etapa? A imagem mostra a primeira tela no celular, com o título Recupere seu acesso.">
  </picture></a>
</p>

**[Abrir o protótipo no navegador](https://wesleysecurityiam.github.io/iam-identity-lifecycle/)** · Funciona no computador e no celular, sem instalação nem conta. A marca CIAM-001 e os dados são fictícios.

<details>
<summary>Roteiro de três passos para percorrer as telas</summary>

1. No painel, escolha um final ou um texto de espera. A tela aparece no celular na hora.
2. Para seguir o pedido inteiro, use **Ver desde o começo** e **Solicitar recuperação**. Consulte o andamento, use **Simular aprovação externa** e consulte de novo. Em tela estreita, a aprovação fica logo abaixo do celular.
3. Selecione **Continuar recuperação** e **Simular verificação**. Se a verificação passar, tente **Abrir Relatório A**.

Para usar sem internet, [baixe o ZIP](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/raw/refs/heads/main/00-CIAM-001/01-produto-e-experiencia/prototipo/CIAM-001.zip), extraia e abra `index.html`.

</details>

<a id="espera"></a>

## Qual mensagem de espera deixa claro quem aprova?

**Só a proposta diz quem aprova e onde.** Nas duas versões, o pedido está pendente e a regra de aprovação é a mesma. Muda só o que a tela diz.

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="espera-lado-a-lado-celular.png">
    <img src="espera-lado-a-lado.png" width="760" alt="As duas telas de espera, lado a lado. Na versão inicial, o título é Pedido em análise e o botão é Continuar recuperação. Ela não diz quem aprova, e o botão parece avançar o pedido. Na proposta para teste, o título é Aguardando liberação, e o texto diz que um representante da Empresa A precisa liberar o pedido em um computador habilitado. O botão é Consultar andamento, que descreve o que o toque faz.">
  </picture>
</p>

A proposta veio da IA, e a [conferência do texto](../avaliacao-da-ia.md) está em outra página. A escolha depende do [teste com pessoas](#teste).

<a id="aprovado"></a>

## O que a tela diz depois da aprovação?

**Que ainda falta um passo, e que a vez é do operador.** O botão **Continuar recuperação** abre a verificação no celular novo.

<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="aprovado-celular.png">
    <img src="aprovado.png" width="324" alt="Falta um passo: confirme sua identidade. A Empresa A aprovou o pedido e o acesso continua bloqueado até a verificação. O botão é Continuar recuperação.">
  </picture>
</p>

**Antes,** a tela dizia “Pedido aprovado”, com o mesmo símbolo de sucesso da tela final. A pessoa podia achar que o acesso já tinha voltado. Agora o título diz o que falta. A nova versão ainda precisa passar pelo [teste com pessoas](#teste).

Se ela fizer a verificação e continuar sem acesso, o caminho é [ver até onde o pedido chegou](../../02-dados-e-desempenho/aprovacoes-sem-retomada.md).

<a id="desfechos"></a>

## O que a pessoa pode fazer em cada desfecho?

**Se o relatório abriu, está pronto. Se a verificação falhou, ela tenta de novo. Se a leitura foi recusada, ela fala com a empresa.**

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="como-termina-celular.png">
    <img src="como-termina.png" width="760" alt="O que a pessoa pode fazer em cada final. Um, o relatório abriu: as quatro etapas estão completas, e está pronto. Dois, a verificação falhou: o botão Tentar novamente aparece, e ela pode tentar de novo. Três, a leitura foi recusada: a tela orienta a falar com a pessoa responsável pelos acessos da Empresa A e informar o pedido REC-001.">
  </picture>
</p>

**A regra por trás de cada tela:**

1. [Quando o acesso conta como recuperado](../../02-dados-e-desempenho/README.md)
2. [Por que o celular novo segue bloqueado se a verificação falha](../../04-engenharia-iam-ciam/recuperacao-e-uso-unico.md#verificacao)
3. [O que acontece quando o vínculo com a empresa é retirado](../../04-engenharia-iam-ciam/autorizacao-por-empresa.md#vinculo)

A terceira tela ainda é uma hipótese. No servidor, a troca de celular e a perda de vínculo foram testadas em separado, e não no mesmo pedido.

<details>
<summary>O que o uso mostrou, e o que mudou nas telas</summary>

- **21/12.** A tela da aprovação deixou de usar o símbolo de sucesso da tela final.
- **22/12.** Na página publicada, escolher um final ou um texto parecia não fazer nada, porque a mudança só aparecia etapas depois. Os 30 percursos passavam, pois sempre seguiam o caminho completo. A tela agora muda na hora, e o teste confere cada escolha.
- **31/12.** A tela final dizia que o relatório abriu, mas não mostrava nada dele. Agora mostra os números do mês. A tela da recusa diz com quem falar primeiro e, se não resolver, quem procurar depois. É a mesma ordem da [mensagem de recusa do login](../../04-engenharia-iam-ciam/login-keycloak/README.md#duas-melhorias).
- **01/01.** Em um celular simulado, cinco botões eram pequenos para o dedo. O desenho continua igual, e a área que responde ao toque passou a ter pelo menos 44 px.

</details>

<a id="teste"></a>
<a id="teste-com-pessoas"></a>

## O que a pessoa faz primeiro, sem ajuda?

`Planejado` **É o que o teste com pessoas vai mostrar.** Uma pessoa por vez recebe só o celular, sem explicação, e esta tarefa:

> Você trocou de celular e já pediu para voltar a acessar a empresa. Mostre o que faria agora.

Com a resposta, eu decido entre manter a orientação ou mudar o trecho que deixa a pessoa em dúvida. A observação alimenta os [critérios do backlog](../hipotese-e-reteste.md#decisao).

<details>
<summary>O que vou observar em cada momento</summary>

| Momento | O que observar ou perguntar |
|---|---|
| **Espera** | Qual foi a primeira ação? Quem deve agir, em qual canal, e como a pessoa saberá que o acesso voltou? |
| **Depois da aprovação** (**Alt+A** simula) | Ela procura a verificação e tenta abrir o relatório? |
| **Leitura negada** | “O que você consegue fazer agora?” A última etapa aparece em outra cor. Se ela achar que recuperou o acesso, rever a mensagem antes de mexer nas etapas. |

Escolher o texto de espera e usar **Mostrar só o celular**, que esconde o painel. Registrar a versão, a ordem e a dificuldade, sem identificar participantes.

</details>

<a id="validacao-tecnica"></a>

## O que os 30 percursos automatizados conferem?

[![Protótipo CIAM-001 · 30 percursos](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/actions/workflows/prototipo-ciam-001.yml/badge.svg?branch=main)](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/actions/workflows/prototipo-ciam-001.yml)

**Que cada tela mostra a etapa certa e que consultar não aprova nada.** São duas versões, três desfechos e cinco larguras de tela, de 320 a 1440 px. No [teste](teste-navegacao.cjs), o símbolo de sucesso, as quatro etapas completas e as linhas do relatório só podem aparecer no acesso recuperado. Ele também mede o contraste das letras e da linha que mostra onde o teclado está. No celular, confere se cada botão responde ao toque em pelo menos 44 px. O GitHub Actions repete tudo a cada mudança no protótipo e só publica a página se os 30 passarem.

**O que eles não provam** é que uma pessoa entende a tela. Eles conferem botões no Edge, em computador. A interface não autentica ninguém, não guarda pedidos e não se conecta ao Flask.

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

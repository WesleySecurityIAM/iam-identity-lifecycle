# O que a tela diz em cada momento da recuperação?

Parte 1 · **Produto**

**De quem é a vez e o que falta fazer.** O sinal de sucesso só aparece quando o relatório abre no celular novo.

**[Testar o protótipo no navegador](https://wesleysecurityiam.github.io/iam-identity-lifecycle/)** · Funciona no computador e no celular, sem instalação nem conta. A marca CIAM-001 e os dados são fictícios.

<details>
<summary><b>Como percorrer as telas em três passos?</b></summary>

<br>

1. No painel, escolha um final ou um texto de espera. A tela aparece no celular na hora.
2. Para seguir o pedido inteiro, use **Ver desde o começo** e **Solicitar recuperação**. Consulte o andamento, use **Simular aprovação externa** e consulte de novo. Em tela estreita, a aprovação fica logo abaixo do celular.
3. Selecione **Continuar recuperação** e **Simular verificação**. Se a verificação passar, tente **Abrir Relatório A**.

Para usar sem internet, [baixe o ZIP](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/raw/refs/heads/main/00-CIAM-001/01-produto-e-experiencia/prototipo/CIAM-001.zip), extraia e abra `index.html`.

</details>

<a id="espera"></a>
<a id="qual-mensagem-de-espera-deixa-claro-quem-aprova"></a>

## “Enviei o pedido. E agora?”

**Agora a vez é da empresa, e só a proposta diz isso.** Na versão inicial, a tela não conta quem aprova, e o botão parece avançar o pedido. Nas duas, a regra de aprovação é a mesma.

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="espera-lado-a-lado-celular.png">
    <img src="espera-lado-a-lado.png" width="760" alt="As duas telas de espera, lado a lado. Na versão inicial, o título é Pedido em análise e o botão é Continuar recuperação. Ela não diz quem aprova, e o botão parece avançar o pedido. Na proposta para teste, o título é Aguardando liberação, e o texto diz que um representante da Empresa A precisa liberar o pedido em um computador habilitado. O botão é Consultar andamento, que descreve o que o toque faz.">
  </picture>
</p>

A proposta veio da IA. [Veja como conferi o texto antes de aceitar](../avaliacao-da-ia.md).

<a id="aprovado"></a>
<a id="o-que-a-tela-diz-depois-da-aprovação"></a>

## “A empresa aprovou. Já acabou?”

**Ainda não. Falta confirmar a identidade, e a vez é do operador.** A tela antiga usava o mesmo sinal de sucesso do final. A nova diz o que falta.

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="aprovado-antes-e-agora-celular.png">
    <img src="aprovado-antes-e-agora.png" width="760" alt="A mesma etapa, antes e agora. Antes, o título era Pedido aprovado, com um sinal de certo, e os dois diziam que tinha acabado. Agora, o título é Falta um passo: confirme sua identidade, e o texto diz que a próxima ação é do operador, neste celular. Nas duas, um aviso diz que o acesso ainda está bloqueado.">
  </picture>
</p>

<a id="desfechos"></a>
<a id="o-que-a-pessoa-pode-fazer-em-cada-desfecho"></a>

## “Confirmei quem sou. O que acontece agora?”

**Há três finais, e cada tela diz o que fazer.** Só o primeiro devolve o acesso.

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="como-termina-celular.png">
    <img src="como-termina.png" width="760" alt="O que a pessoa pode fazer em cada final. Um, o relatório abriu: as quatro etapas estão completas, e está pronto. Dois, a verificação falhou: o botão Tentar novamente aparece, e ela pode tentar de novo. Três, a leitura foi recusada: a tela orienta a falar com a pessoa responsável pelos acessos da Empresa A e informar o pedido REC-001.">
  </picture>
</p>

<a id="banco"></a>

## “A confirmação falhou de novo. E agora?”

**A vez passa a ser do banco, e só a proposta diz isso.** Hoje, a ajuda manda procurar a empresa, mas quem confere a identidade é o banco. A tela nova ainda não está no protótipo.

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="vez-do-banco-celular.png">
    <img src="vez-do-banco.png" width="760" alt="A confirmação falhou de novo. E agora? Hoje, a tela diz Verificação sem sucesso e manda tentar de novo ou pedir ajuda. Na proposta, a tela diz Seu pedido está em análise no banco, com resposta em até 3 dias úteis e sem precisar enviar outro pedido até lá. Nas duas, o acesso continua bloqueado.">
  </picture>
</p>

- **De onde vem o prazo:** do [iToken para empresas](https://www.itau.com.br/atendimento-itau/para-empresas/itoken/quais-sao-os-tipos-de-itoken-e-como-faco-o-cadastro), no pedido que o representante envia por formulário.
- **Falta decidir com a Engenharia:** no servidor, o pedido vence em minutos, e a análise leva dias.
- **Sinal de que ajudou:** menos pedidos repetidos.

<a id="teste"></a>
<a id="o-que-a-pessoa-faz-primeiro-sem-ajuda"></a>
<a id="teste-com-pessoas"></a>

## O que falta descobrir?

**Se outra pessoa entende as telas sem ajuda.** `Planejado` É o que o [teste com pessoas](../teste-com-pessoas.md) vai mostrar.

<details>
<summary><b>O que o uso mostrou, e o que mudou nas telas?</b></summary>

<br>

- **21/12.** A tela da aprovação deixou de usar o sinal de sucesso da tela final.
- **22/12.** Na página publicada, escolher um final ou um texto parecia não fazer nada, porque a mudança só aparecia etapas depois. Os 30 percursos passavam, pois sempre seguiam o caminho completo. A tela agora muda na hora, e o teste confere cada escolha.
- **31/12.** A tela final dizia que o relatório abriu, mas não mostrava nada dele. Agora mostra os números do mês. A tela da recusa diz com quem falar primeiro e, se não resolver, quem procurar depois. É a mesma ordem da [mensagem de recusa do login](../mensagem-de-recusa.md).
- **01/01.** Em um celular simulado, cinco botões eram pequenos para o dedo. O desenho continua igual, e a área que responde ao toque passou a ter pelo menos 44 px.

</details>

<a id="validacao-tecnica"></a>
<a id="o-que-os-30-percursos-automatizados-conferem"></a>

<details>
<summary><b>Para a equipe técnica: o que os 30 percursos automáticos conferem?</b></summary>

<br>

[![Protótipo CIAM-001 · 30 percursos](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/actions/workflows/prototipo-ciam-001.yml/badge.svg?branch=main)](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/actions/workflows/prototipo-ciam-001.yml)

**Que cada tela mostra a etapa certa e que consultar não aprova nada.** São duas versões, três finais e cinco larguras de tela, de 320 a 1440 px. No [teste](teste-navegacao.cjs), o sinal de sucesso, as quatro etapas completas e as linhas do relatório só podem aparecer no acesso recuperado. Ele também mede o contraste das letras e da linha que mostra onde o teclado está. No celular, confere se cada botão responde ao toque em pelo menos 44 px. O GitHub Actions repete tudo a cada mudança no protótipo e só publica a página se os 30 passarem.

**O que eles não provam** é que uma pessoa entende a tela. A interface não autentica ninguém, não guarda pedidos e não se conecta ao Flask. No servidor, a troca de celular e a perda de vínculo foram testadas em separado, e não no mesmo pedido.

**Como repetir.** Em uma cópia do repositório, com Node.js e Microsoft Edge instalados, abra a pasta que contém [index.html](index.html) e [teste-navegacao.cjs](teste-navegacao.cjs). O ZIP de demonstração inclui apenas a interface.

```sh
npm install --no-save --no-package-lock --ignore-scripts playwright@1.62.1
node teste-navegacao.cjs
```

A execução de referência usou Node.js 24.24.0, a mesma versão fixada no [workflow](../../../.github/workflows/prototipo-ciam-001.yml). Não houve erro de script nem requisição externa.

</details>

**Continue:** [onde cada pedido parou?](../../02-dados-e-desempenho/aprovacoes-sem-retomada.md) · [voltar ao portfólio](../../../README.md#produto-e-indicadores)

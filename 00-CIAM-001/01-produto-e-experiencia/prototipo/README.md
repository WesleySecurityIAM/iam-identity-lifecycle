# O que a tela diz em cada momento da recuperação?

Parte 1 · **Produto**

**De quem é a vez e o que falta fazer.** O sinal de sucesso só aparece quando o relatório abre no celular novo.

**[Testar o protótipo no navegador](https://wesleysecurityiam.github.io/iam-identity-lifecycle/)** · No painel, escolha um final, e a tela aparece na hora. A marca CIAM-001 e os dados são fictícios.

<a id="espera"></a>
<a id="qual-mensagem-de-espera-deixa-claro-quem-aprova"></a>

## “Enviei o pedido. E agora?”

**Agora a vez é da empresa, e só a proposta diz isso.**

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

**Ainda não. Falta confirmar a identidade, e a vez é do operador.**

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

- **O prazo** é o que o [Itaú Empresas publica](https://www.itau.com.br/atendimento-itau/para-empresas/itoken/quais-sao-os-tipos-de-itoken-e-como-faco-o-cadastro) para o representante que envia um formulário.
- **Falta decidir com a Engenharia:** no servidor, o pedido vence em minutos, e a análise leva dias.
- **Sinal de que ajudou:** menos pedidos repetidos.

<a id="teste"></a>
<a id="o-que-falta-descobrir"></a>
<a id="o-que-a-pessoa-faz-primeiro-sem-ajuda"></a>
<a id="teste-com-pessoas"></a>
<a id="validacao-tecnica"></a>
<a id="o-que-os-30-percursos-automatizados-conferem"></a>

## Como sei que as telas seguem a ordem certa?

**Um programa usa o protótipo como o operador usaria, em 30 percursos.** São duas versões da espera, três finais e cinco tamanhos de tela. Consultar não pode aprovar nada, e o sucesso só pode aparecer com o relatório aberto.

**Um erro só apareceu no uso.** Escolher um final no painel parecia não fazer nada, e os 30 percursos passavam. Hoje, o teste confere cada escolha.

**Falta ver se outra pessoa entende sem ajuda.** `Planejado` É o que o [teste com pessoas](../teste-com-pessoas.md) vai mostrar.

<details>
<summary><b>Para a equipe técnica: como repetir os 30 percursos?</b> Com Node.js e Microsoft Edge.</summary>

<br>

[![Protótipo CIAM-001 · 30 percursos](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/actions/workflows/prototipo-ciam-001.yml/badge.svg?branch=main)](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/actions/workflows/prototipo-ciam-001.yml)

O GitHub Actions repete os 30 quando o protótipo muda e só publica a página se todos passarem. Para rodar no seu computador, baixe o repositório e abra esta pasta no terminal:

```sh
npm install --no-save --no-package-lock --ignore-scripts playwright@1.62.1
node teste-navegacao.cjs
```

[O teste](teste-navegacao.cjs) também confere se tudo cabe na tela, de 320 a 1440 px. As letras precisam ter contraste, e cada botão do celular, pelo menos 44 px para o toque.

**Para usar sem internet,** [baixe o ZIP](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/raw/refs/heads/main/00-CIAM-001/01-produto-e-experiencia/prototipo/CIAM-001.zip), extraia e abra `index.html`.

**Limite.** A interface é uma simulação. Não autentica ninguém, não guarda pedidos e não se conecta ao Flask.

</details>

**Continue:** [onde cada pedido parou?](../../02-dados-e-desempenho/aprovacoes-sem-retomada.md) · [voltar ao portfólio](../../../README.md#produto-e-indicadores)

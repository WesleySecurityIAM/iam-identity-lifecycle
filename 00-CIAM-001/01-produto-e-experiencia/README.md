# Quem age em cada etapa da recuperação?

[Capítulo 1](../../README.md#produto-e-indicadores) · **Jornada digital no celular**

**O pedido passa por duas pessoas e dois canais.** O operador pede no celular novo. Um representante da empresa libera no computador. Depois, o operador volta ao celular para concluir. Se a tela não mostrar de quem é a vez, ele pode insistir sem precisar ou parar achando que já acabou.

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="mapa-da-jornada-celular.svg">
    <img src="mapa-da-jornada.svg" alt="De quem é a vez em cada etapa. Um, pedido: o operador pede a recuperação no celular novo. Dois, aprovação: o representante avalia e libera o pedido no computador, enquanto o operador só consulta o andamento. Três, verificação: o operador confirma a identidade no celular novo, e o relatório ainda não abre. Quatro, acesso: o operador abre o relatório. Só aqui o acesso foi recuperado.">
  </picture>
</p>

**Por que não liberar o celular novo na hora?** Porque a senha pode estar com outra pessoa. Se ela bastasse, quem a descobrisse abriria o relatório em qualquer celular. Por isso, alguém da empresa confere o pedido, e o operador confirma quem é. O preço dessa proteção é a espera, e a tela precisa explicá-la.

<a id="aprovacao"></a>

## Do pedido à primeira leitura

| Etapa, quem age e onde | O que o operador precisa saber |
|---|---|
| **1. Pedido**<br>O operador inicia o pedido no celular novo, sem o antigo. | O pedido foi registrado. O relatório ainda está protegido. |
| **2. Aprovação**<br>Um representante com poder de aprovação, a **alçada**, avalia o pedido em computador habilitado. | Dá para consultar o andamento. Tocar de novo no botão não aprova o pedido. |
| **3. Verificação**<br>O operador volta ao celular para [verificar a identidade](prototipo/README.md#aprovado). | Ainda falta um passo. Se a verificação falhar, o celular novo continua bloqueado. |
| **4. Acesso**<br>O operador abre o relatório e o servidor confere a permissão para aquela empresa. | Só a primeira leitura autorizada confirma a recuperação neste exercício. |

## O que esse mapa ajuda a decidir

**A empresa já aprovou este pedido?** É a primeira pergunta diante do relato “não consigo acessar”, porque a resposta muda o que investigar.

- **Ainda não.** A dúvida está na espera. A proposta é [testar uma orientação que diga quem aprova e onde](hipotese-e-reteste.md).
- **Já aprovou.** Mudar a tela de espera não resolve. Eu procuraria [a última etapa registrada daquele pedido](../02-dados-e-desempenho/aprovacoes-sem-retomada.md), porque uma falha de verificação e um evento ausente pedem ações diferentes.

Para Engenharia, o mesmo mapa mostra de quem o servidor precisa conferir a permissão: [do representante, ao aprovar](../04-engenharia-iam-ciam/alcada-na-confirmacao.md), e [do operador, ao ler](../04-engenharia-iam-ciam/autorizacao-por-empresa.md).

<a id="referencias"></a>

## De onde veio o caso e o que é escolha minha

O atendimento do Itaú Empresas descreve a [passagem do celular do operador para o computador do representante](https://www.itau.com.br/atendimento-itau/para-empresas/itoken/quais-sao-os-tipos-de-itoken-e-como-faco-o-cadastro) e a [alçada exigida para liberar o iToken](https://www.itau.com.br/atendimento-itau/para-empresas/itoken/consigo-gerenciar-todos-os-aplicativos-e-itokens-nos-computadores-habilitados).

**Dizer o que falta também é regra no Open Finance.** Quando uma pessoa pede e outra autoriza pela empresa, o [Banco Central](https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Instru%C3%A7%C3%A3o%20Normativa%20BCB&numero=760) exige que todos saibam com clareza as etapas para concluir. A norma trata do compartilhamento de dados e serviços, e não da troca de celular.

<details>
<summary>Como cada banco libera o celular novo, e por que protegi até a consulta</summary>

**Quem libera o celular novo da empresa?** Depende do banco. No Itaú Empresas, no [Santander](https://www.santander.com.br/blog/seus-negocios/id-santander-para-empresas/) e no [Banco do Brasil](https://www.bb.com.br/site/pro-seu-negocio/seguranca/liberacao-de-dispositivos/), alguém da empresa pode liberar. No [Bradesco](https://seguranca.bradesco/seguranca-informacao/dispositivos-de-seguranca) e no [BTG](https://empresas.btgpactual.com/duvidas-frequentes), a própria pessoa ativa o celular com senha e rosto. Este caso estuda o primeiro caminho, em que o operador pode ficar parado à espera de outra pessoa.

**O que volta a funcionar neste caso?** A consulta a um relatório, e não o pagamento. Aqui, nem a consulta abre sem o celular liberado. O BTG segue uma [regra parecida](https://empresas.btgpactual.com/seguranca), e no [Banpará](https://www.banpara.b.br/sic-pa/faq/) dá para consultar sem essa liberação. No Banco do Brasil, o celular liberado por SMS ou pelo computador ainda passa um período com limite reduzido.

No Itaú Empresas, o [acesso básico permite consultas apenas com a senha](https://www.itau.com.br/atendimento-itau/para-empresas/acessos/quais-as-diferencas-do-acesso-basico-e-completo-no-login-itau). O acesso completo exige o iToken e respeita as permissões do perfil do operador. Neste laboratório, escolhi proteger também a leitura do relatório. Assim, dá para investigar como o celular autorizado e o vínculo com a empresa afetam a volta do acesso.

As páginas dos bancos são públicas e foram consultadas em 22/12/2026.

</details>

O caso é independente. Alçada simples, verificação simulada, troca dos aparelhos, prazo de 15 minutos, uso único e leitura do relatório como sinal de retomada são escolhas deste laboratório. O protótipo mostra a visão do operador, e a aprovação externa é simulada.

**Continue:** [as telas de cada momento](prototipo/README.md) · [voltar ao portfólio](../../README.md#produto-e-indicadores)

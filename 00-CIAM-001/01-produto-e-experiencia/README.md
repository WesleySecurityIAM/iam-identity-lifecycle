# Quem age em cada etapa da recuperação?

**O pedido passa por duas pessoas e dois canais.** O operador pede no celular novo. Um representante da empresa libera no computador. Depois, o operador volta ao celular para concluir. Se a tela não mostrar de quem é a vez, ele pode insistir sem precisar ou parar achando que já acabou.

<a id="aprovacao"></a>

## Do pedido à primeira leitura

| Momento | Quem age e onde | O que o operador precisa saber |
|---|---|---|
| **1. Solicitação** | O operador inicia o pedido no celular novo, sem o antigo. | O pedido foi registrado. O relatório ainda está protegido. |
| **2. Espera** | Um representante com poder de aprovação, a **alçada**, avalia o pedido em computador habilitado. | Dá para consultar o andamento. Tocar de novo no botão não aprova o pedido. |
| **3. Após a aprovação** | O operador volta ao celular para [verificar a identidade](prototipo/README.md#aprovado). | Ainda falta um passo. Se a verificação falhar, o celular novo continua bloqueado. |
| **4. Retomada** | O operador abre o relatório e o servidor confere a permissão para aquela empresa. | Só a primeira leitura autorizada confirma a recuperação neste exercício. |

## O que esse mapa ajuda a decidir

**A empresa já aprovou este pedido?** É a primeira pergunta diante do relato “não consigo acessar”, porque a resposta muda o que investigar.

- **Ainda não.** A dúvida está na espera. A proposta é [testar uma orientação que diga quem aprova e onde](hipotese-e-reteste.md).
- **Já aprovou.** Mudar a tela de espera não resolve. Eu procuraria [a última etapa registrada daquele pedido](../02-dados-e-desempenho/aprovacoes-sem-retomada.md), porque uma falha de verificação e um evento ausente pedem ações diferentes.

Para Engenharia, o mesmo mapa mostra de quem o servidor precisa conferir a permissão: [do representante, ao aprovar](../04-engenharia-iam-ciam/alcada-na-confirmacao.md), e [do operador, ao ler](../04-engenharia-iam-ciam/autorizacao-por-empresa.md).

<a id="referencias"></a>

## De onde veio o caso e o que é escolha minha

O atendimento do Itaú Empresas descreve a [passagem do celular do operador para o computador do representante](https://www.itau.com.br/atendimento-itau/para-empresas/itoken/quais-sao-os-tipos-de-itoken-e-como-faco-o-cadastro) e a [alçada exigida para liberar o iToken](https://www.itau.com.br/atendimento-itau/para-empresas/itoken/consigo-gerenciar-todos-os-aplicativos-e-itokens-nos-computadores-habilitados).

O caso é independente. Alçada simples, verificação simulada, troca dos aparelhos, uso único e leitura do relatório como sinal de retomada são escolhas deste laboratório. O protótipo mostra a visão do operador, e a aprovação externa é simulada.

**Continue:** [as telas de cada momento](prototipo/README.md) · [voltar ao portfólio](../../README.md#produto-e-indicadores)

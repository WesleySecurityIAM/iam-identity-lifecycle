# Em que etapa o operador ficou sem acesso?

O operador precisa consultar um relatório depois de trocar de celular. **A empresa já aprovou este pedido?** Essa pergunta define se a orientação deve ajudar a acompanhar a espera ou a retomar uma solicitação já liberada.

O mapa abaixo liga cada tela a uma pessoa e a uma ação. Para Produto, isso ajuda a escolher a instrução certa. Para Engenharia, identifica de quem o servidor precisa verificar a permissão em cada etapa.

- **Já aprovou.** [Seguir o pedido até a verificação e a leitura](../02-dados-e-desempenho/aprovacoes-sem-retomada.md). Um registro de falha e a ausência de um evento pedem ações diferentes.
- **Ainda está pendente.** [Comparar as duas mensagens de espera](prototipo/README.md#espera). Observar se o operador reconhece quem precisa agir antes de tentar continuar.

<a id="aprovacao"></a>

## Do pedido à primeira leitura

| Momento | Quem age e onde | O que o operador precisa saber |
|---|---|---|
| 1. Solicitação | O operador inicia o pedido no celular novo, sem o antigo. | O pedido foi registrado. O relatório ainda está protegido. |
| 2. Espera | Um representante com poder de aprovação, a **alçada**, avalia o pedido em computador habilitado. | O operador pode consultar o andamento. Tocar de novo no botão não aprova o pedido. |
| 3. Após a aprovação | O operador volta ao celular para [verificar a identidade](prototipo/README.md#aprovado). | Se a verificação falhar, o novo aparelho continua bloqueado. |
| 4. Retomada | O operador abre o relatório e o servidor confere a permissão para aquela empresa. | Só a primeira leitura autorizada confirma a recuperação neste exercício. |

## O que priorizar

Para o relato de quem já recebeu a aprovação, investigaria primeiro **a última etapa registrada para aquele pedido**. Uma mudança na tela anterior pode orientar melhor a espera, mas não resolve uma falha de verificação. A [regra de conclusão](../02-dados-e-desempenho/README.md) permite medir se o operador voltou a trabalhar.

Para quem ainda aguarda, a proposta é [testar uma orientação mais específica](hipotese-e-reteste.md). A decisão sobre o texto depende de observar a primeira ação da pessoa.

<a id="referencias"></a>

## Referência pública e recorte do laboratório

O atendimento do Itaú Empresas descreve a [passagem do celular do operador para o computador do representante](https://www.itau.com.br/atendimento-itau/para-empresas/itoken/quais-sao-os-tipos-de-itoken-e-como-faco-o-cadastro) e a [alçada exigida para liberar o iToken](https://www.itau.com.br/atendimento-itau/para-empresas/itoken/consigo-gerenciar-todos-os-aplicativos-e-itokens-nos-computadores-habilitados).

O caso é independente. Alçada simples, verificação simulada, troca dos aparelhos, uso único e leitura do relatório como sinal de retomada são escolhas deste laboratório. O protótipo mostra a visão do operador. A aprovação externa é simulada pelo facilitador.

Para conferir se o sistema reconhece a autoridade de quem aprova, [compare a abertura e a confirmação do pedido no Flask](../04-engenharia-iam-ciam/alcada-na-confirmacao.md).

[Voltar à investigação de Produto](../../README.md#produto-e-indicadores)

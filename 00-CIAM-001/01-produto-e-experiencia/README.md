# Quem precisa agir para o operador voltar a trabalhar?

**O operador pode pedir a recuperação sem o celular antigo. Ele depende de outra pessoa para liberar a próxima etapa.** O desafio é explicar essa passagem entre canais e orientar o retorno ao celular.

[Ver o protótipo](prototipo/README.md) · [Baixar a simulação (ZIP)](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/raw/refs/heads/main/00-CIAM-001/01-produto-e-experiencia/prototipo/CIAM-001.zip)

<a id="aprovacao"></a>

## Do pedido à primeira leitura

| Momento | Quem age e onde | O que o operador precisa saber |
|---|---|---|
| 1. Solicitação | O operador inicia a recuperação no celular novo. | O pedido foi registrado. O relatório ainda está protegido. |
| 2. Espera | Um representante com poder de aprovação, a **alçada**, avalia o pedido em computador habilitado. | O operador pode consultar o andamento. Tocar de novo no botão não aprova o pedido. |
| 3. Aprovação | O operador volta ao celular para verificar a identidade. | Se a verificação falhar, o novo aparelho continua bloqueado. |
| 4. Retomada | O operador abre o relatório e o servidor confere a permissão para aquela empresa. | Só a primeira leitura autorizada confirma a recuperação neste exercício. |

**O que investigar primeiro.** Se a pessoa ainda aguarda a empresa, testar se a [mensagem de espera](prototipo/README.md#espera) orienta a ação. Se já houve aprovação, localizar a verificação e a primeira leitura pelo mesmo pedido. Sem desfecho registrado, conferir a coleta antes de atribuir a dificuldade à tela.

[Hipótese e critérios de aceite](hipotese-e-reteste.md) · [Avaliação do texto sugerido pela IA](avaliacao-da-ia.md)

<a id="referencias"></a>

## Referência pública e recorte do laboratório

O atendimento do Itaú Empresas descreve a [passagem do celular do operador para o computador do representante](https://www.itau.com.br/atendimento-itau/para-empresas/itoken/quais-sao-os-tipos-de-itoken-e-como-faco-o-cadastro) e a [alçada exigida para liberar o iToken](https://www.itau.com.br/atendimento-itau/para-empresas/itoken/consigo-gerenciar-todos-os-aplicativos-e-itokens-nos-computadores-habilitados).

O caso é independente. Alçada simples, verificação simulada, troca dos aparelhos, uso único e leitura do relatório como sinal de retomada são escolhas deste laboratório. O protótipo mostra a visão do operador. A aprovação externa é simulada pelo facilitador.

[CIAM-001](../README.md) · [Portfólio](../../README.md)

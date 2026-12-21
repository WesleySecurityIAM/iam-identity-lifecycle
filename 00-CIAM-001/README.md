# CIAM-001 · Recuperação de acesso PJ

**“Troquei de celular. O representante já aprovou, mas continuo sem acesso.”** Este relato fictício orienta o laboratório. O objetivo é localizar onde o operador parou, indicar o próximo passo e impedir a leitura de dados de outra empresa.

No protótipo, a pessoa pede a recuperação pelo celular. Na simulação do servidor, a aprovação permite verificar a identidade. A recuperação só termina quando o operador consegue abrir o relatório certo no aparelho novo.

**[Ver as telas e os três desfechos](01-produto-e-experiencia/prototipo/README.md)** · [Baixar o protótipo (ZIP)](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/raw/refs/heads/main/00-CIAM-001/01-produto-e-experiencia/prototipo/CIAM-001.zip) · [Ir à engenharia](#critérios-de-aceite-e-provas)

<a id="problema-e-hipótese"></a>

## 01 · Produto e experiência

| Entrega | Pergunta que orienta a decisão |
|---|---|
| [Problema e jornada do operador](01-produto-e-experiencia/README.md) | O que o operador pode fazer no celular e o que depende da empresa? |
| [Protótipo e teste de compreensão](01-produto-e-experiencia/prototipo/README.md) | Quem deve agir durante a espera? Duas versões disponíveis. Teste com participante pendente. |
| [Hipótese e reteste da mensagem de espera](01-produto-e-experiencia/hipotese-e-reteste.md) | Quando mudar a orientação e quando investigar a verificação ou a leitura? |
| [Avaliação do texto sugerido pela IA](01-produto-e-experiencia/avaliacao-da-ia.md) | O botão descreve o que o sistema permite? Revisão humana pendente. |

<a id="indicadores-da-jornada"></a>

## 02 · Dados e desempenho

[Indicadores de login e recuperação · regras de cálculo](02-dados-e-desempenho/README.md) · [Aprovações sem retomada · quatro tentativas](02-dados-e-desempenho/aprovacoes-sem-retomada.md)

Quatro tentativas sintéticas mostram como uma falha, um evento ausente e uma janela em aberto mudam a leitura dos dados. As próximas entregas são a [análise de dois períodos no Excel](02-dados-e-desempenho/README.md#excel) e a [reconciliação em SQL](02-dados-e-desempenho/README.md#sql).

## 03 · Comunicação executiva

[Plano da apresentação de três slides](03-comunicacao-executiva/README.md) · A apresentação em PowerPoint depende da análise dos períodos e da decisão sobre a hipótese.

<a id="dispositivos-pj"></a>
<a id="critérios-de-aceite-e-provas"></a>

## 04 · [Engenharia IAM/CIAM](04-engenharia-iam-ciam/README.md)

| Prova | Resultado e alcance |
|---|---|
| [Arquitetura · do login OIDC à leitura](04-engenharia-iam-ciam/arquitetura-oidc.md) | O navegador conduz o login. O Flask troca o código com o Keycloak e decide cada leitura. |
| [Login com Keycloak e Flask](login-clientes/README.md) | No navegador, o operador A entrou e leu o relatório A. L02 e L03 têm registros parciais. L04 segue pendente nesse ambiente. |
| [Autorização por empresa e perda de vínculo](04-engenharia-iam-ciam/autorizacao-por-empresa.md) | Na sessão simulada, a retirada do vínculo mudou a leitura de `200` para `403`. |
| [Alçada do representante na confirmação](04-engenharia-iam-ciam/alcada-na-confirmacao.md) | Perder a autorização entre abrir e confirmar manteve o pedido pendente. |
| [Gestão de dispositivos · troca de celular](04-engenharia-iam-ciam/troca-de-aparelho.md) | Após a troca simulada, o antigo perdeu a leitura e o novo recebeu o relatório. |
| [Recuperação e uso único do pedido](04-engenharia-iam-ciam/recuperacao-e-uso-unico.md) | A primeira leitura concluiu o pedido. O servidor recusou a repetição com `409`. |
| [Matriz automatizada e reprodução dos 12 testes](recuperacao-pj/README.md) | 12 de 12 cenários passaram com sessões preparadas no cliente de testes do Flask. |

<a id="referências-públicas-e-escolhas-do-laboratório"></a>
<a id="próximos-testes-da-jornada-pj"></a>
<a id="roteiro-das-provas"></a>

**Escopo.** O [contexto público e as escolhas do laboratório](01-produto-e-experiencia/README.md#referencias) delimitam a simulação. O protótipo, o CSV, o login OIDC e a matriz local são provas independentes. A recuperação completa com login integrado continua em aberto.

<details>
<summary>Próximas verificações e limites</summary>

- Testar o início sem o celular antigo, a legibilidade da espera e a compreensão do operador. Conferir se o representante identifica o pedido, o aparelho e o efeito de aprovar. A tela completa do representante, a expiração e o cancelamento ficam fora da demonstração atual.
- Reconciliar as duas taxas por período e aparelho, registrar a decisão humana sobre o texto e preparar a apresentação.
- Concluir o [reteste de navegador](login-clientes/README.md#próxima-verificação) e reproduzir uma decisão de acesso sem assistência de IA.

</details>

[Portfólio](../README.md) · [Índice de evidências](../evidencias/README.md)

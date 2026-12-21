# CIAM-001 · Recuperação de acesso PJ após troca de celular

**A empresa aprovou o pedido. O operador já consegue voltar a trabalhar?** Neste laboratório, a resposta depende da primeira leitura autorizada do relatório no aparelho novo. O representante aprova no computador. O operador verifica a identidade e tenta abrir o relatório no celular.

[Ver a jornada do operador](01-produto-e-experiencia/README.md) · [Comparar os desfechos no celular](01-produto-e-experiencia/prototipo/README.md#desfechos) · [Reproduzir a matriz em Python](recuperacao-pj/README.md#como-reproduzir)

<a id="problema-e-hipótese"></a>
<a id="indicadores-da-jornada"></a>

## Produto · Qual problema investigar primeiro?

Na [amostra de eventos fictícios](02-dados-e-desempenho/aprovacoes-sem-retomada.md), três dos quatro pedidos tiveram 15 minutos completos de observação. Todos os três foram aprovados. Apenas REC-B registrou a retomada no prazo.

| Último registro | Decisão para a jornada | Como conferir |
|---|---|---|
| REC-A · Verificação sem sucesso | Investigar a falha e verificar se o operador sabe como tentar novamente. | [Comparar falha e sucesso na verificação](04-engenharia-iam-ciam/recuperacao-e-uso-unico.md#verificacao) |
| REC-C · Aprovação | Conferir a coleta antes de classificar o caso como abandono ou bloqueio. | [Rastrear o evento pelo pedido](02-dados-e-desempenho/aprovacoes-sem-retomada.md#calculo) |
| REC-D · Janela ainda aberta | Aguardar o fim do prazo para incluir o pedido no cálculo. | [Regras de login e recuperação](02-dados-e-desempenho/README.md) |

**E se o pedido ainda estiver pendente?** Essa é uma pergunta separada. A [hipótese de Produto](01-produto-e-experiencia/hipotese-e-reteste.md) é que indicar quem aprova e oferecer “Consultar andamento” ajude o operador a entender a espera. A [comparação das telas](01-produto-e-experiencia/prototipo/README.md#espera) está pronta para o teste com participante.

<a id="dispositivos-pj"></a>
<a id="critérios-de-aceite-e-provas"></a>

## Engenharia · Qual regra protege cada etapa?

Na [matriz do Flask](recuperacao-pj/README.md#matriz-de-testes), os **12 cenários passaram com sessões simuladas**. Cada linha abaixo leva à regra, ao teste e ao resultado.

| Etapa | Resultado observado no laboratório |
|---|---|
| [Aprovação · A01–A04](04-engenharia-iam-ciam/alcada-na-confirmacao.md) | O servidor voltou a conferir a alçada ao confirmar. Sem alçada, o pedido permaneceu pendente. |
| [Troca do aparelho · D01](04-engenharia-iam-ciam/troca-de-aparelho.md) | O novo celular passou a ler e o antigo perdeu acesso mesmo com a sessão aberta. |
| [Leitura por empresa · L01–L04](04-engenharia-iam-ciam/autorizacao-por-empresa.md) | Após a retirada do vínculo, a sessão ainda identificava o operador A e o relatório ficou protegido. |
| [Retomada e uso único · V01–V03](04-engenharia-iam-ciam/recuperacao-e-uso-unico.md) | A verificação que falhou preservou os aparelhos. A aprovação de um pedido não liberou o segundo. |

**Integração observada.** O [login com Keycloak](login-clientes/README.md#resultados-no-navegador) identificou A e permitiu ler o relatório de A. O [diagrama OIDC](04-engenharia-iam-ciam/arquitetura-oidc.md) mostra onde o Flask vincula a identidade ao operador e decide a leitura.

<a id="próximos-testes-da-jornada-pj"></a>
<a id="roteiro-das-provas"></a>

## Próximas verificações

1. **Produto.** Observar a [primeira ação sem dar pistas](01-produto-e-experiencia/prototipo/README.md#teste), registrar a [decisão sobre a sugestão da IA](01-produto-e-experiencia/avaliacao-da-ia.md) e retestar a orientação.
2. **Dados.** [Comparar dois períodos no Excel e reconciliar os IDs em SQL](02-dados-e-desempenho/README.md#proximas-entregas). Levar o achado e a decisão para a [apresentação de três slides](03-comunicacao-executiva/README.md).
3. **Engenharia.** Completar as respostas de L02 e L03 e observar L04 na mesma sessão OIDC. [Consultar o roteiro e o alcance dos demais cenários](04-engenharia-iam-ciam/README.md#keycloak).

<a id="referências-públicas-e-escolhas-do-laboratório"></a>

**Limites.** O [contexto público e as escolhas do laboratório](01-produto-e-experiencia/README.md#referencias) delimitam o estudo. Protótipo, CSV, simulações e login OIDC são provas independentes. A recuperação integrada de ponta a ponta continua em aberto. A demonstração não inclui a tela completa do representante, expiração ou cancelamento.

[Portfólio](../README.md) · [Índice de evidências](../evidencias/README.md)

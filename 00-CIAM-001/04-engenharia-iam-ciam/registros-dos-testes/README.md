# Provas do CIAM-001 · Do pedido à primeira leitura

[Base técnica](../../../README.md#autorizacao-e-dispositivos) · **Registros dos testes**

<a id="provas-do-ciam-001--telas-e-registros-de-execução"></a>

**Que registro explica a etapa em que o operador parou?** Escolha a pergunta da jornada. A segunda coluna leva à tela ou à saída original dos testes. A terceira explica a decisão no código ou o comportamento a observar com a pessoa.

| Dúvida do operador | Evidência que permite investigar | O que a equipe pode decidir |
|---|---|---|
| Já pedi. Devo tocar de novo? | [Comparar os textos e botões de espera](tela-de-espera.md) | [Qual orientação testar para deixar claro quem age](../../01-produto-e-experiencia/hipotese-e-reteste.md) |
| Quem pode liberar meu pedido? | [Conferir a abertura, a confirmação e quem aprovou, em quatro testes](alcada.md) | [Quando revalidar o poder do representante](../alcada-na-confirmacao.md) |
| Troquei de aparelho. O antigo ainda funciona? | [Comparar quatro leituras nos dois celulares](aparelhos.md) | [Como conferir a retirada no aparelho anterior](../troca-de-aparelho.md) |
| Entrei. Posso acessar esta empresa? | [Comparar operador, relatório e vínculo, em quatro testes](vinculo.md) | [Quando investigar a permissão em vez de pedir outra entrada](../autorizacao-por-empresa.md) |
| Quando posso considerar o acesso recuperado? | [Seguir a verificação, a leitura e a repetição, em três testes](retomada.md) | [Como reconhecer a conclusão e evitar que um pedido libere outro](../recuperacao-e-uso-unico.md) |

**Do teste ao código:** [abertura e confirmação da aprovação](../testes-de-acesso/teste_aprovacao.py#L19-L51) · [comparação de duas sessões](../testes-de-acesso/primeiro_teste.py#L128-L157) · [consulta ao vínculo atual](../testes-de-acesso/primeiro_teste.py#L25-L47) · [primeira leitura](../testes-de-acesso/teste_verificacao.py#L46-L59) · [pedidos independentes](../testes-de-acesso/teste_aprovacao_por_pedido.py#L42-L71)

Os registros do Flask usam sessões simuladas. A tela de espera pertence ao protótipo independente. Para conferir o que foi observado com autenticação pelo provedor, [consulte os registros do navegador com Keycloak](../login-keycloak/README.md).

[Voltar à história do operador](../../README.md) · [Ver outros casos de identidade e acesso](../../../README.md#iam-corporativo)

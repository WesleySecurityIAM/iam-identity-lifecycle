# Qual mudança eu recomendaria primeiro à liderança?

[Capítulo 4](../../README.md#4-discovery-e-delivery-com-produto-e-tecnologia) · **Apresentação para a liderança** · `Planejado` PowerPoint

**Hoje, conferir a medição antes de mudar a tela.** Na [amostra de quatro pedidos fictícios](../02-dados-e-desempenho/aprovacoes-sem-retomada.md), um pedido não tem registro depois da aprovação. Eu procuraria primeiro esse registro no servidor. Se o relatório abriu e o registro se perdeu, a conta que justificaria a mudança está errada.

`Planejado` Três slides no PowerPoint, depois do [teste com pessoas](../01-produto-e-experiencia/prototipo/README.md#teste) e da comparação de dois períodos fictícios. Este é o roteiro.

| Slide | O que mostrar e que decisão ele apoia |
|---|---|
| **1. Onde o operador parou?** | Na [jornada entre celular e computador](../01-produto-e-experiencia/README.md), marcar o pedido, a aprovação, a verificação e a primeira leitura. Destacar a primeira dificuldade observada.<br>**Decisão:** orientar a espera, explicar a volta ao celular ou investigar uma recusa de leitura. |
| **2. Qual é o tamanho do problema?** | As [taxas calculadas no Excel](../02-dados-e-desempenho/README.md#excel) e [conferidas em SQL](../02-dados-e-desempenho/README.md#sql), em barras na mesma escala, com períodos, aparelhos, frações e diferença em pontos percentuais.<br>**Decisão:** qual grupo investigar e se a contagem é confiável. |
| **3. O que testar primeiro?** | Uma mudança, o comportamento esperado e a regra de autorização que precisa continuar valendo. Nas notas, a [avaliação da sugestão da IA](../01-produto-e-experiencia/avaliacao-da-ia.md).<br>**Decisão:** qual é o próximo teste e que resultado faria a equipe rever a escolha. |

## Exemplo de recomendação, se a hipótese se confirmar

Se a pessoa souber que precisa aguardar, mas achar que a aprovação já devolveu o acesso, eu testaria **a mensagem exibida logo após a aprovação**.

- **Produto.** Observar se a pessoa volta à verificação sem ajuda e só considera o acesso recuperado quando abre o relatório. Acompanhar a primeira leitura permitida no prazo.
- **Engenharia.** Repetir a [verificação com falha e com sucesso](../04-engenharia-iam-ciam/recuperacao-e-uso-unico.md#verificacao). A aprovação sozinha deve manter o celular novo pendente, e uma falha deve preservar os dois aparelhos.
- **Quando rever.** A pessoa seguiu as instruções e o servidor negou a leitura? Antes de mudar o texto outra vez, eu investigaria o [vínculo com a empresa](../04-engenharia-iam-ciam/autorizacao-por-empresa.md#vinculo) e o [aparelho autorizado](../04-engenharia-iam-ciam/troca-de-aparelho.md).

**Limite.** Uma observação ajuda a formular o próximo teste, e taxas sintéticas exercitam a análise. Nenhuma das duas estima o efeito em clientes reais.

**Continue:** [o que o login pelo Keycloak já comprovou no navegador?](../04-engenharia-iam-ciam/login-keycloak/README.md) · [voltar ao caso completo](../README.md#próximos-testes-da-jornada-pj)

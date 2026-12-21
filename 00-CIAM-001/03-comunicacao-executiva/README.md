# Comunicação executiva · Recuperação PJ

**Se a equipe puder fazer uma intervenção primeiro, vale mudar a orientação no celular ou investigar o que acontece depois da aprovação?** A apresentação em PowerPoint vai levar essa escolha à liderança de Produto. Para Engenharia IAM/CIAM, a proposta precisa indicar qual regra de acesso preservar e como conferir o resultado.

**O que já posso recomendar.** Na [amostra de quatro pedidos fictícios](../02-dados-e-desempenho/aprovacoes-sem-retomada.md), o REC-A registra falha de verificação e o REC-C termina na aprovação. Eu procuraria primeiro uma leitura do REC-C no servidor. Se a coleta perdeu esse evento, muda a contagem que usaria para justificar a intervenção.

## Como os três slides vão apoiar a decisão

A apresentação está planejada. Faltam o [teste com participante](../01-produto-e-experiencia/prototipo/README.md#teste) e a comparação de dois períodos fictícios. Abaixo está o roteiro.

| Slide | O que mostrar | Decisão que a evidência ajuda a tomar |
|---|---|---|
| 1 · Onde o operador parou? | Na [jornada entre celular e computador](../01-produto-e-experiencia/README.md), marcar o login, a aprovação, a verificação e a primeira leitura. Localizar a primeira dificuldade observada. | Escolher entre orientar a espera, explicar a volta ao celular ou investigar uma recusa de leitura. |
| 2 · Qual é a dimensão do problema no exercício? | Mostrar em barras na mesma escala as [taxas calculadas no Excel](../02-dados-e-desempenho/README.md#excel) e [conferidas em SQL](../02-dados-e-desempenho/README.md#sql). Incluir períodos, aparelhos, frações e diferença em pontos percentuais. | Identificar o grupo que merece investigação e informar se a contagem é confiável. |
| 3 · O que testar primeiro? | Propor uma mudança, o comportamento esperado do operador e a regra de autorização que precisa continuar válida. Registrar nas notas a [avaliação humana da sugestão da IA](../01-produto-e-experiencia/avaliacao-da-ia.md). | Escolher o próximo teste e combinar que resultado faria a equipe rever a escolha. |

## Exemplo de recomendação se a hipótese se confirmar

Se a pessoa souber que precisa aguardar, mas entender que a aprovação já devolveu o acesso, eu testaria **a mensagem exibida logo após a aprovação**.

- **Produto.** Observar se a pessoa volta à verificação sem ajuda e só considera o acesso recuperado quando abre o relatório. Acompanhar a primeira leitura permitida no prazo.
- **Engenharia.** Repetir a [verificação com falha e com sucesso](../04-engenharia-iam-ciam/recuperacao-e-uso-unico.md#verificacao). A aprovação sozinha deve manter o aparelho novo pendente. Uma falha deve preservar o estado dos dois aparelhos.
- **Quando rever a proposta.** Se a pessoa seguir as instruções e o servidor negar a leitura, investigar o [vínculo atual com a empresa](../04-engenharia-iam-ciam/autorizacao-por-empresa.md#vinculo) e o [aparelho autorizado](../04-engenharia-iam-ciam/troca-de-aparelho.md) antes de mudar o texto novamente.

Uma observação individual ajuda a formular o próximo teste. As taxas sintéticas exercitam a análise. Para estimar o efeito da mudança em clientes reais, seriam necessárias outras evidências.

[Voltar ao plano de validação da recuperação PJ](../README.md#próximos-testes-da-jornada-pj)

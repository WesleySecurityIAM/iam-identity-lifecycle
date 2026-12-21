# O operador entrou ou recuperou o acesso?

**Login e recuperação respondem a perguntas diferentes.** Uma pessoa pode entrar e receber uma negativa ao abrir o relatório de outra empresa. Nesse caso, o login funcionou e a aplicação protegeu o recurso.

| Indicador | Numerador | Base da taxa |
|---|---|---|
| Conclusão de login | Login concluído no prazo, mesmo se uma leitura posterior for recusada. | Logins iniciados com janela completa. |
| Conclusão de recuperação | Após aprovação e verificação, primeira leitura permitida do relatório no novo aparelho dentro do prazo. | Recuperações iniciadas com janela completa, inclusive as que aguardam aprovação. |

**Pedidos aprovados sem retomada.** Entre as recuperações com janela completa, contar os pedidos distintos com aprovação e sem leitura válida no prazo. Separar pelo último evento para saber o que investigar. Uma tentativa sem aprovação ainda entra no denominador da recuperação, mas fica fora desse recorte.

[Conferir a conta em quatro tentativas](aprovacoes-sem-retomada.md#calculo) · [Abrir o CSV](tentativas.csv). A amostra contém só recuperações. Os cenários do Flask ficam fora das duas taxas.

## Como tornar a comparação confiável

1. Fixar a janela de observação a partir do início. Usar a data de início em UTC para definir o período e o aparelho inicial para separar grupos. Manter eventos posteriores à meia-noite que ainda pertençam à janela.
2. Remover cópias idênticas pelo `event_id`. Se o mesmo ID tiver conteúdo divergente, investigar antes de fechar o resultado.
3. Contar cada `attempt_id` uma vez por jornada. Separar janelas em aberto. Com denominador zero, apresentar a taxa como indisponível.
4. Comparar períodos de mesma duração com a mesma regra de conclusão. Mostrar frações, taxas e variação em pontos percentuais. Conferir a proporção de aparelhos novos e conhecidos antes de interpretar a diferença.

<a id="proximas-entregas"></a>

## Próximas entregas

<a id="excel"></a>

A comparação exige uma base sintética com **as duas jornadas**, aparelhos novos e conhecidos e dois períodos. O exemplo de quatro pedidos serve para validar a contagem inicial.

**Excel · análise dos períodos.** Consolidar uma linha por tentativa, conferir a amostra à mão e comparar as duas jornadas por período e aparelho em tabela dinâmica. Identificar em que etapa a recuperação parou.

<a id="sql"></a>

**SQL · reconciliação.** Reproduzir as duas taxas no SQLite com o mesmo CSV. Comparar os IDs dos numeradores, denominadores e pedidos aprovados sem retomada nas duas ferramentas. Totais iguais podem esconder tentativas diferentes.

[Como decidir o próximo teste](../01-produto-e-experiencia/hipotese-e-reteste.md#decisao) · [Plano dos três slides](../03-comunicacao-executiva/README.md) · [Voltar a Produto](../../README.md#produto-e-indicadores)

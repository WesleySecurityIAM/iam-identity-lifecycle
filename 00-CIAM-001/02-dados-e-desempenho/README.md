# O operador entrou ou recuperou o acesso?

O operador pode entrar e ainda assim não conseguir consultar o relatório da empresa. Se a equipe medir apenas o login, essa dificuldade pode passar despercebida. Aqui defino o que contar em cada etapa e qual evento pedir à Engenharia para confirmar a retomada.

**Decisão de medição.** Uma recusa ao ler dados de outra empresa pode ser a proteção esperada. Classifico o login pela entrada e a recuperação pela primeira leitura válida no novo aparelho, vinculada ao pedido.

| Indicador | Numerador | Base da taxa |
|---|---|---|
| Conclusão de login | Login concluído no prazo, mesmo se uma leitura posterior for recusada. | Logins iniciados com janela completa. |
| Conclusão de recuperação | Após aprovação e verificação, primeira leitura permitida do relatório no novo aparelho dentro do prazo. | Recuperações iniciadas com janela completa, inclusive as que aguardam aprovação. |

**Pedidos aprovados sem retomada.** Entre as recuperações com janela completa, contar os pedidos distintos com aprovação e sem leitura válida no prazo. Separar pelo último evento para saber o que investigar. Uma tentativa sem aprovação ainda entra no denominador da recuperação, mas fica fora desse recorte.

Para reproduzir a contagem, [confira as janelas dos quatro pedidos](aprovacoes-sem-retomada.md#calculo) e [siga os eventos e os horários no CSV](tentativas.csv). A amostra contém só recuperações. Os cenários do Flask ficam fora das duas taxas.

## Como tornar a comparação confiável

1. Fixar a janela de observação a partir do início. Usar a data de início em UTC para definir o período e o aparelho inicial para separar grupos. Manter eventos posteriores à meia-noite que ainda pertençam à janela.
2. Remover cópias idênticas pelo `event_id`. Se o mesmo ID tiver conteúdo divergente, investigar antes de fechar o resultado.
3. Contar cada `attempt_id` uma vez por jornada. Separar janelas em aberto. Com denominador zero, apresentar a taxa como indisponível.
4. Comparar períodos de mesma duração com a mesma regra de conclusão. Mostrar frações, taxas e variação em pontos percentuais. Conferir a proporção de aparelhos novos e conhecidos antes de interpretar a diferença.

<a id="proximas-entregas"></a>

## Próximas entregas

Hoje, a amostra cobre quatro recuperações em aparelhos novos. Para comparar períodos, pretendo ampliar a base fictícia com logins, recuperações e aparelhos novos e conhecidos. A primeira conferência será repetir a [contagem manual dos quatro pedidos](aprovacoes-sem-retomada.md#calculo).

<a id="excel"></a>

### Excel · Onde investigar uma mudança na recuperação?

Se a taxa de login subir e a de recuperação cair, quero saber se isso ocorre em todos os aparelhos. Vou consolidar uma linha por tentativa e montar uma tabela dinâmica com volumes, frações de conclusão, taxas e variação em pontos percentuais por período e tipo de aparelho.

**Decisão de Produto.** Se a diferença estiver em celulares novos, vou separar os pedidos aprovados pelo último evento registrado. Uma concentração de falhas de verificação justificaria investigar essa etapa. Se a diferença aparecer só no total, vou conferir se mudou a proporção de aparelhos novos e conhecidos.

<a id="sql"></a>

### SQL · Os mesmos pedidos explicam a taxa nas duas ferramentas?

Vou recalcular os indicadores no SQLite a partir do mesmo CSV. Para cada período e tipo de aparelho, vou comparar com o Excel as listas de `attempt_id` que entraram no denominador, no numerador e no recorte de aprovados sem retomada. Totais iguais podem esconder pedidos diferentes.

| Caso de conferência | Resultado esperado nas duas ferramentas | Erro que a comparação pode revelar |
|---|---|---|
| REC-B começou às 23h59 e a leitura aparece duas vezes. | Uma conclusão no período de início, em 15/12. | Contar a leitura duas vezes ou deslocar o pedido para o dia seguinte. |
| REC-D ainda tinha oito minutos no corte. | Fica fora da taxa até completar a janela. | Tratar uma tentativa em andamento como falha. |
| REC-C termina na aprovação. | Entra entre os aprovados sem leitura registrada. | Confundir aprovação com recuperação ou deduzir abandono sem evidência. |

**Limite para Engenharia.** Mesmo com as contagens iguais, um evento ausente no CSV continuará ausente nos dois cálculos. Para investigar o REC-C seria preciso comparar a coleta com o registro de leitura no servidor, pelo mesmo pedido e intervalo.

### PowerPoint · Que decisão os dados ajudam a defender?

O [roteiro de três slides para a liderança](../03-comunicacao-executiva/README.md) liga a variação das taxas ao que a pessoa fez no protótipo e ao que o servidor permitiu. Se a dificuldade surgir durante a espera, os [critérios de reteste da mensagem](../01-produto-e-experiencia/hipotese-e-reteste.md#decisao) definem qual comportamento observar antes de propor a mudança.

[Voltar à investigação de Produto](../../README.md#produto-e-indicadores)

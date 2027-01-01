# Como medir se o acesso voltou?

[Capítulo 3](../../README.md#3-acompanhar-indicadores-e-desempenho) · **Indicadores e análise de dados** · `Planejado` Relatos, Excel e SQL

**Contando a primeira leitura do relatório, e não a aprovação.** Um pedido aprovado ainda pode parar na verificação ou na leitura. Quem acompanha só o login ou só as aprovações não enxerga essa dificuldade.

| Indicador | Como ele é calculado |
|---|---|
| **Conclusão de login** | **Conta como sucesso:** login concluído no prazo, mesmo que uma leitura posterior seja recusada.<br>**Sobre quais tentativas:** logins iniciados com prazo completo. |
| **Conclusão de recuperação** | **Conta como sucesso:** primeira leitura permitida do relatório no aparelho do pedido, depois da aprovação e da verificação, dentro do prazo.<br>**Sobre quais tentativas:** recuperações iniciadas com prazo completo, inclusive as que ainda aguardam aprovação. |

**Por que duas taxas.** Uma recusa ao ler dados de outra empresa pode ser a proteção funcionando. Por isso o login mede a entrada, e a recuperação mede a volta do acesso.

**Aprovados sem retomada.** Entre as recuperações com prazo completo, são os pedidos aprovados que não têm leitura válida. Separar pelo último evento mostra o que investigar. Um pedido sem aprovação continua na conta da recuperação, mas fica fora desse grupo.

**Exemplo já conferido.** Nos [quatro pedidos fictícios](aprovacoes-sem-retomada.md#calculo), um de três terminou no prazo.

## Regras para a conta ser confiável

1. **Mesmo prazo para todos.** São 15 minutos, contados do início da tentativa. É uma escolha do laboratório, e não uma regra de banco. A data de início, em UTC, define o período, mesmo que a leitura aconteça depois da meia-noite.
2. **Sem duplicados.** Se o mesmo evento aparecer duas vezes, ele conta uma. O que identifica cada evento é o `event_id`. Se dois conteúdos diferentes tiverem o mesmo número, investigo antes de fechar a conta.
3. **Uma vez por tentativa.** Cada tentativa, identificada pelo `attempt_id`, conta uma vez por jornada. Quem ainda está no prazo fica separado. Se não houver tentativas para dividir, a taxa aparece como indisponível.
4. **Períodos comparáveis.** Os dois têm a mesma duração e a mesma regra. Mostro a fração, a taxa e a diferença em pontos percentuais. Antes de interpretar, confiro se mudou a proporção de aparelhos novos e conhecidos.

<a id="proximas-entregas"></a>

## Próximas entregas

Hoje a amostra só tem recuperações em aparelhos novos. Para comparar períodos, vou ampliar a base fictícia com logins e aparelhos conhecidos.

<a id="relatos"></a>

### Relatos · Em que etapa os clientes PJ dizem que pararam?

`Planejado` **É o que os relatos públicos vão mostrar.** Vou ler cada um, marcar em que etapa a pessoa ficou parada e contar no Excel. O resultado ajuda a escolher qual tela testar primeiro.

**Limite.** Quem reclama em público é só uma parte dos clientes. A contagem não compara bancos nem mostra com que frequência o problema acontece.

<a id="excel"></a>

### Excel · Onde investigar uma mudança na recuperação?

`Planejado` **É o que a comparação de dois períodos vai mostrar.** Se a taxa de login subir e a de recuperação cair, quero saber se isso ocorre em todos os aparelhos. Vou montar uma linha por tentativa e uma tabela dinâmica por período e tipo de aparelho.

**Decisão de Produto.** Se a diferença estiver nos celulares novos, separar os pedidos aprovados pelo último evento. Se aparecer só no total, conferir se mudou a proporção de aparelhos.

<a id="sql"></a>

### SQL · Os mesmos pedidos explicam a taxa nas duas ferramentas?

`Planejado` **É o que a conferência vai mostrar.** Vou refazer os indicadores no SQLite, a partir do mesmo CSV. Depois, comparo com o Excel quais tentativas entraram na conta. Totais iguais podem esconder pedidos diferentes.

| Caso de conferência | Resultado esperado e erro que ele revela |
|---|---|
| **REC-B** começou às 23h59 e tem a leitura repetida. | Uma conclusão, em 15/12.<br>**Erro que revela:** contar duas vezes ou mudar o pedido de dia. |
| **REC-D** ainda tinha oito minutos no corte. | Fora da taxa por enquanto.<br>**Erro que revela:** tratar uma tentativa em andamento como falha. |
| **REC-C** termina na aprovação. | Entre os aprovados sem leitura registrada.<br>**Erro que revela:** confundir aprovação com recuperação, ou deduzir abandono sem evidência. |

**Limite para Engenharia.** Se um evento faltar no CSV, faltará nos dois cálculos. Para o REC-C, seria preciso comparar a coleta com o registro do servidor.

### PowerPoint · Que decisão os dados ajudam a defender?

`Planejado` Três slides vão ligar a variação das taxas ao que a pessoa fez no protótipo e ao que o servidor permitiu. O [roteiro](../03-comunicacao-executiva/README.md) já está escrito.

**Continue:** [o que precisa funcionar para a mudança ir ao ar?](../01-produto-e-experiencia/hipotese-e-reteste.md) · [voltar ao portfólio](../../README.md#3-acompanhar-indicadores-e-desempenho)

# Quando vale mudar a mensagem de espera?

O pedido está com o representante. Se o operador insistir em avançar, a equipe precisa decidir se vale mudar a orientação no celular. Esta proposta liga o comportamento a observar à regra que a mudança deve preservar. O efeito sobre a compreensão ainda está em aberto.

**Proposta para teste.** Enquanto aguarda a empresa, o operador pode interpretar “Continuar recuperação” como um convite para avançar sozinho. A hipótese é que [“Consultar andamento” e a nova orientação](prototipo/README.md#espera) ajudem a identificar quem aprova, em qual canal e como voltar ao pedido. Ainda falta observar participantes.

## Proposta para o backlog

Como operador, quero saber quem pode liberar meu pedido e como retomá-lo no celular para não repetir uma etapa que depende da empresa.

| Critério de aceite | Como verificar |
|---|---|
| O operador reconhece o responsável, o canal e a ação disponível. | [Observar a primeira ação sem dar pistas](prototipo/README.md#teste). Pedir que explique a espera sem depender da cor da tela. |
| A consulta mantém o pedido pendente. Só o representante habilitado pode aprovar. | Consultar antes da liberação no protótipo. No Flask, comparar a [confirmação com e sem alçada](../04-engenharia-iam-ciam/alcada-na-confirmacao.md). |
| O sucesso só aparece após a leitura permitida no aparelho novo. | Percorrer os [três desfechos](prototipo/README.md#desfechos) e conferir os [estados do pedido em V01 e V02](../04-engenharia-iam-ciam/recuperacao-e-uso-unico.md#verificacao). |

<a id="decisao"></a>

## Que evidência mudaria a decisão?

- **Tenta aprovar pelo celular.** Rever a orientação e repetir o teste. Para avaliar apenas o botão, manter o restante do texto igual.
- **Identifica o representante e retoma sem ajuda.** Manter a proposta para outro teste. Uma a três observações ajudam a escolher o próximo passo, sem estimar impacto na população.
- **Já recebeu a aprovação e continua bloqueado.** [Seguir a verificação e a leitura](../02-dados-e-desempenho/aprovacoes-sem-retomada.md) antes de mudar a espera.

**Como avaliar a orientação.** Primeiro, registrar se a pessoa identifica o responsável, o canal e a próxima ação sem ajuda. Depois, verificar se ela distingue o fim das etapas da abertura do relatório. Uma diferença na taxa geral de recuperação também pode refletir demora na aprovação, falha de verificação ou perda de eventos.

**Acompanhamento proposto.** Comparar a [recuperação no prazo](../02-dados-e-desempenho/README.md) por aparelho em períodos equivalentes. Revisar as aprovadas sem retomada. Se houver aprovação indevida ou bloqueio de acesso legítimo, interromper a mudança, corrigir e retestar.

Antes de escolher o texto, [confira a sugestão da IA contra o comportamento do botão](avaliacao-da-ia.md). Depois da observação, use o [roteiro de três slides](../03-comunicacao-executiva/README.md) para defender a prioridade e explicar o próximo teste.

[Voltar à jornada do operador](README.md)

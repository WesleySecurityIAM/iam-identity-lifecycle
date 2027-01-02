# Quem ainda precisa de cada permissão?

IAM corporativo · **Revisão de acessos**

**Das 15 permissões revisadas, 12 ficaram e 3 saíram.** As três eram de uma conta de serviço cuja rotina já tinha terminado. Aqui, permissão é a ligação entre uma conta e um grupo, ou entre dois grupos.

## Como cada decisão foi tomada?

1. **Listar.** Comparei o RH com as contas do Active Directory e do Entra. Estar na lista não prova que a pessoa precisa do acesso.
2. **Definir o esperado.** A regra por cargo mostrou Bruno sem o acesso de Suporte e Gabriela ainda na unidade antiga. Os dois foram corrigidos e testados.
3. **Decidir.** Cada permissão teve responsável e justificativa: 12 para manter e 3 para investigar.
4. **Retirar.** As três só saíram depois de conferir que nada mais usava a conta de serviço naquele servidor.
5. **Conferir de novo.** Na coleta final do Active Directory, não faltava nem sobrava nenhuma.

<a id="trilha-completa-das-provas"></a>
<a id="inventario-e-regra"></a>
<a id="tratamentos-2809"></a>
<a id="comparacao-e-decisoes-2809"></a>
<a id="encerramentos-2909"></a>
<a id="4-concluir-os-encaminhamentos-de-encerramento--2909-manhã"></a>
<a id="cobertura-ti"></a>
<a id="sod"></a>
<a id="fechamento"></a>
**A prova:** [o registro de cada etapa, em ordem](provas-por-etapa.md)

## Por que não aprovar tudo de uma vez?

**Porque uma conta desabilitada parece inofensiva.** As três permissões voltariam a valer se alguém a reativasse. Por isso, ficaram em investigação até a dependência ser conferida.

## É o que uma ferramenta de governança faz?

**O ciclo é o mesmo, mas aqui foi feito à mão.** Produtos como o SailPoint listam os acessos, cobram a decisão de cada responsável e acompanham a retirada. Não usei a ferramenta. Usei CSV e PowerShell, e [qualquer pessoa pode repetir a conferência final](conferencia-final-ad/README.md).

As decisões e os responsáveis são simulados.

**Continue:** [todos os casos do IAM corporativo](../../../README.md) · [voltar ao portfólio](../../../../README.md#iam-corporativo)

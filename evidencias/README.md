# Onde está cada evidência?

Cada linha leva da pergunta à prova. As pessoas e os dados de negócio são fictícios, e cada página informa a data, o ambiente e o limite do que foi testado.

[Clientes PJ](#engenharia-ciam) · [Problemas de acesso](#investigações-iam) · [Ciclo de vida](#ciclo-de-vida-jml) · [Governança](#governança-e-automação) · [Emergência e convidados](#casos-complementares)

<a id="engenharia-ciam"></a>

## CIAM-001 · Clientes PJ

| Pergunta | Saída original do teste | Código em Python |
|---|---|---|
| [Quem pode aprovar o pedido?](../00-CIAM-001/04-engenharia-iam-ciam/alcada-na-confirmacao.md) | [A01 a A04](../00-CIAM-001/provas/alcada.md) | [Abertura e confirmação](../00-CIAM-001/recuperacao-pj/teste_aprovacao.py#L19-L51) |
| [Qual celular pode abrir o relatório?](../00-CIAM-001/04-engenharia-iam-ciam/troca-de-aparelho.md) | [D01](../00-CIAM-001/provas/aparelhos.md) | [Comparação de duas sessões](../00-CIAM-001/recuperacao-pj/primeiro_teste.py#L128-L157) |
| [A pessoa ainda pode ler os dados dessa empresa?](../00-CIAM-001/04-engenharia-iam-ciam/autorizacao-por-empresa.md) | [L01 a L04](../00-CIAM-001/provas/vinculo.md) | [Consulta ao vínculo atual](../00-CIAM-001/recuperacao-pj/primeiro_teste.py#L25-L47) |
| [Quando o pedido pode ser encerrado?](../00-CIAM-001/04-engenharia-iam-ciam/recuperacao-e-uso-unico.md) | [V01 a V03](../00-CIAM-001/provas/retomada.md) | [Primeira leitura](../00-CIAM-001/recuperacao-pj/teste_verificacao.py#L46-L59) e [pedidos independentes](../00-CIAM-001/recuperacao-pj/teste_aprovacao_por_pedido.py#L42-L71) |

Esses testes usam sessões simuladas no [Flask local](../00-CIAM-001/recuperacao-pj/README.md). O [login pelo Keycloak](../00-CIAM-001/login-clientes/README.md) tem registro próprio. As telas, os dados e a decisão de Produto estão no [caso completo](../00-CIAM-001/README.md).

<a id="tickets-iam"></a>

## IAM corporativo

Para partir do sintoma, use o [roteiro de investigação](investigacao-iam.md). A [fila dos 11 tickets](../00-operacao-itsm/05-fila-tickets.md) guarda o pedido, a decisão e o procedimento de cada caso.

### Investigações IAM

| Pergunta | O que a prova compara |
|---|---|
| [Por que Felipe não conseguia entrar, se a senha estava certa?](sanitizadas/IAM-006/README.md) · IAM-006 | A etapa da senha com o status da entrada, pelo mesmo `Request ID`. Há [documentação posterior no ServiceNow](sanitizadas/IAM-006/servicenow/README.md). |
| [A leitura para quando o grupo é removido com a conexão aberta?](sanitizadas/IAM-009/README.md) · IAM-009 | O mesmo arquivo na conexão aberta, depois de reconectar e depois de restaurar o grupo. |
| [Cadastrar o MFA é o mesmo que usá-lo?](sanitizadas/IAM-007/README.md) · IAM-007 | O cadastro do método, sua disponibilidade e o uso na autenticação. |
| [Por que o console do diretório parou de abrir?](../06-troubleshooting/2026-09-11-aduc-rede-nat/README.md) | Console, DNS, conexão, placa de rede e serviços do notebook. |

### Ciclo de vida (JML)

| Pergunta | O que a prova compara |
|---|---|
| [A conta criada bate com a matrícula e a função?](sanitizadas/IAM-001/README.md) · IAM-001 | O RH com a conta e o grupo no Entra. |
| [A conta de Ana respeita a data de início?](sanitizadas/IAM-011/README.md) · IAM-011 | A entrada na véspera e no dia da admissão, com MFA. |
| [As permissões de Gabriela acompanham a nova área?](sanitizadas/IAM-002/README.md) · IAM-002 | A leitura e a criação de arquivos nas duas áreas. |
| [O desligamento de Carla impede uma nova entrada?](sanitizadas/IAM-003/README.md) · IAM-003 | O RH, a conta, o grupo e a tentativa de entrada. |
| [O acesso de um terceiro termina na data do contrato?](sanitizadas/IAM-004/README.md) · IAM-004 | O prazo no AD, o bloqueio no Entra e a autenticação recusada. |

### Autenticação corporativa

[Por que Isabela lê o relatório e Ana não?](../00-CIAM-001/autenticacao-e-autorizacao/README.md) compara o que duas contas do Entra recebem na mesma rota do Flask.

### Identidade híbrida

[A mudança de cargo chegou ao Entra?](sanitizadas/PILOTO-HIBRIDO-AD-ENTRA/README.md) acompanha uma alteração do AD até o Entra, com uma [falha de rede no meio do caminho](sanitizadas/PILOTO-HIBRIDO-AD-ENTRA/README.md#incidente-e-reteste).

### Governança e automação

| Pergunta | O que a prova compara |
|---|---|
| [Quem ainda precisa de cada permissão?](sanitizadas/IAM-010/README.md) · IAM-010 | [15 decisões](sanitizadas/IAM-010/08-recertificacao-simulada.md) com a [coleta final dos grupos](sanitizadas/IAM-010/conferencia-final-ad/README.md). |
| [A conta de serviço faz só o que a rotina precisa?](sanitizadas/IAM-005/README.md) · IAM-005 | As permissões em cada pasta e a desativação da tarefa e da conta. |
| [Dois direitos juntos criam um conflito?](sanitizadas/IAM-010/14-sod-resultado.md) · SoD-001 | Uma regra de segregação de funções antes e depois da decisão, com dados fictícios. |
| [Precisa de permissão individual ou o grupo já atende?](sanitizadas/IAM-008/README.md) · IAM-008 | O pedido de acesso com os grupos e a permissão da pasta. |

O [mapa do código](../05-automacao/readme.md) mostra o que dá para repetir com os arquivos públicos.

<a id="casos-complementares"></a>

## Acessos de emergência e convidados

| Pergunta | Evidências |
|---|---|
| As contas de emergência funcionam quando o acesso normal falha? · PROC-BG-001 | [Contas, autenticação e operações por horário, com limpeza ao final](sanitizadas/PROC-BG-001/README.md) |
| O convidado perde o acesso no encerramento? · REQ-GUEST-001 | [Solicitação, aceite, bloqueio, revogação e estado final](sanitizadas/REQ-GUEST-001/README.md) |

## Fundamentos e exercícios próprios

- [Grupos e permissões da pasta financeira](sanitizadas/agdlp-financeiro/README.md) · configuração de grupos e ACL, com testes de Felipe e Bruno.
- [Delegação de redefinição de senha por unidade](sanitizadas/delegacao-reset-ou/README.md) · alcance da delegação em Suporte e Terceiros.
- [Preparação inicial da conta de serviço](sanitizadas/conta-servico/README.md) · estado anterior à rotina do IAM-005.

<details>
<summary>Fontes históricas por identidade e data de coleta</summary>

- [Versões das fontes fictícias de RH](sanitizadas/fontes-rh/README.md).
- [Inventário AD de 18/09](sanitizadas/inventario-ad-2026-09-18/README.md).
- [Inventário e auditoria Entra de 22/09](sanitizadas/inventario-entra-2026-09-22/README.md).
- [Conferências Entra de 23/09](sanitizadas/inventario-entra-2026-09-23/README.md).
- [Comparação RH × Entra executada em 23/09](sanitizadas/reconciliacao-2026-09-23/README.md) · Carla e Gabriela.

</details>

**O que é público e o que não é.** Os casos de convidado e emergência usam apelidos e recortes de texto. Capturas originais desses casos, credenciais, tokens e exportações integrais ficam privados.

[Voltar ao portfólio](../README.md)

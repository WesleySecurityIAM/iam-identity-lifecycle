# IAM corporativo · Quem consegue entrar, o que pode fazer e até quando?

<a id="iam-corporativo--quem-pode-fazer-o-quê-e-a-partir-de-quando"></a>

Laboratório de apoio · **Contas de funcionários** · O caso principal, de clientes, é o [CIAM-001](../00-CIAM-001/README.md).

<a id="iam-corporativo"></a>
<a id="tickets-iam"></a>

Em um laboratório com Active Directory e Microsoft Entra ID, acompanho contas de funcionários da admissão ao desligamento. Cada linha leva da pergunta à prova. As pessoas e os dados de negócio são fictícios, e cada página informa a data, o ambiente e o limite do que foi testado.

[Login e outras falhas](#investigações-iam) · [Quem pode fazer o quê](#governança-e-automação) · [Quando a mudança vale](#ciclo-de-vida-jml) · [Emergência e convidados](#casos-complementares) · [Fundamentos](#fundamentos)

<a id="investigações-iam"></a>

## Descobrir o que aconteceu no login e em outras falhas

| Pergunta | O que a prova compara |
|---|---|
| [Por que Felipe não conseguia entrar, se a senha estava certa?](evidencias/sanitizadas/IAM-006/README.md) · IAM-006 | A etapa da senha com o status da entrada, pelo mesmo `Request ID`. Há [documentação posterior no ServiceNow](evidencias/sanitizadas/IAM-006/servicenow/README.md). |
| [Cadastrar o MFA é o mesmo que usá-lo?](evidencias/sanitizadas/IAM-007/README.md) · IAM-007 | O cadastro do método, sua disponibilidade e o uso na autenticação. |
| [Por que o console do diretório parou de abrir?](troubleshooting/2026-09-11-aduc-rede-nat/README.md) | Console, DNS, conexão, placa de rede e serviços do notebook. |

Para partir do sintoma, use o [roteiro de investigação](investigacao-iam.md).

<a id="governança-e-automação"></a>
<a id="autenticação-corporativa"></a>

## Decidir quem pode fazer o quê

| Pergunta | O que a prova compara |
|---|---|
| [Por que Isabela lê o relatório e Ana não?](autenticacao-e-autorizacao/README.md) · Entra ID e Flask | O que duas contas do Entra recebem na mesma rota. |
| [Dois direitos juntos criam um conflito?](evidencias/sanitizadas/IAM-010/14-sod-resultado.md) · SoD-001 | Uma regra de segregação de funções antes e depois da decisão, com dados fictícios. |
| [Precisa de permissão individual ou o grupo já atende?](evidencias/sanitizadas/IAM-008/README.md) · IAM-008 | O pedido de acesso com os grupos e a permissão da pasta. |
| [Quem ainda precisa de cada permissão?](evidencias/sanitizadas/IAM-010/README.md) · IAM-010 | [15 decisões](evidencias/sanitizadas/IAM-010/08-recertificacao-simulada.md) com a [coleta final dos grupos](evidencias/sanitizadas/IAM-010/conferencia-final-ad/README.md). |
| [A conta de serviço faz só o que a rotina precisa?](evidencias/sanitizadas/IAM-005/README.md) · IAM-005 | As permissões em cada pasta e a desativação da tarefa e da conta. |

<a id="ciclo-de-vida-jml"></a>
<a id="identidade-híbrida"></a>

## Saber a partir de quando a mudança vale

| Pergunta | O que a prova compara |
|---|---|
| [A conta criada bate com a matrícula e a função?](evidencias/sanitizadas/IAM-001/README.md) · IAM-001 | O RH com a conta e o grupo no Entra. |
| [A conta de Ana respeita a data de início?](evidencias/sanitizadas/IAM-011/README.md) · IAM-011 | A entrada na véspera e no dia da admissão, com MFA. |
| [As permissões de Gabriela acompanham a nova área?](evidencias/sanitizadas/IAM-002/README.md) · IAM-002 | A leitura e a criação de arquivos nas duas áreas. |
| [Tirar o grupo corta a leitura com a conexão aberta?](evidencias/sanitizadas/IAM-009/README.md) · IAM-009 | O mesmo arquivo na conexão aberta, depois de reconectar e depois de restaurar o grupo. |
| [O desligamento de Carla impede uma nova entrada?](evidencias/sanitizadas/IAM-003/README.md) · IAM-003 | O RH, a conta, o grupo e a tentativa de entrada. |
| [O acesso de um terceiro termina na data do contrato?](evidencias/sanitizadas/IAM-004/README.md) · IAM-004 | O prazo no AD, o bloqueio no Entra e a autenticação recusada. |
| [A mudança de cargo chegou ao Entra?](evidencias/sanitizadas/PILOTO-HIBRIDO-AD-ENTRA/README.md) · Cloud Sync | O cargo no AD e no Entra, com uma [falha de rede no meio do caminho](evidencias/sanitizadas/PILOTO-HIBRIDO-AD-ENTRA/README.md#incidente-e-reteste). |

**E no caso dos clientes?** A retirada passa a valer em outro momento. [A comparação entre o arquivo de rede e o relatório do cliente PJ](investigacao-iam.md#retirada) mostra o que testar em cada um.

A [fila dos 11 tickets](operacao-itsm/fila-de-tickets.md) guarda o pedido, a decisão e o procedimento de cada caso. O [mapa do código](automacao/README.md) mostra o que dá para repetir com os arquivos públicos.

<a id="casos-complementares"></a>

## Acessos de emergência e convidados

| Pergunta | O que a prova compara |
|---|---|
| [As contas de emergência funcionam quando o acesso normal falha?](evidencias/sanitizadas/PROC-BG-001/README.md) · PROC-BG-001 | Contas, autenticação e operações por horário, com limpeza ao final. |
| [O convidado perde o acesso no encerramento?](evidencias/sanitizadas/REQ-GUEST-001/README.md) · REQ-GUEST-001 | Solicitação, aceite, bloqueio, revogação e estado final. |

<a id="fundamentos"></a>

## Fundamentos e exercícios próprios

- [Grupos e permissões da pasta financeira](evidencias/sanitizadas/agdlp-financeiro/README.md) · configuração de grupos e ACL, com testes de Felipe e Bruno.
- [Delegação de redefinição de senha por unidade](evidencias/sanitizadas/delegacao-reset-ou/README.md) · alcance da delegação em Suporte e Terceiros.
- [Preparação inicial da conta de serviço](evidencias/sanitizadas/conta-servico/README.md) · estado anterior à rotina do IAM-005.

<details>
<summary>Fontes históricas por identidade e data de coleta</summary>

- [Versões das fontes fictícias de RH](evidencias/sanitizadas/fontes-rh/README.md).
- [Inventário AD de 18/09](evidencias/sanitizadas/inventario-ad-2026-09-18/README.md).
- [Inventário e auditoria Entra de 22/09](evidencias/sanitizadas/inventario-entra-2026-09-22/README.md).
- [Conferências Entra de 23/09](evidencias/sanitizadas/inventario-entra-2026-09-23/README.md).
- [Comparação RH × Entra executada em 23/09](evidencias/sanitizadas/reconciliacao-2026-09-23/README.md) · Carla e Gabriela.

</details>

**O que é público e o que não é.** Os casos de convidado e emergência usam apelidos e recortes de texto. Capturas originais desses casos, credenciais, tokens e exportações integrais ficam privados.

**Continue:** [as provas do caso dos clientes PJ](../00-CIAM-001/04-engenharia-iam-ciam/registros-dos-testes/README.md) · [voltar ao portfólio](../README.md#iam-corporativo)

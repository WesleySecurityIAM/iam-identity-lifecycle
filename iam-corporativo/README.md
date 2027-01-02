# IAM corporativo · Quem consegue entrar, o que pode fazer e até quando?

Laboratório de apoio · **Contas de funcionários**

<a id="iam-corporativo--quem-pode-fazer-o-quê-e-a-partir-de-quando"></a>

**Depende de três conferências: a conta, a permissão e a data.** Acompanho funcionários fictícios da admissão ao desligamento, em um laboratório com Active Directory e Microsoft Entra ID. O caso principal, de clientes, é o [CIAM-001](../00-CIAM-001/README.md).

<a id="iam-corporativo"></a>
<a id="investigações-iam"></a>
<a id="descobrir-o-que-aconteceu-no-login-e-em-outras-falhas"></a>

## Por que a pessoa não entrou?

- **[Por que Felipe não conseguia entrar, se a senha estava certa?](evidencias/sanitizadas/IAM-006/README.md)** A senha estava expirada.
- **[Cadastrar o MFA é o mesmo que usá-lo?](evidencias/sanitizadas/IAM-007/README.md)** Não. Quem mostra o uso é o evento de entrada.
- **[Por que o console do diretório parou de abrir?](troubleshooting/2026-09-11-aduc-rede-nat/README.md)** A máquina virtual do domínio estava sem rede.

<a id="governança-e-automação"></a>
<a id="autenticação-corporativa"></a>
<a id="decidir-quem-pode-fazer-o-quê"></a>

## Quem pode fazer o quê?

- **[Por que Isabela lê o relatório e Ana não?](autenticacao-e-autorizacao/README.md)** Entrar e ter permissão são decisões diferentes.
- **[Precisa de permissão individual ou o grupo já atende?](evidencias/sanitizadas/IAM-008/README.md)** O grupo já atende.
- **[Quem ainda precisa de cada permissão?](evidencias/sanitizadas/IAM-010/README.md)** De 15 revisadas, 12 ficaram e 3 saíram.
- **[Dois direitos juntos criam um conflito?](evidencias/sanitizadas/IAM-010/14-sod-resultado.md)** Sim, quando a pessoa passa a conferir o próprio trabalho.
- **[A conta de serviço faz só o que a rotina precisa?](evidencias/sanitizadas/IAM-005/README.md)** Sim, nas duas execuções do teste.

<a id="ciclo-de-vida-jml"></a>
<a id="identidade-híbrida"></a>
<a id="saber-a-partir-de-quando-a-mudança-vale"></a>

## A partir de quando a mudança vale?

- **[A conta criada bate com a matrícula e a função?](evidencias/sanitizadas/IAM-001/README.md)** Sim, com o RH e com o grupo previsto.
- **[A conta de Ana respeita a data de início?](evidencias/sanitizadas/IAM-011/README.md)** Sim. Na véspera, a entrada foi negada.
- **[As permissões de Gabriela acompanham a nova área?](evidencias/sanitizadas/IAM-002/README.md)** Sim. Ela perdeu uma leitura e ganhou a outra.
- **[Tirar o grupo corta a leitura com a conexão aberta?](evidencias/sanitizadas/IAM-009/README.md)** Não, só depois de reconectar.
- **[O desligamento de Carla impede uma nova entrada?](evidencias/sanitizadas/IAM-003/README.md)** Sim, depois que a conta foi desabilitada.
- **[O acesso de um terceiro termina na data do contrato?](evidencias/sanitizadas/IAM-004/README.md)** No AD, sim. No Entra, só depois de uma ação manual.
- **[A mudança de cargo chegou ao Entra?](evidencias/sanitizadas/PILOTO-HIBRIDO-AD-ENTRA/README.md)** Sim, na ida e na volta.

<a id="casos-complementares"></a>
<a id="acessos-de-emergência-e-convidados"></a>

## E fora da rotina?

- **[As contas de emergência funcionam quando o acesso normal falha?](evidencias/sanitizadas/PROC-BG-001/README.md)** Elas administram o ambiente, mas a falha real não foi testada.
- **[O convidado perde o acesso no encerramento?](evidencias/sanitizadas/REQ-GUEST-001/README.md)** A conta foi bloqueada. Falta testar uma nova entrada.

<a id="tickets-iam"></a>
<a id="fundamentos"></a>
<a id="fundamentos-e-exercícios-próprios"></a>

<details>
<summary><b>Para a equipe técnica: onde estão os tickets, os scripts e as fontes?</b> Aqui, com a data de cada coleta.</summary>

<br>

- [Fila dos 11 tickets](operacao-itsm/fila-de-tickets.md) · o pedido, a decisão e o procedimento de cada caso.
- [Roteiro de investigação](investigacao-iam.md) · do sintoma à causa, e [quando a retirada passa a valer](investigacao-iam.md#retirada) para funcionários e para clientes.
- [Mapa do código](automacao/README.md) · o que dá para repetir com os arquivos públicos.

**Exercícios de base**

- [Grupos e permissões da pasta financeira](evidencias/sanitizadas/agdlp-financeiro/README.md)
- [Redefinição de senha delegada por unidade](evidencias/sanitizadas/delegacao-reset-ou/README.md)
- [Estado inicial da conta de serviço](evidencias/sanitizadas/conta-servico/README.md)

**Fontes, por data de coleta**

- [Versões das fontes fictícias de RH](evidencias/sanitizadas/fontes-rh/README.md).
- [Inventário AD de 18/09](evidencias/sanitizadas/inventario-ad-2026-09-18/README.md).
- [Inventário e auditoria Entra de 22/09](evidencias/sanitizadas/inventario-entra-2026-09-22/README.md).
- [Conferências Entra de 23/09](evidencias/sanitizadas/inventario-entra-2026-09-23/README.md).
- [Comparação RH × Entra executada em 23/09](evidencias/sanitizadas/reconciliacao-2026-09-23/README.md) · Carla e Gabriela.

**O que é público e o que não é.** Os casos de convidado e emergência usam apelidos e recortes de texto. Capturas originais desses casos, credenciais, tokens e exportações integrais ficam privados.

</details>

[Voltar ao portfólio](../README.md#iam-corporativo)

# Evidências por assunto

Cada caso abre com o resultado e indica como conferi a decisão. Os links nas tabelas levam aos registros, ao código ou às capturas do teste correspondente.

## CIAM-001 · Recuperação de acesso PJ

| Assunto | Alcance da prova |
|---|---|
| [Recuperação após troca de aparelho](../00-CIAM-001/recuperacao-pj/README.md#matriz-de-testes) | 12/12 cenários passaram no Flask local com sessões simuladas. [Saída de 20/12](../00-CIAM-001/recuperacao-pj/rodada-02.txt) · [Reproduzir](../00-CIAM-001/recuperacao-pj/README.md#como-reproduzir) |
| [Login de clientes com Keycloak](../00-CIAM-001/login-clientes/README.md) | Login, sessão e L01 demonstrados no navegador. L02 e L03 têm status registrados. L04 foi testado apenas com sessão preparada. |
| [Decisão sobre a tela de pendência](../00-CIAM-001/provas/tela-de-espera.md) | Texto revisto após leitura guiada. Teste com participante pendente. |
| [Indicadores da jornada](../00-CIAM-001/README.md#indicadores-da-jornada) | Regras de cálculo definidas. Análise em Excel e SQL planejada. |

**Provas por assunto** · [Vínculo empresarial](../00-CIAM-001/provas/vinculo.md) · [Alçada do representante](../00-CIAM-001/provas/alcada.md) · [Celular antigo e novo](../00-CIAM-001/provas/aparelhos.md) · [Retomada após aprovação](../00-CIAM-001/provas/retomada.md)

## Autenticação corporativa

**[Login corporativo e autorização de leitura · 14/12/2026.](../00-CIAM-001/autenticacao-e-autorizacao/README.md)** O Entra autenticou as duas contas. O Flask permitiu a leitura de Isabela e negou a de Ana. A prova contém logs, reteste, fluxo OIDC e código da rota.

## Tickets IAM

As [decisões e os procedimentos dos 11 tickets](../00-operacao-itsm/05-fila-tickets.md) ficam na fila de atendimento. Na tabela, cada link abre somente as evidências do caso escolhido.

| Caso | Pergunta investigada |
|---|---|
| [IAM-006 · Autenticação no Entra](sanitizadas/IAM-006/README.md) | Por que a senha foi aceita e o login interrompido? [Registro posterior no ServiceNow](sanitizadas/IAM-006/servicenow/README.md) |
| [IAM-009 · Retirada de acesso](sanitizadas/IAM-009/README.md) | O que mudou entre a conexão SMB aberta e a nova conexão? |
| [IAM-007 · MFA](sanitizadas/IAM-007/README.md) | Que registros distinguem cadastro, disponibilidade e uso do método? |
| [IAM-001 · Provisionamento](sanitizadas/IAM-001/README.md) | Felipe recebeu a conta e o grupo previstos? |
| [IAM-011 · Admissão](sanitizadas/IAM-011/README.md) | A conta de Ana permaneceu bloqueada até a ativação? |
| [IAM-002 · Transferência](sanitizadas/IAM-002/README.md) | Gabriela perdeu o acesso antigo ao passar para o Financeiro? |
| [IAM-003 · Desligamento](sanitizadas/IAM-003/README.md) | A conta de Carla foi bloqueada e a nova entrada recusada? |
| [IAM-004 · Terceiro](sanitizadas/IAM-004/README.md) | Qual foi o efeito do fim do prazo de Diego no AD e no Entra? |
| [IAM-005 · Conta de serviço](sanitizadas/IAM-005/README.md) | A rotina executou com os acessos previstos e foi desativada? |
| [IAM-008 · Permissão direta](sanitizadas/IAM-008/README.md) | O acesso por grupo já atendia à necessidade? |
| [IAM-010 · Governança](sanitizadas/IAM-010/README.md) | Quais associações foram mantidas, investigadas ou removidas? |

## Casos complementares

| Caso | Propósito | Evidências |
|---|---|---|
| PROC-BG-001 | Validar acesso administrativo pelas contas de emergência e registrar limites de independência | [Contas, autenticação e operações por horário, com limpeza ao final](sanitizadas/PROC-BG-001/README.md) |
| REQ-GUEST-001 | Acompanhar convidado do convite ao encerramento | [Solicitação, aceite, bloqueio/revogação e estado final](sanitizadas/REQ-GUEST-001/README.md) |
| Piloto híbrido AD → Entra | Validar sincronização seletiva, autoridade de atributos e recuperação do agente | [Escopo, resultados observados e diagnóstico](sanitizadas/PILOTO-HIBRIDO-AD-ENTRA/README.md) |

## Fundamentos e exercícios próprios

São entregas de apoio com propósito próprio. Quando uma prova é reutilizada num ticket, o motivo e a data dessa referência são indicados.

- [AGDLP financeiro](sanitizadas/agdlp-financeiro/README.md): configuração de grupos/ACL e testes com Felipe e Bruno.
- [Delegação de reset por OU](sanitizadas/delegacao-reset-ou/README.md): operação permitida em Suporte e negada em Terceiros.
- [Preparação inicial da conta de serviço](sanitizadas/conta-servico/README.md): estado histórico anterior à rotina do IAM-005.
- [ADUC indisponível](../06-troubleshooting/2026-09-11-aduc-rede-nat/README.md): diagnóstico e recuperação do console.
- [Automação e reprodução](../05-automacao/readme.md): exercício sintético de associações, coletor AD, comparador de grupos e SoD; cada resultado tem seu próprio escopo.

<details>
<summary>Fontes históricas compartilhadas — consultar somente a identidade e a data pertinentes ao caso</summary>

- [Versões das fontes fictícias de RH](sanitizadas/fontes-rh/README.md).
- [Inventário AD de 18/09](sanitizadas/inventario-ad-2026-09-18/README.md).
- [Inventário e auditoria Entra de 22/09](sanitizadas/inventario-entra-2026-09-22/README.md).
- [Conferências Entra de 23/09](sanitizadas/inventario-entra-2026-09-23/README.md).
- [Comparação RH × Entra executada em 23/09](sanitizadas/reconciliacao-2026-09-23/README.md): Carla e Gabriela; os índices dos casos identificam as linhas relevantes para cada pessoa.

</details>

## Escopo e integridade

Laboratório com identidades de negócio fictícias e decisões simuladas. Os casos de convidado e emergência usam extratos com aliases e recortes textuais. Capturas originais desses casos, credenciais, tokens e exportações integrais ficam privados. As provas têm as datas das coletas originais e seu escopo está indicado em cada caso.


[Voltar ao portfólio](../README.md)

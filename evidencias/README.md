# Evidências por caso

Escolha um caso e acompanhe **objetivo → referência/estado anterior → decisão ou diagnóstico → ação → validação → resultado e limites**. Cada índice explica por que a prova está ali e o que ela demonstra. O [ticket](../00-operacao-itsm/05-fila-tickets.md) reúne a história; os links do índice abrem as capturas, extratos e resultados correspondentes.

O roteiro principal usa as provas necessárias. Capturas repetidas ou fontes com outras identidades ficam em complementos opcionais, com a utilidade indicada. Os números dos arquivos são preservados; etapas e horários determinam a ordem de leitura.

RH, matriz e decisão definem o esperado. Capturas, logs e comparações sustentam o observado. Preparação, execução e complementos posteriores aparecem identificados por data, sem tratar uma coleta antiga como estado atual. Nos casos que usam RH, o recorte relevante oferece acesso ao [CSV completo da versão utilizada](sanitizadas/fontes-rh/README.md).

**Comece pela investigação:** [IAM-006 — da entrada interrompida ao reteste](sanitizadas/IAM-006/README.md#linha-do-tempo) · [IAM-009 — efeito da troca de conexão no acesso ao recurso](sanitizadas/IAM-009/README.md#reconexao). Os tickets mostram as medidas auditáveis de cada caso.

## CIAM-001 · Recuperação de acesso PJ

**Concluído · [Autenticação, sessão e autorização](../00-CIAM-001/autenticacao-e-autorizacao/README.md).** Duas contas entraram pelo Entra. O Flask entregou o relatório a uma delas e negou a leitura à outra. A prova inclui o fluxo OIDC, a comparação dos identificadores, os logs e o reteste.

**Testado no Flask local · [Recuperação PJ e autorização](../00-CIAM-001/recuperacao-pj/README.md).** Com sessões e dados simulados, conferi a retirada do vínculo, a alçada na confirmação e a retomada pelo novo aparelho. [Matriz](../00-CIAM-001/recuperacao-pj/README.md#matriz-de-testes) · [Reprodução](../00-CIAM-001/recuperacao-pj/README.md#como-reproduzir)

**[Login OIDC de clientes com Keycloak](../00-CIAM-001/login-clientes/README.md).** Sessão e leitura de A demonstradas no navegador. L02 e L03 têm registro de status. A prova separa esses resultados do reteste local com sessões preparadas.

**Em andamento · [Jornada PJ e indicadores](../00-CIAM-001/README.md#roteiro-das-provas).** Completar as evidências de L02 e L03, executar L04 no navegador, testar a compreensão da tela de pendência e calcular os indicadores em Excel e SQL.

## Tickets IAM

| Caso | Pergunta que orienta a leitura | Roteiro das provas |
|---|---|---|
| IAM-001 — Felipe, provisionamento | A conta foi criada e Felipe foi incluído no grupo previsto? | [RH/matriz → criação da conta → associação ao grupo → conferência cadastral](sanitizadas/IAM-001/README.md) |
| IAM-002 — Gabriela, Mover | O acesso antigo foi retirado e o novo validado? | [Preparação → RH/matriz → antes/depois → testes → comparação; OU como complemento](sanitizadas/IAM-002/README.md) |
| IAM-003 — Carla, Leaver | A divergência com RH desligado foi corrigida? | [Estado anterior → exceção → bloqueio/revogação/remoção → nova entrada e comparação](sanitizadas/IAM-003/README.md) |
| IAM-004 — Diego, terceiro | O término do prazo teve efeito nos dois sistemas independentes? | [Prazo AD → autenticação expirada → bloqueio/revogação Entra → estado final](sanitizadas/IAM-004/README.md) |
| IAM-005 — Conta de serviço | A rotina executou com a identidade e os acessos previstos? | [Preparação → execução/testes → repetição → desativação](sanitizadas/IAM-005/README.md) |
| IAM-006 — Felipe, login | O que foi observado, tratado e validado na autenticação? | [Investigação e reteste no Entra](sanitizadas/IAM-006/README.md) · [Registro retrospectivo no ServiceNow PDI](sanitizadas/IAM-006/servicenow/README.md) |
| IAM-007 — Felipe, MFA | Método cadastrado e uso efetivo foram demonstrados? | [Cadastro → uso → consulta posterior do método](sanitizadas/IAM-007/README.md) |
| IAM-008 — Felipe, acesso direto | Era necessário adicionar uma permissão individual? | [Associação → encadeamento → ACL → decisão de manter acesso por grupo](sanitizadas/IAM-008/README.md) |
| IAM-009 — Felipe, contexto SMB | O que mudou ao abrir uma nova conexão após retirar Felipe do grupo? | [Leitura na conexão anterior → nova conexão aceita, leitura negada → grupo restaurado e leitura permitida](sanitizadas/IAM-009/README.md) |
| IAM-010 — Recertificação e SoD | Quem precisa manter acesso e quais achados foram tratados? | [Inventário/regra → tratamentos e comparação de 28/09 → decisões → encerramentos/TI → SoD → fechamento](sanitizadas/IAM-010/README.md) |
| IAM-011 — Ana, Joiner | A entrada foi preparada e depois ativada? | [Pré-admissão → teste bloqueado → ativação/grupo → login/MFA; RH posterior identificado](sanitizadas/IAM-011/README.md) |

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

- [Inventário AD de 18/09](sanitizadas/inventario-ad-2026-09-18/README.md).
- [Inventário e auditoria Entra de 22/09](sanitizadas/inventario-entra-2026-09-22/README.md).
- [Conferências Entra de 23/09](sanitizadas/inventario-entra-2026-09-23/README.md).
- [Comparação RH × Entra executada em 23/09](sanitizadas/reconciliacao-2026-09-23/README.md): Carla e Gabriela; os índices dos casos identificam as linhas relevantes para cada pessoa.

</details>

## Escopo e integridade

Laboratório com identidades de negócio fictícias e decisões simuladas. Os casos de convidado e emergência usam extratos com aliases e recortes textuais. Capturas originais desses casos, credenciais, tokens e exportações integrais ficam privados. As provas têm as datas das coletas originais e seu escopo está indicado em cada caso.

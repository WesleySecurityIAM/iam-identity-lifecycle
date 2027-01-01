# Entra ID — conferências de 22/09/2026

Fonte coletiva de inventário e auditoria usada na preparação dos casos JML. Contas cloud-only, independentes do AD. Para acompanhar uma identidade, use o [índice de casos](../../../README.md); esta página preserva a coleta conjunta.

## Inventário cadastral

Exportação fornecida: 9 contas, sendo 8 identidades fictícias EMP0001–EMP0008 e uma conta administrativa, identificada aqui como ADMIN-LAB-001. Todas aparecem como Member e habilitadas. Member não significa administrador. EMP0009 não consta deste inventário.

| Matrícula e nome | Cargo |
|---|---|
| EMP0001<br>Ana Ribeiro | Analista Financeiro<br>**Departamento:** Financeiro<br>**Habilitada:** True |
| EMP0002<br>Bruno Costa | Analista de Suporte<br>**Departamento:** Suporte<br>**Habilitada:** True |
| EMP0003<br>Carla Mendes | Assistente Financeiro<br>**Departamento:** Financeiro<br>**Habilitada:** True |
| EMP0004<br>Diego Rocha | Terceiro de Sistemas<br>**Departamento:** TI<br>**Habilitada:** True |
| EMP0005<br>Elisa Martins | Analista de RH<br>**Departamento:** RH<br>**Habilitada:** True |
| EMP0006<br>Felipe Gomes | Analista Financeiro<br>**Departamento:** Financeiro<br>**Habilitada:** True |
| EMP0007<br>Gabriela Santos | Analista de Suporte<br>**Departamento:** Suporte<br>**Habilitada:** True |
| EMP0008<br>Henrique Oliveira | Analista de RH<br>**Departamento:** RH<br>**Habilitada:** True |

Carla permanece habilitada apesar do desligamento na fonte de RH: a divergência do cenário simulado ainda não foi corrigida e será tratada no futuro Leaver. A expiração de Diego no AD não comprova corte automático no Entra.

## Grupos e autoria

- [01 — GG_FIN_READ](01-membros-financeiro.png): Ana e Felipe na captura de membros.
- [02 — GG_RH_READ](02-membros-rh.png): Elisa e Henrique na captura de membros.
- A auditoria abaixo comprova inclusões de Bruno/Gabriela no GG_SUP_TICKET e owners nos três grupos. Os eventos demonstram alterações naquele momento; não substituem uma exportação completa do estado atual dos grupos.

## Complemento — preparação do Leaver de Carla

[03 — GG_FIN_READ com Carla](03-membros-financeiro-com-carla.png): nova captura recebida em 22/09 mostra Ana, Carla e Felipe como membros diretos. A captura 01 permanece como estado anterior. Inclusão informada pelo operador, sem horário de evento visível na nova imagem.

Preparação controlada do futuro IAM-003: conta residual de desligada e associação ao grupo. Não representa concessão válida pela matriz de cargos nem comprova acesso a aplicação. A auditoria abaixo é a exportação inicial. A [exportação complementar](04-auditoria-inclusao-carla.md) confirmou Add member to group com success às 13:53:22 (UTC-03:00), em 22/09. Nenhuma correção do Leaver foi executada nesta preparação.

## Extrato de auditoria

Eventos selecionados: criação de usuários/grupos, inclusão de membros e owners. Horário convertido de UTC para UTC−03:00. Nomes de usuários correlacionados por ID com o CSV; IDs, UPNs e dados de infraestrutura omitidos.

| Data/hora UTC−03:00 | Ação e alvo |
|---|---|
| 2026-09-21 11:59:32 | Add user: Carla Mendes<br>**Grupo:** —<br>**Resultado:** success |
| 2026-09-21 12:06:45 | Add user: Diego Rocha<br>**Grupo:** —<br>**Resultado:** success |
| 2026-09-22 10:23:10 | Add user: Elisa Martins<br>**Grupo:** —<br>**Resultado:** success |
| 2026-09-22 10:26:53 | Add user: Gabriela Santos<br>**Grupo:** —<br>**Resultado:** success |
| 2026-09-22 10:29:43 | Add user: Henrique Oliveira<br>**Grupo:** —<br>**Resultado:** success |
| 2026-09-22 10:48:37 | Add group: Grupo<br>**Grupo:** GG_SUP_TICKET<br>**Resultado:** success |
| 2026-09-22 10:48:39 | Add owner to group: ADMIN-LAB-001<br>**Grupo:** GG_SUP_TICKET<br>**Resultado:** success |
| 2026-09-22 10:50:12 | Add group: Grupo<br>**Grupo:** GG_RH_READ<br>**Resultado:** success |
| 2026-09-22 10:50:14 | Add owner to group: ADMIN-LAB-001<br>**Grupo:** GG_RH_READ<br>**Resultado:** success |
| 2026-09-22 10:51:29 | Add member to group: Gabriela Santos<br>**Grupo:** GG_SUP_TICKET<br>**Resultado:** success |
| 2026-09-22 10:59:42 | Add member to group: Elisa Martins<br>**Grupo:** GG_RH_READ<br>**Resultado:** success |
| 2026-09-22 10:59:42 | Add member to group: Henrique Oliveira<br>**Grupo:** GG_RH_READ<br>**Resultado:** success |
| 2026-09-22 11:00:33 | Add member to group: Bruno Costa<br>**Grupo:** GG_SUP_TICKET<br>**Resultado:** success |
| 2026-09-22 11:04:26 | Add owner to group: ADMIN-LAB-001<br>**Grupo:** GG_FIN_READ<br>**Resultado:** success |

## Origem e limites

[Conferência em 23/09 para a reconciliação](05-conferencia-reconciliacao-2026-09-23.md): cadastro de Carla/Gabriela reaproveitado do CSV, evidências de grupos e lacunas de coleta. Sem nova consulta ao tenant.

CSV completo, JSON completo e captura administrativa preservados sem alteração em área privada. A data do CSV vem da coleta informada/nome do arquivo, sem horário de exportação por linha. Grupos Entra não estão integrados ao recurso SMB; as associações não comprovam acesso a aplicação. Senhas não foram lidas nem incluídas.

- SHA-256 de `exportUsers_2026-9-22.csv`: `47fb8a68e4ccd4717d5d81025ccccd607c7c52fdab1ad9998571eaacab35a1a0`.
- SHA-256 de `AuditLogs_2026-09-22.json`: `b4134e720a9f793955caa2e1c76fe48cae19c69d341499e2a85a1a89ecff7a7b`.

[Voltar às evidências por caso](../../../README.md).

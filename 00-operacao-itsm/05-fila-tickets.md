# Fila de tickets do laboratório

**Como acompanhar um caso.** Comece pelo problema, estado anterior e regra. Leia as ações, abra as provas na ordem indicada e termine pela validação e pelo fechamento. As datas orientam a sequência. Complementos posteriores trazem sua própria data.

[Matriz geral fictícia — departamento/cargo → recurso → grupo/permissão](MAT-2026-09-29-acessos-por-sistema.md#catalogo-acessos). A [relação com cada ticket](MAT-2026-09-29-acessos-por-sistema.md#uso-nos-tickets) distingue a regra histórica da consolidação de 29/09. A matriz define o esperado; evidências demonstram o observado.

**Quando consultar as fontes:** antes da mudança, leia o fundamento e a versão de RH/regra citada no caso; depois, compare a nova coleta com esse esperado. O recorte relevante dá acesso ao [RH fictício completo da versão utilizada](../evidencias/sanitizadas/fontes-rh/README.md). RH informa vínculo e cadastro; matriz e decisão definem acesso. CSV/JSON são formatos, não indicam sozinhos se o conteúdo é regra, inventário ou resultado. Nos casos técnicos de senha/MFA, sessões e conta de serviço, use a política/finalidade pertinente, sem acrescentar RH sem relação com o controle.

| Ticket | Objetivo | Resultado documentado |
|---|---|---|
| [IAM-001](#iam-001) | Provisionar Felipe no Entra | Identidade/grupo comprovados; cadastro complementado em 10/09. |
| [IAM-002](#iam-002) | Mover de Suporte para Financeiro | Fechado: Suporte retirado/negado, Financeiro validado e comparação final conforme. |
| [IAM-003](#iam-003) | Leaver de Carla no Entra | Fechado: conta/grupo tratados, revogação auditada, entrada bloqueada e comparação final conforme. |
| [IAM-004](#iam-004) | Encerrar acesso de terceiro por prazo | Fechado em 29/09. Expiração no AD validada, conta no Entra bloqueada, revogação dos tokens de renovação auditada e comparação final conforme. |
| [IAM-005](#iam-005) | Executar rotina com conta de serviço | Duas execuções, escritas indevidas negadas e desativação final. |
| [IAM-006](#iam-006) | Restabelecer autenticação | Alteração/redefinição de senha e entradas posteriores confirmadas. |
| [IAM-007](#iam-007) | Verificar cadastro e uso de MFA | Método cadastrado e uso comprovados separadamente. |
| [IAM-008](#iam-008) | Avaliar acesso direto | Fechado: acesso por grupo mantido; permissão individual não concedida. |
| [IAM-009](#iam-009) | Investigar acesso após remoção de grupo | Leitura persistiu na conexão anterior. Nova conexão aceita, leitura negada. Leitura restabelecida após restaurar o grupo e reconectar. |
| [IAM-010](#iam-010) | Recertificar acessos e avaliar conflito SoD | Fechado em 29/09: decisões e tratamentos registrados; TI, SoD e conferência final AD concluídos no escopo documentado. |
| [IAM-011](#iam-011) | Preparar e ativar Ana | Pré-admissão bloqueada; ativação, grupo, troca de senha e entrada com MFA. |

**Procedimento complementar:** [PROC-BG-001 — Acesso de emergência](PROC-BG-001-acesso-emergencia.md): teste administrativo validado em 24/09; independência da autenticação e custódia a validar. Não altera a contagem dos 11 cenários.

**Solicitação complementar:** [REQ-GUEST-001 — Convidado externo B2B](REQ-GUEST-001.md): fechado em 25/09; convite, sponsor e aceite em 22/09; conta desabilitada, revogação auditada e estado final sem grupos/aplicações/papéis no resumo do portal. Registro separado dos 11 cenários IAM do plano.

**Em andamento** · [CIAM-001 — Recuperação de acesso PJ](CIAM-001-recuperacao-de-acesso-pj.md) · [Login e autorização verificados no laboratório corporativo](../evidencias/sanitizadas/CIAM-001/README.md). A recuperação PJ e os indicadores seguem planejados.

<a id="iam-001"></a>

# IAM-001 — Provisionamento de identidade — EMP0006

- Ambiente: laboratório fictício — Microsoft Entra ID Free
- Tipo: requisição de provisionamento
- Identidade: EMP0006 — Felipe Gomes
- Abertura: 2026-09-03
- Fechamento registrado: 2026-09-04
- Status registrado: Resolvido
- Acompanhamento documental: [REV-IAM-001-01](acompanhamentos.md), concluído em 2026-09-10 após validação do CSV (evidência 07); responsável Wesley
- SLA didático definido: 1 dia útil
- Tickets relacionados: IAM-006 e IAM-007

## Contexto e objetivo

Criar a conta de Felipe no Entra, preencher os atributos conforme o RH
e associá-la ao GG_FIN_READ, seguindo a regra de acesso do cargo.

## Estado anterior

Felipe estava ativo no RH, mas ainda não possuía conta no tenant,
conforme o registro do atendimento.

## Aprovação e fundamento

- [Fonte de RH — recorte de Felipe e arquivo completo](../evidencias/sanitizadas/IAM-001/00-fonte-rh-felipe.md), versão
  de 2026-08-29: EMP0006, Analista Financeiro, área Financeiro,
  gestor Carlos Lima.
- [Matriz de acesso](../evidencias/sanitizadas/IAM-001/EV-IAM-001-02-regra-matriz.csv):
  Analista Financeiro → GG_FIN_READ.
- Aprovador previsto: Gestor Financeiro.
- Aprovação simulada para fins didáticos.

## Ações realizadas

- **Concluído:** Conta cloud-only criada e associada ao GG_FIN_READ.
- **Concluído:** Employee ID EMP0006 e departamento Financeiro preenchidos.
- **Concluído — 04/09:** exportar inventário e conferir matrícula.
- **Concluído — 10/09, complemento:** conferir o cargo no novo CSV; o preenchimento original foi informado no atendimento.

## Validação

A auditoria confirmou criação, departamento Financeiro, conta habilitada e associação ao grupo. O inventário de 04/09 confirmou a identidade e a matrícula, mas não continha a coluna de cargo.

**Medidas do caso.** Uma conta criada, uma associação direta ao grupo previsto e quatro campos cadastrais iguais ao RH na exportação de 10/09 (nome, matrícula, cargo e departamento). A [trilha de provas](../evidencias/sanitizadas/IAM-001/README.md) mostra a criação, a associação e a conferência posterior.

## Teste de acesso

Não realizado: o grupo não está integrado a uma aplicação. A evidência comprova provisionamento e associação ao grupo, sem afirmar acesso permitido ou negado ao recurso.

## Evidências

[Roteiro do IAM-001](../evidencias/sanitizadas/IAM-001/README.md): Felipe, do fundamento à conferência cadastral.

| Ordem | Etapa e propósito | Provas do assunto |
|---|---|---|
| 1 | Definir identidade e acesso esperado | [01 — RH: recorte e fonte completa](../evidencias/sanitizadas/IAM-001/00-fonte-rh-felipe.md) e [02 — regra do cargo](../evidencias/sanitizadas/IAM-001/EV-IAM-001-02-regra-matriz.csv). |
| 2 | Comprovar provisionamento e associação | [03 — criação da conta](../evidencias/sanitizadas/IAM-001/EV-IAM-001-03-add-user.md) e [04 — inclusão no grupo](../evidencias/sanitizadas/IAM-001/EV-IAM-001-04-add-member-group.md). |
| 3 | Conferir o cadastro exportado | [05 — matrícula no inventário](../evidencias/sanitizadas/IAM-001/EV-IAM-001-05-inventario-employee-id.md). |
| 4 | Complementar o cargo em 10/09 | [07 — confirmação no CSV](../evidencias/sanitizadas/IAM-001/EV-IAM-001-07-cargo-inventario-2026-09-10.md). Complemento posterior, sem alterar o fechamento de 04/09. |

## Riscos e reversão

Risco: concessão de grupo incompatível com a necessidade autorizada.

Se a concessão for considerada inválida, remover a associação indevida
e avaliar o bloqueio da conta conforme o procedimento, preservando os logs.

## Limitações e pendências

- O grupo não está integrado ao sistema financeiro; não houve teste de acesso ao recurso.
- A correlação entre RH e Entra foi manual.
- A captura 06 é uma tela de edição, sem confirmação de salvamento. O CSV 07 comprova o estado cadastral de 10/09, mas não demonstra retroativamente o cargo em 03/09.

## Fechamento

Resolvido em 04/09/2026, com criação, matrícula e associação ao grupo comprovadas. Em 10/09, o CSV 07 concluiu REV-IAM-001-01, sem alteração de conta por esta revisão. A evidência posterior complementa a conferência cadastral e não modifica a data original do fechamento.

<a id="iam-002"></a>

# IAM-002 — Mover de Suporte para Financeiro — EMP0007

- Ambiente: laboratório fictício — AD DS/SMB e Microsoft Entra ID cloud-only, sem sincronização
- Tipo: requisição de mudança de função — Mover/JML
- Identidade: EMP0007 — Gabriela Santos
- Abertura e preparação: 2026-09-22
- Status: Fechado — Mover validado no escopo
- Responsável pela execução: Wesley
- Execução e fechamento: 2026-09-28

## Contexto e objetivo

Transferir Gabriela de Suporte para Financeiro, removendo o acesso antigo antes de conceder o novo. Preservar a identidade e comprovar ausência de acesso acumulado. Em 22/09 foi preparada somente a referência inicial para comparação.

## Estado anterior

Na preparação, Gabriela estava habilitada no AD, EMP0007, Analista de Suporte, OU Suporte. Pertencia ao GG_SUP_TICKET, membro de DL_SUP_TICKET_READ. A DL concede leitura no recurso fictício SuporteLab. O inventário do Entra registra a mesma matrícula e área em uma conta independente.

## Aprovação e fundamento

- Preparação do laboratório solicitada por Wesley em 22/09.
- [Fonte anterior de RH — 23/09](../evidencias/sanitizadas/fontes-rh/rh-2026-09-23.csv): EMP0007 em Suporte, Analista de Suporte, gestora Daniela Alves; preservada como referência inicial.
- **Evento simulado de RH registrado em 28/09/2026, com vigência em 28/09/2026:** o [recorte da fonte RH, com acesso ao arquivo completo](../evidencias/sanitizadas/IAM-002/12-fonte-rh-mover-2026-09-28.md) registra EMP0007 como Analista Financeiro, área Financeiro, gestor Carlos Lima. Nova fonte copiada da versão de 23/09; somente cargo, área e gestor de Gabriela foram alterados. Matrícula, admissão, status ATIVO e demais pessoas preservados.
- Decisão simulada registrada em 28/09/2026: os responsáveis fictícios de Suporte (Daniela Alves) e Financeiro (Carlos Lima) autorizam transferir EMP0007 para Financeiro, retirando GG_SUP_TICKET antes de conceder GG_FIN_READ, mantendo a identidade existente e sem acumulação dos dois acessos. Execução técnica: Wesley.
- **Horário fictício da decisão no cenário: 28/09/2026, 10:53 UTC−03:00**, escolhido como 15 minutos antes das 11:08 mostradas no relógio da captura do Entra. Esse horário compõe a simulação; não é timestamp de auditoria nem comprovação de aprovação real prévia. Fonte de RH e decisão não comprovam execução nos diretórios.

<a id="iam-002-regra-acesso"></a>

### Matriz de acesso — referência do Mover

[Matriz consolidada de 29/09 — população e catálogo por sistema](MAT-2026-09-29-acessos-por-sistema.md). Vínculo explicitado na revisão documental de 06/10/2026. A matriz consolida as regras para avaliações posteriores; a autorização da execução de 28/09 é a decisão simulada registrada acima.

Aplicação da regra à Gabriela, conforme RH, necessidade e escopo do caso:

| Perfil / sistema | Acesso esperado | Recurso e validação |
|---|---|---|
| Financeiro / Analista Financeiro ativa, EMP0007 | Consulta de relatórios autorizada por Carlos Lima no cenário; preservar identidade e retirar Suporte | Área e cargo descrevem o perfil; não autorizam todos os recursos do departamento. |
| AD | GG_FIN_READ → DL_FIN_RELATORIOS_READ; sem GG_SUP_TICKET | RelatoriosFin: leitura permitida e criação negada; SuporteLab: leitura negada após retirada. |
| Entra | Habilitada, cadastro financeiro, GG_FIN_READ presente e GG_SUP_TICKET ausente | Cadastro e associação; nenhuma aplicação financeira integrada e testada. |

A matriz é referência do **esperado**; as capturas, auditoria e comparação abaixo documentam o **observado**.

## Ações realizadas

- **Concluído:** conferir cadastro e associação ao grupo global (01–02).
- **Concluído:** preparar associação GG/DL e permissões NTFS/SMB de leitura (03–04).
- **Concluído, conforme operador:** retirar a exigência de troca de senha para o teste do laboratório (05), sem alegar troca realizada pela usuária.
- **Concluído:** conectar como Gabriela, ler o arquivo e observar criação de arquivo negada (06–07).
- **Concluído — 23/09:** reconciliar RH × CSV Entra de 22/09 por matrícula; Gabriela conforme em habilitação e departamento Suporte, preservando o estado anterior ao Mover.
- **Concluído — 23/09, complemento:** nova exportação confirma Gabriela True/Suporte; comparação posterior ao Leaver de Carla mantém as duas regras conformes, sem executar o Mover.
- **Concluído — 28/09:** preparar fonte de RH com a mudança vigente; versão anterior preservada, nove registros mantidos e alteração limitada aos três campos de EMP0007.
- **Concluído — 28/09:** coletar estado anterior no AD (11:01:02 UTC−03:00) e perfil no Entra (relógio da estação às 11:08); registrar decisão simulada e reversão prevista.
- **Concluído — 28/09:** retirar Suporte, confirmar ausência no grupo e leitura negada após conexão explícita; atualizar cadastro, conceder Financeiro e comprovar leitura permitida/criação negada (15–19).
- **Concluído — 28/09:** alterar no Entra, conforme auditoria de remoção → cadastro → inclusão (22); conferir identidade/cadastro/grupos finais (20–21) e confrontar RH/regra de acesso com exportações finais: seis verificações conformes no relatório consolidado (23). As rotinas PowerShell de cadastro e grupos estão vinculadas aos respectivos resultados nessa evidência.
- **Concluído — 28/09, à tarde:** a análise do inventário AD do IAM-010 encontrou Gabriela ainda em OU Suporte; após a decisão de 16:14, mover para OU Financeiro, conferir identidade/grupo preservados e retestar (24–28). Comparação posterior em PowerShell confirma a localização e os campos preservados (29).

## Validação e teste de acesso

Em 22/09, UTC−03:00: associação GG/DL às 11:26:08; ACL e compartilhamento às 11:35:49; conexão como EMPRESA\gabriela.santos e leitura às 11:57:15; criação de arquivo negada às 11:58:50. Estado inicial demonstrado, sem evidência de mudança de área nesta data.

Em 23/09 às 16:57:25 UTC−03:00, a captura da reconciliação apresenta duas verificações conformes para EMP0007: habilitação True/True e departamento Suporte/Suporte. A fonte observada continua sendo o CSV de 22/09; grupos e acessos efetivos não foram comparados pelo script.

Em 28/09, Suporte ausente no AD às 11:33:46 e leitura negada às 11:36:50. Cadastro e grupos finais às 11:42:55; leitura financeira permitida às 11:52:39 e criação negada às 11:54:34. Auditoria Entra confirma remoção às 11:56:12, cadastro às 11:58:04 e inclusão às 11:58:42 (UTC−03:00). Nova comparação após as mudanças: seis regras conformes e zero exceções no escopo, com fontes e limites na prova 23.

**Medidas do caso.** Três testes SMB na rodada da manhã, com uma permissão e duas negativas esperadas. No Entra, [6 de 6 verificações conformes](../evidencias/sanitizadas/IAM-002/23-comparacao-final.md#resultado) para a mesma identidade. A rodada de reteste após a mudança de OU está registrada à parte.

**Como foi feita a reconciliação:** as rotinas PowerShell de 28/09 importaram os CSVs e relacionaram EMP0007 às contas de cada sistema. `conferir-coleta-2809.ps1` comparou habilitação, departamento e cargo com o RH; `Compare-DepartmentMembership.ps1` comparou as associações com a matriz na rodada posterior do IAM-010. O propósito era verificar **esperado × observado**, identificando cadastro divergente ou grupo ausente/excedente. A [prova 23](../evidencias/sanitizadas/IAM-002/23-comparacao-final.md) reúne o resultado final Entra e explica separadamente a origem da tabela, os resultados PowerShell e seus limites. [Scripts e entradas](../05-automacao/IAM-002/README.md).

## Evidências

[Roteiro completo do IAM-002](../evidencias/sanitizadas/IAM-002/README.md). Siga as etapas abaixo de cima para baixo; o índice abre na mesma sequência. As provas de Suporte de 22–23/09 vêm antes da mudança de 28/09.

| Ordem / quando | Etapa e motivo | Abrir as provas da etapa |
|---|---|---|
| 1 — 22/09 | Preparar e demonstrar o acesso original de Suporte | [01–07 — cadastro, GG/DL, ACL/SMB, ajuste do teste, leitura e criação negada](../evidencias/sanitizadas/IAM-002/README.md#preparacao-suporte). São testes anteriores ao Mover. |
| 2 — 23/09 | Preservar cadastro/grupos e comparações ainda em Suporte | [08–11 — conferências anteriores](../evidencias/sanitizadas/IAM-002/README.md#conferencias-anteriores). Somente os resultados de Gabriela; fontes conjuntas identificadas como suporte. |
| 3 — 28/09, antes de executar | Definir perfil/acesso esperado e coletar o estado imediatamente anterior | [12–14 — RH, decisão simulada e antes no AD/Entra](../evidencias/sanitizadas/IAM-002/README.md#mudanca-e-estado-anterior). A [regra financeira](#iam-002-regra-acesso) explica o esperado; as capturas mostram o observado. |
| 4 — 28/09, 11:33–11:54 | Retirar Suporte, validar a negação, conceder Financeiro e testar | [15–19 — alteração e testes no AD](../evidencias/sanitizadas/IAM-002/README.md#execucao-ad), na ordem: grupo removido → Suporte negado → cadastro/grupos finais → leitura financeira → criação negada. |
| 5 — 28/09, 11:56 em diante | Executar separadamente no Entra e conferir após as mudanças | [22 → 20–21 → 23 — auditoria, consultas e conferência final](../evidencias/sanitizadas/IAM-002/README.md#execucao-entra). Os eventos auditados antecedem as telas; seis verificações conformes. Na prova 23, as comparações PowerShell posteriores estão identificadas como complemento. |
| 6 — 28/09, 15:52–16:59 | Identificar a OU no inventário AD, decidir o alinhamento, mover, retestar e comparar | [24–29 — OU antes/depois, testes e comparação PowerShell](../evidencias/sanitizadas/IAM-002/README.md#complemento-ou). Complemento posterior ao Mover da manhã, preservando a identidade e o grupo. |

Na etapa 6, a leitura do `DistinguishedName` revelou que Gabriela ainda estava na OU Suporte. Após a [decisão de 16:14](REV-2026-09-28-escopo-reconciliacao.md), a comparação em PowerShell confirmou a OU Financeiro para o mesmo ObjectGUID. [Prova 29 — inventários antes/depois e método de comparação](../evidencias/sanitizadas/IAM-002/29-conferencia-ou-ad.md).

## Riscos e reversão

Riscos: acumular acessos entre áreas e confundir remoção de grupo com encerramento de contexto SMB. Testes registram conexão explícita e resultado no recurso. Reversão prevista, não executada. Em caso de reversão autorizada, retirar a concessão nova, restaurar atributos/grupo anterior e retestar. Não alterar ACL compartilhada nem outros membros para revogar apenas Gabriela.

## Limitações e pendências

Recurso é pasta de teste, sem integração com sistema de chamados. Negativo comprova criação negada pela combinação SMB/NTFS; não testa exclusão ou edição existente. Ajuste de senha tem captura de edição e relato do operador. AD e Entra não sincronizam. Fonte de RH e decisão simulada registradas em 28/09; horário da decisão fictício, sem cálculo de SLA. A prova 16 mostra /delete com erro 2250, não uma desconexão bem-sucedida; a conexão e a leitura negada estão visíveis. Não foram avaliados todos os caminhos de acesso/sessões ou Manager. A comparação final da manhã não inclui OU; a localização foi comprovada separadamente no complemento 24–28 da tarde, sem auditoria completa de GPO/delegação. Entra comprova cadastro, grupos e operações, sem teste em aplicação integrada.

## Fechamento

**Fechado em 28/09/2026.** Identidade preservada, Suporte retirado, leitura antiga negada, Financeiro permitido somente no escopo testado e cadastro/grupos conferidos nos dois diretórios independentes. Comparação final conforme. A preparação histórica permanece preservada; SoD/recertificação foram concluídos posteriormente no IAM-010.

<a id="iam-003"></a>

# IAM-003 — Leaver e divergência entre RH e Entra — EMP0003

- Ambiente: laboratório fictício — Microsoft Entra ID cloud-only
- Tipo: tratamento de desligamento — Leaver/JML
- Identidade: EMP0003 — Carla Mendes
- Abertura e fechamento: 2026-09-23
- Status: Fechado
- Responsável pela execução: Wesley
- Validação final: nova comparação após as mudanças, em 23/09/2026

## Contexto e objetivo

Corrigir a incompatibilidade entre RH desligado e conta habilitada com associação financeira. Validar conta, associação, ação sobre sessões e nova entrada, preservando o antes/depois.

## Estado anterior

[Fonte RH usada em 23/09 — recorte de Carla e arquivo completo](../evidencias/sanitizadas/IAM-003/00-fonte-rh-carla.md): DESLIGADO desde 28/08. Conta criada em 21/09 para reproduzir a divergência; não se alega acesso contínuo desde agosto. CSV de 22/09 e perfil de 23/09 mostram habilitação; GG_FIN_READ presente. Telas de papéis de diretório e aplicações retornaram sem atribuições no escopo consultado.

## Aprovação e fundamento

- Regra: conta desabilitada e associação financeira retirada para EMP0003 desligada.
- Decisão simulada solicitada por Wesley: desabilitar conta, retirar GG_FIN_READ e revogar sessões. Registro documental às 17:10; consulta do relógio às 17:10:52 e bloqueio auditado às 17:10:26. Não se comprova aprovação anterior à ação.
- Wesley atua como responsável técnico/executor. Tela de owner do grupo não equivale a aprovação de negócio nem prova papel administrativo do tenant.

## Ações realizadas

- **Concluído:** preservar RH, exportação e provas do estado anterior.
- **Concluído:** comparar por matrícula; identificar habilitação incompatível e conferir associação financeira separadamente.
- **Concluído:** desabilitar conta, revogar refresh tokens e remover GG_FIN_READ, com auditoria success.
- **Concluído:** validar perfil desabilitado, ausência de grupos na consulta e nova entrada bloqueada.
- **Concluído:** repetir comparação com CSV de 23/09; Carla conforme. Conta preservada, sem exclusão.

## Validação e teste de acesso

Em 23/09, UTC−03:00: bloqueio às 17:10:26; atualização StsRefreshTokensValidFrom às 17:15:36; remoção do grupo às 17:17:18. Às 17:29:19, AMC PROD registra 50057 — conta desabilitada. A captura de bloqueio complementa o sign-in.

Após as mudanças, nova comparação confirmou Carla com habilitação False esperada / False observada: uma regra conforme e nenhuma exceção para EMP0003. A conta passou a corresponder ao RH desligado. O arquivo original contém também duas verificações de Gabriela, identificadas como contexto compartilhado na prova 08. Grupos foram validados por tela/auditoria, não por esse comparador.

**Medidas do caso.** Três ações auditadas, uma nova entrada negada e uma divergência cadastral resolvida. A [trilha do Leaver](../evidencias/sanitizadas/IAM-003/README.md#execucao) registra cinco eventos de auditoria para as três ações.

## Evidências

[Roteiro do IAM-003](../evidencias/sanitizadas/IAM-003/README.md): somente Carla/EMP0003, com cada ação ligada à sua validação.

| Ordem | Etapa e propósito | Provas do assunto |
|---|---|---|
| 1 | Delimitar o esperado e o estado anterior | [RH de Carla: DESLIGADO](../evidencias/sanitizadas/IAM-003/00-fonte-rh-carla.md) → [perfil, grupo, papéis e aplicações](../evidencias/sanitizadas/IAM-003/README.md#estado-anterior). |
| 2 | Demonstrar a divergência cadastral | [Exceção EMP0003](../evidencias/sanitizadas/reconciliacao-2026-09-23/excecoes-entra.csv): False esperado pela regra do Leaver / True observado no Entra. |
| 3 | Decisão e responsabilidade | [Registro e apoio do owner](../evidencias/sanitizadas/IAM-003/README.md#decisao): simulação; a captura 01 não é aprovação de negócio. |
| 4 | Comprovar as três ações | [05 — auditoria do bloqueio, revogação e retirada do grupo](../evidencias/sanitizadas/IAM-003/05-auditoria-leaver.md). [Localizar e interpretar a revogação](../evidencias/sanitizadas/IAM-003/05-auditoria-leaver.md#revogacao). |
| 5 | Validar estado e tentativa de entrada | [02 — perfil bloqueado](../evidencias/sanitizadas/IAM-003/02-carla-conta-desabilitada.png), [03 — sem grupos](../evidencias/sanitizadas/IAM-003/03-carla-sem-grupos.png) e **[06 — entrada negada: log e captura 04](../evidencias/sanitizadas/IAM-003/06-sign-in-bloqueado.md)**. |
| 6 | Comparar novamente com o RH | [08 — resultado final de Carla](../evidencias/sanitizadas/IAM-003/08-validacao-final.md): habilitação False/False, conforme. O CSV original também contém Gabriela; suas linhas são contexto da execução compartilhada. |

## Riscos e reversão

Reativação indevida pode restaurar acesso por concessões mantidas. Eventual reversão exige decisão justificada e revisão dos acessos; não restaurar automaticamente o estado incompatível com RH desligado. Sessões revogadas exigem nova autenticação, não simples reversão do evento.

## Limitações e pendências

Grupo cloud sem recurso financeiro integrado; sem teste de arquivo no Entra. Azure RBAC e permissões internas de aplicações não foram auditados. Revogação registrada não comprova fim imediato de toda sessão própria de aplicação. AD independente está fora deste caso. Sem cálculo de SLA desde o desligamento fictício. Nenhuma pendência de fechamento no escopo definido.

**Aplicação integrada.** Conferir a sessão do aplicativo e as automações da pessoa após o bloqueio. O [CIAM-001](CIAM-001-recuperacao-de-acesso-pj.md#critérios-de-aceite-e-provas) prevê retestar o acesso com sessão aberta após a retirada do vínculo PJ. [Revogação de sessões](https://learn.microsoft.com/en-us/entra/identity/users/users-revoke-access)

## Fechamento

Fechado em 23/09: conta desabilitada, associação financeira removida, ação de revogação auditada, nova entrada bloqueada e exceção de habilitação corrigida na comparação posterior. Exclusão da conta não faz parte do critério.

<a id="iam-004"></a>

# IAM-004 — Encerramento de terceiro — EMP0004

- Ambiente: laboratório fictício — AD DS e Entra independentes, sem sincronização
- Identidade: Diego Rocha — EMP0004
- Tipo: encerramento de acesso de terceiro por prazo
- Registro: 2026-09-28
- Status: Fechado em 29/09/2026 — expiração/autenticação AD, bloqueio/revogação Entra, contadores de concessões zero e comparação cadastral comprovados
- Responsável de negócio no cenário: Fernanda Souza
- Execução técnica: Wesley
- Encerramento vigente: **29/09/2026 às 08:00, horário de Brasília (UTC−03:00)**

## Contexto e objetivo

Encerrar o acesso do terceiro no início da manhã de 29/09 por **término da vigência simulada do vínculo**, registrada no RH e neste ticket. A lacuna de TI na matriz foi identificada separadamente no IAM-010 e não é a causa da expiração. Não conceder acesso novo ao terceiro encerrado para preencher essa lacuna. Configurar a expiração da conta AD e verificar uma nova autenticação após o prazo, tratando separadamente o encerramento no Entra. A conta e a matrícula existentes são preservadas.

## Regra e decisão simulada

Wesley definiu o prazo acima para o cenário didático. A [linha de Diego na fonte RH vigente](../evidencias/sanitizadas/IAM-004/00-fonte-rh-encerramento.md) registra desligamento em 29/09/2026, mantendo admissão em 01/06/2026. O horário exato de vigência é definido neste ticket. Em 28/09, o status do RH permanece ATIVO; após a vigência, registrar DESLIGADO e conferir os diretórios. Não é uma aprovação corporativa real.

## Ações realizadas

1. **Concluído:** definir prazo e atualizar a data de desligamento na fonte de RH vigente.
2. **Concluído:** [consulta AD de 28/09 às 17:11:26 UTC−03:00](../evidencias/sanitizadas/IAM-004/README.md) confirma EMP0004, Enabled=True e AccountExpirationDate=29/09/2026 08:00:00.
3. **Concluído em 29/09:** Enabled=True com prazo vencido às 11:08; runas retorna erro 1793 (conta expirada) às 11:16:33. [Provas 02–03](../evidencias/sanitizadas/IAM-004/README.md).
4. **Concluído e auditado em 29/09:** bloqueio Entra às 11:19:45 e revogação às 11:19:56, com perfil bloqueado e eventos success.
5. **Concluído em 29/09:** atualizar o RH para DESLIGADO e [comparar com o CSV Entra recebido às 11:55](../evidencias/sanitizadas/IAM-004/07-comparacao-final.md). A comparação confirma EMP0004 único, mesmo Object ID e accountEnabled=False. A [captura das 11:58](../evidencias/sanitizadas/IAM-004/08-entra-zero-concessoes.png) registra zero concessões nos contadores consultados.

## Evidências

[Roteiro do IAM-004](../evidencias/sanitizadas/IAM-004/README.md): configuração do prazo, efeito observado e tratamento separado no Entra.

| Ordem | Etapa e propósito | Provas do assunto |
|---|---|---|
| 1 | Aplicar o prazo antes do término | [01 — expiração configurada](../evidencias/sanitizadas/IAM-004/01-expiracao-configurada.png), em 28/09. |
| 2 | Validar o efeito depois do término | [02 — prazo vencido](../evidencias/sanitizadas/IAM-004/02-ad-prazo-vencido.png) e [03 — autenticação recusada por expiração](../evidencias/sanitizadas/IAM-004/03-ad-autenticacao-conta-expirada.png). |
| 3 | Encerrar no Entra independente | [06 — auditoria](../evidencias/sanitizadas/IAM-004/06-audit-encerramento-extrato.json), [04 — perfil/sessões](../evidencias/sanitizadas/IAM-004/04-entra-bloqueio-vigencia-sessoes.png). |
| 4 | Conferir o estado final | [07 — comparação cadastral](../evidencias/sanitizadas/IAM-004/07-comparacao-final.md) e [08 — contadores de concessões](../evidencias/sanitizadas/IAM-004/08-entra-zero-concessoes.png). |

## Validação e limites

As provas de 28 e 29/09 encadeiam configuração do prazo, expiração observada no teste de entrada, bloqueio e revogação no Entra, comparação cadastral e contadores finais. Os zeros das 11:58 descrevem o estado consultado de grupos, aplicações, papéis e licenças. Sessões existentes e permissões efetivas têm verificações próprias.

**Diferença de horário:** AD e Entra ainda não estavam sincronizados. A expiração configurada no AD não acionou o bloqueio da conta independente no Entra; esse tratamento foi manual, às 11:19:45, **3h19min45s após o prazo das 08:00**. O fechamento comprova o estado final, sem demonstrar encerramento simultâneo ou uso da conta nesse intervalo. Aprendizado: planejar a ação e a validação de cada sistema para o mesmo prazo; uma futura integração também precisará ter esse comportamento testado.

## Reversão e fechamento

Reabertura de acesso somente mediante nova decisão simulada justificada, com prazo explícito e reteste. Não remover o prazo nem reabilitar automaticamente a conta para conseguir um resultado de teste.

**Fechado em 29/09/2026.** Prazo aplicado, autenticação AD recusada por expiração, conta Entra bloqueada e revogação auditada, contadores de concessões zero e comparação cadastral conforme. Conta preservada sem nova concessão. [Matriz vigente](MAT-2026-09-29-acessos-por-sistema.md).

<a id="iam-005"></a>

# IAM-005 — Integração de conta de serviço — Relatórios financeiros

- Ambiente: laboratório fictício — AD DS, VM DC01
- Tipo: requisição de configuração e integração
- Identidade: svc_relatorio_fin — OU Contas-de-Servico
- Abertura: 2026-09-15
- Status: Fechado
- Responsável pela execução e manutenção: Wesley
- Fechamento: 2026-09-15

## Contexto e objetivo

Executar uma rotina com identidade de serviço: ler dados fictícios, gerar um resumo em pasta separada e testar as permissões permitidas e negadas.

## Estado anterior

Em 11/09, conta desabilitada, responsável Wesley, departamento Financeiro e integração pendente (01). Em 15/09, a consulta enviada pelo operador retornou somente Domain Users.

## Aprovação e fundamento

- Aprovação simulada do Gestor Financeiro registrada pelo operador em 15/09 para leitura da entrada e gravação da saída, sem privilégios administrativos; horário não informado.
- Modelo: svc_relatorio_fin → GG_SVC_RELATORIO_FIN → DL_FIN_RELATORIOS_READ / DL_FIN_SAIDA_WRITE. O GG_FIN_READ dos usuários foi preservado.
- Entrada: `C:\IAM-Lab\Relatorios-Financeiros\relatorio-teste.txt`; saída: `C:\IAM-Lab\Saidas-Relatorios-Financeiros\resumo.json`.
- Script: `C:\IAM-Lab\Scripts-Relatorios\gerar-resumo.ps1`, com leitura/execução para a rotina e alteração reservada à administração.

## Ações realizadas

- **Concluído:** conferir cadastro/grupos, responsável e corrigir AM-005 para IAM-005 na descrição, conforme operador.
- **Concluído:** configurar grupos e ACL da saída (02 e 03); conceder leitura do script, conforme atendimento.
- **Concluído:** configurar a tarefa sob svc_relatorio_fin, com RunLevel Limited, e a GPO LAB-IAM005-Logon-Servico para logon em lote e negação de logon local/RDP, conforme consultas do atendimento.
- **Concluído:** corrigir nome divergente do script e ausência de leitura; executar e repetir os testes (04 a 06).
- **Concluído:** desabilitar tarefa e conta, preservar provas e documentar manutenção da credencial (07).

## Validação

Em 15/09, horário de Brasília (UTC−03:00): primeira execução iniciou às 17:56:11 e gerou o resumo às 17:56:14; repetição iniciou às 18:00:35 e atualizou o resumo às 18:00:36. Ambas retornaram LastTaskResult=0. Os resumos registram EMPRESA\svc_relatorio_fin e duas linhas lidas. Estado final: tarefa Disabled e conta Enabled=False.

## Teste de acesso

- **Positivo:** leitura da entrada e criação/atualização do resumo na saída.
- **Negativo:** criação de arquivo de teste na entrada e alteração de arquivo descartável na pasta de scripts negadas, conforme resultado do script.
- **Logon:** configuração de restrições registrada no atendimento; não houve teste de tentativa interativa local/RDP anexado.

## Evidências

[Roteiro do IAM-005](../evidencias/sanitizadas/IAM-005/README.md): identidade da rotina, concessões, execução e desativação de 15/09.

| Ordem | Etapa e propósito | Provas do assunto |
|---|---|---|
| 1 | Preservar a referência inicial | [01 — conta ainda desabilitada em 11/09](../evidencias/sanitizadas/IAM-005/01-conta-desabilitada-2026-09-11.png). |
| 2 | Configurar acessos da rotina | [02 — grupos e ACL](../evidencias/sanitizadas/IAM-005/02-grupos-e-permissoes-saida.png) e [03 — propagação](../evidencias/sanitizadas/IAM-005/03-aplicacao-arquivos-subpastas.png). |
| 3 | Executar e conferir operações | [04 — primeira execução/testes](../evidencias/sanitizadas/IAM-005/04-primeira-execucao-testes.png) e [05 — resultado da tarefa](../evidencias/sanitizadas/IAM-005/05-primeira-execucao-resultado-zero.png). |
| 4 | Repetir e desativar | [06 — reexecução](../evidencias/sanitizadas/IAM-005/06-reexecucao-testes-e-resultado-zero.png) e [07 — tarefa/conta desabilitadas](../evidencias/sanitizadas/IAM-005/07-estado-final-desabilitado.png). |

[Script da mesma rotina](../05-automacao/IAM-005/README.md): apoio para interpretar os testes. A [retirada posterior de concessões em 29/09](../evidencias/sanitizadas/IAM-010/10-servico-remocao-concessoes.md) pertence ao IAM-010; explica a evolução da mesma conta após este fechamento.

## Riscos e reversão

Riscos: exposição da credencial, alteração do código e acesso excessivo. No fechamento de 15/09, conta/tarefa desabilitadas e grupos/ACLs ainda configurados. A retirada de três vínculos em 29/09 está documentada no IAM-010, como evolução posterior. Reversão: retirar concessões específicas e revisar a GPO antes de desvinculá-la. Manutenção: guardar a senha fora de script/Git; conferir validade e atualizar a credencial da tarefa quando alterada, com reteste. Rotação não testada.

## Limitações e pendências

- Conta AD tradicional, não gMSA; execução na DC01 é adaptação ao laboratório de uma VM, não arquitetura recomendada para produção.
- Script fornecido após os testes e anexado sem alterações; sintaxe revisada, sem nova execução. XML da tarefa e erros brutos não anexados. O negativo testa arquivo descartável; exclusão e alteração de ACL não foram testadas.
- GPO, tarefa e correções descritas conforme atendimento, sem exportação completa anexada. Sem cálculo de SLA.

## Fechamento

Demonstração concluída: execução com a identidade prevista, testes positivos/negativos, repetição com sucesso e desativação final. A rotina não permanece em operação.

<a id="iam-006"></a>

# IAM-006 — Restabelecimento de login — EMP0006

- Ambiente: laboratório fictício — Microsoft Entra ID Free
- Tipo: incidente de autenticação
- Identidade: EMP0006 — Felipe Gomes
- Abertura: 2026-09-03
- Fechamento registrado: 2026-09-04
- Status registrado: Resolvido
- SLA didático definido: 1 dia útil
- Horários dos eventos: UTC, em 2026-09-03
- Tickets relacionados: IAM-001 e IAM-007

## Contexto e objetivo

Investigar três entradas interrompidas no My Profile, com código 50055
e mensagem “The password is expired.”, e restabelecer a autenticação.

## Estado anterior

A conta havia sido provisionada no IAM-001 com senha temporária e
troca exigida no primeiro acesso, conforme o atendimento.
As tentativas investigadas não concluíram a autenticação.

## Análise

Nos três eventos, os detalhes registraram “Correct password” e êxito
da etapa de senha. Os logs de entrada correspondentes apontaram
expiração: a senha foi aceita, mas o login completo foi interrompido.

A auditoria mostrou cinco alterações recusadas pela política de senha,
uma alteração concluída às 20:12:18Z e, depois, uma tentativa de
redefinição por autoatendimento indisponível para Felipe às 20:14:27Z.

Os extratos não esclarecem por que foi solicitada recuperação/reset após a alteração bem-sucedida das 20:12:18; a sequência e o resultado posterior estão registrados, sem causa adicional comprovada.

## Ações realizadas

- **Concluído:** ADMIN-LAB-001 redefiniu a senha às 20:29:54Z.
- **Concluído:** Após nova interrupção às 20:32:12Z, Felipe concluiu uma alteração
  de senha às 20:33:21Z.
- **Concluído:** Logs foram preservados e correlacionados por identificadores
  mantidos somente no cofre privado.

## Validação

Foram confirmadas três entradas posteriores com status Êxito:

- 20:33:27Z — My Profile.
- 20:33:43Z — My Signins, com primeiro fator satisfeito pelo token.
- 20:34:08Z — My Signins, com notificação de aplicativo móvel e
  resultado “MFA completed in Azure AD”.

O campo de código de erro não foi preenchido no CSV exportado.

**Medida do caso.** Em 03/09, passaram **41 min 06 s** da primeira interrupção ao primeiro êxito observados para Felipe. [Linha do tempo](../evidencias/sanitizadas/IAM-006/README.md#linha-do-tempo)

## Evidências

[Roteiro do IAM-006 — linha do tempo de 03/09](../evidencias/sanitizadas/IAM-006/README.md#linha-do-tempo): falhas e intervenções estão intercaladas por horário. A tentativa das 20:32:12Z ocorreu **depois** da redefinição administrativa.

| Ordem | Etapa e propósito | Provas necessárias |
|---|---|---|
| 1 | Interpretar as primeiras interrupções | [01 — resultado geral](../evidencias/sanitizadas/IAM-006/EV-IAM-006-01-eventos-50055.md) e [02 — etapa de senha nos mesmos eventos](../evidencias/sanitizadas/IAM-006/EV-IAM-006-02-detalhes-autenticacao.md): eventos A/B. O evento C pertence à etapa posterior ao reset. |
| 2 | Acompanhar tentativas de troca, recuperação e reset | [03 — auditoria de senha em ordem de horário](../evidencias/sanitizadas/IAM-006/EV-IAM-006-03-eventos-senha.md). Conferir a nova interrupção C entre reset e troca final, na linha do tempo. |
| 3 | Validar o resultado posterior | [04 — entradas com êxito](../evidencias/sanitizadas/IAM-006/EV-IAM-006-04-login-posterior.md), após a troca das 20:33:21Z. |

## Riscos e reversão

Riscos: indisponibilidade da conta e redefinições repetidas sem diagnóstico.

Não há reversão direta para a senha anterior. Eventual nova recuperação
exige validação da identidade e procedimento autorizado, com novo registro.

## Limitações e pendências

- Os eventos comprovam autenticação, não acesso ao sistema financeiro.
- Não foi localizada etapa de autenticação correspondente às 20:33:27Z
  no arquivo exportado de detalhes.
- O uso de MFA não comprova quando o método foi cadastrado;
  essa investigação pertence ao IAM-007.
- Datas de abertura e fechamento vêm do atendimento.
  Os extratos públicos omitem identificadores privados.

## Fechamento

Causa identificada, tratamento registrado e autenticação posterior
bem-sucedida comprovada. Critério de resolução atendido.
Status final registrado: Resolvido.

**Complemento de 18/09.** [INC0010001 no ServiceNow PDI](../evidencias/sanitizadas/IAM-006/servicenow/README.md) documenta retrospectivamente classificação, investigação, tratamento e resolução.

<a id="iam-007"></a>

# IAM-007 — Verificação de cadastro e uso de MFA — EMP0006

- Ambiente: laboratório fictício — Microsoft Entra ID Free
- Tipo: requisição de verificação de MFA
- Identidade: EMP0006 — Felipe Gomes
- Abertura: 2026-09-08
- Fechamento: 2026-09-08
- Status: Resolvido
- Tickets relacionados: IAM-001 e IAM-006

## Contexto e objetivo

Verificar o cadastro e o estado atual do Microsoft Authenticator
de EMP0006 e comprovar seu uso em uma entrada bem-sucedida.

## Estado anterior

Já havia registro de uso de MFA em 2026-09-03T20:34:08Z,
conforme a EV-IAM-006-04. Na abertura deste ticket, faltava
verificar o método atual e localizar os eventos de cadastro.

## Ações realizadas

- **Concluído:** Consultados os métodos de autenticação em 2026-09-08.
- **Concluído:** Conferidos dois eventos de cadastro no CSV de auditoria.
- **Concluído:** Correlacionada a entrada com seus detalhes de autenticação.
- **Concluído:** Reunidas as evidências sanitizadas e a referência ao IAM-006.

## Validação

- **Cadastro, 03/09 às 20:19:20 UTC.** Duas atualizações bem-sucedidas do mesmo cadastro adicionaram dados do aplicativo e métodos.
- **Uso, 03/09 às 20:34:08 UTC.** Notificação móvel e MFA concluído no My Signins. Esse evento também aparece no IAM-006 e conta uma vez em uma consolidação.
- **Consulta, 08/09.** Authenticator disponível, com notificação como método padrão na consulta.

## Evidências

[Roteiro do IAM-007](../evidencias/sanitizadas/IAM-007/README.md): três perguntas diferentes sobre o MFA de Felipe.

| Ordem | Pergunta | Prova do assunto |
|---|---|---|
| 1 | Quando o método foi cadastrado? | [02 — auditoria do Authenticator](../evidencias/sanitizadas/IAM-007/EV-IAM-007-02-cadastro-authenticator.md), em 03/09. |
| 2 | Há uso comprovado? | [03 — somente o evento de MFA de 03/09 às 20:34:08 UTC](../evidencias/sanitizadas/IAM-007/03-uso-mfa.md): notificação móvel e MFA concluída; recorte do mesmo evento do IAM-006. |
| 3 | O método aparece na consulta posterior? | [01 — estado consultado em 08/09](../evidencias/sanitizadas/IAM-007/EV-IAM-007-01-metodo-atual.md). Cadastro disponível e uso em um evento não demonstram exigência em todos os acessos. |

## Riscos e reversão

Risco: confundir cadastro, uso e exigência de MFA.

A verificação foi somente leitura, sem alterações na conta
ou nos métodos. Não há alteração a reverter.

## Limitações e pendências

- A captura mostra o estado na consulta; a data das alterações
  de cadastro foi comprovada separadamente pela auditoria.
- A entrada comprova uso de MFA naquele evento, não exigência
  em todos os acessos.
- Os detalhes da entrada não identificam, por si só,
  o aparelho físico que aprovou a notificação.

## Fechamento

Critério atendido: estado atual verificado, alterações de
cadastro localizadas e uso de MFA comprovado.
Nenhuma alteração de configuração foi necessária.

<a id="iam-008"></a>

# IAM-008 — Avaliação de acesso direto — EMP0006

- Ambiente: laboratório fictício — AD DS
- Tipo: requisição de acesso — cenário simulado
- Identidade: EMP0006 — Felipe Gomes
- Abertura: 2026-09-17
- Status: Fechado
- Responsável pela execução: Wesley
- Fechamento: 2026-09-17

## Contexto e objetivo

Avaliar um pedido simulado de leitura diretamente para Felipe na pasta financeira. Conferir o acesso por grupo e evitar uma permissão individual redundante.

## Estado anterior

Em 14/09, o caso AGDLP comprovou Felipe no GG_FIN_READ, associado ao DL_FIN_RELATORIOS_READ, com leitura permitida e criação de arquivo negada. Em 17/09, grupos e ACL foram novamente consultados.

## Aprovação e fundamento

- Necessidade simulada: consultar relatórios financeiros.
- Modelo: Felipe → GG_FIN_READ → DL_FIN_RELATORIOS_READ → leitura na pasta.
- Aprovador previsto: Gestor Financeiro.
- Recomendação: manter o acesso por grupo, sem permissão individual adicional.
- Decisão simulada — 17/09/2026: Gestor Financeiro aprova manter a leitura pelo modelo existente e não aprova a permissão individual redundante. Registrada por solicitação de Wesley neste atendimento; horário não informado.

## Ações realizadas

- **Concluído:** registrar o pedido e a necessidade simulados.
- **Concluído:** conferir Felipe no GG_FIN_READ e o GG na DL (01 e 02).
- **Concluído:** conferir a ACL da pasta, sem entrada direta para Felipe (03).
- **Concluído:** avaliar a configuração e recomendar manutenção do acesso por grupo.
- **Concluído:** vincular as três provas atuais e o teste histórico.
- **Concluído:** registrar a decisão simulada de manter o acesso por grupo e encerrar sem alteração de permissões.

## Validação

Consultas de 17/09 confirmam Felipe no GG_FIN_READ; a DL contém GG_FIN_READ e GG_SVC_RELATORIO_FIN. Na pasta, DL_FIN_RELATORIOS_READ possui Allow, ReadAndExecute/Synchronize; SYSTEM e Administrators possuem FullControl. Não há entrada direta para Felipe na ACL mostrada.

ContainerInherit e ObjectInherit permitem propagação aos filhos. IsInherited=False identifica entradas explícitas nesta pasta; não comprova, sozinho, a ACL efetiva de cada arquivo ou subpasta.

## Teste de acesso

Histórico de 14/09: leitura permitida e criação de arquivo negada para Felipe. Não houve novo teste de leitura em 17/09. O escopo atual avalia o pedido e a configuração, sem nova concessão.

## Evidências

[Roteiro do IAM-008](../evidencias/sanitizadas/IAM-008/README.md): avaliar o pedido de acesso direto pela cadeia já existente.

| Ordem | Etapa e propósito | Prova do assunto |
|---|---|---|
| 1 | Referência anterior — 14/09 | [Leitura permitida e criação negada de Felipe](../evidencias/sanitizadas/agdlp-financeiro/05-felipe-leitura-permitida-escrita-negada.png). Contexto do mesmo recurso; não é reteste de 17/09. |
| 2 | Conferir a associação de Felipe | [01 — usuário no GG_FIN_READ](../evidencias/sanitizadas/IAM-008/01-felipe-no-gg-fin-read.png). |
| 3 | Conferir o encadeamento | [02 — GG na DL](../evidencias/sanitizadas/IAM-008/02-membros-dl-fin-relatorios-read.png): outros membros visíveis são contexto da lista do grupo. |
| 4 | Conferir a autorização do recurso | [03 — ACL financeira](../evidencias/sanitizadas/IAM-008/03-acl-pasta-financeira.png): fundamenta manter a concessão por grupo, sem adicionar entrada individual. |



**Decisão e fechamento em 17/09:** manter o modelo por grupo; nenhuma permissão individual adicional foi concedida. As três consultas atuais sustentam a decisão.

## Riscos e reversão

Risco: permissão individual redundante dificultar revisão e revogação. Nenhuma alteração de grupo ou ACL foi realizada neste atendimento; não há mudança a reverter.

## Limitações e pendências

- Solicitação e decisão do gestor são simuladas, sem aprovação corporativa real.
- Consultas atuais comprovam configuração, sem novo teste funcional ou auditoria de todos os arquivos.
- Sem cálculo de SLA.

## Fechamento

Encerrado em 17/09/2026: pedido avaliado, decisão simulada registrada e provas vinculadas. Mantido o acesso por grupo, sem acrescentar permissão individual. Nenhuma alteração no AD ou na ACL foi necessária.

<a id="iam-009"></a>

# IAM-009 — Acesso após remoção de grupo — EMP0006

- Ambiente: laboratório fictício — AD DS, DC01 e cliente SMB
- Tipo: incidente simulado — reprodução controlada
- Identidade: EMP0006 — Felipe Gomes
- Abertura: 2026-09-17
- Status: Fechado
- Responsável pela execução: Wesley
- Fechamento: 2026-09-17

## Contexto e objetivo

Comparar a leitura do relatório antes/depois da remoção temporária de Felipe do GG_FIN_READ, na conexão existente e após reconexão. Restaurar o acesso original ao terminar.

## Estado anterior

O IAM-008 conferiu o acesso por grupo, sem permissão individual. Nesta rodada, Felipe aparece no GG_FIN_READ às 11:51:53 e lê o arquivo às 11:55:20, após conexão SMB com sua credencial (01 e 02).

## Aprovação e fundamento

- Exercício solicitado por Wesley em 17/09, restrito ao laboratório.
- Aprovação simulada — 17/09/2026, 11:50 UTC−03:00 (horário fictício do cenário): responsável autoriza remover temporariamente Felipe do GG_FIN_READ, testar as conexões e restaurar a associação ao final.
- Escopo: Felipe e sua associação ao GG_FIN_READ; preservar ACLs e demais membros. Sem mudança no RH ou no Entra.

## Ações realizadas

- **Concluído:** conferir grupo/compartilhamento e leitura inicial como Felipe (01 e 02).
- **Concluído:** remover a associação conforme relato e comprovar FelipePresente=False (03).
- **Concluído:** testar a conexão mantida; leitura ainda permitida (04).
- **Concluído:** conferir lista vazia de conexões, reconectar como Felipe e observar leitura negada (05).
- **Concluído:** restaurar Felipe ao grupo, desconectar/reconectar e confirmar leitura (06).
- **Concluído:** ordenar as provas pelos horários exibidos, registrar a conclusão e a aprovação simulada.

## Validação

Em 17/09, UTC−03:00: às 12:06:10 o grupo tem zero membros; às 12:07:07 a leitura continua permitida. Às 12:10:22, após nova conexão, Get-Content retorna Access is denied/PermissionDenied. Felipe reaparece no grupo às 12:12:19 e a leitura funciona após reconexão às 12:16:59.

A sequência é compatível com manutenção do contexto de autorização da conexão anterior. As capturas demonstram o comportamento; não identificam o token, os tickets nem o protocolo de autenticação que o sustentaram.

**Medidas do caso.** [Quatro verificações de leitura](../evidencias/sanitizadas/IAM-009/README.md) para a mesma identidade e arquivo. A observação da ausência no grupo e a negativa após reconexão ficaram **4 min 12 s** apartadas.

## Teste de acesso

- **Positivo inicial:** leitura permitida com associação ao grupo.
- **Após remoção, conexão existente:** leitura ainda permitida.
- **Negativo após reconexão:** conexão aceita, leitura negada.
- **Positivo final:** associação restaurada, reconexão e leitura permitidas.

## Evidências

[Roteiro do IAM-009](../evidencias/sanitizadas/IAM-009/README.md). Todas as capturas tratam Felipe e o mesmo recurso financeiro.

| Ordem | Etapa | Abrir somente as provas correspondentes |
|---|---|---|
| 1 | Estado e leitura antes da retirada | [01–02 — grupo, compartilhamento, conexão e leitura](../evidencias/sanitizadas/IAM-009/README.md#antes). |
| 2 | Grupo removido e leitura persistente | [03–04 — ausência do grupo e leitura na conexão mantida](../evidencias/sanitizadas/IAM-009/README.md#retirada). |
| 3 | Nova conexão e negação | [05 — reconexão e leitura negada](../evidencias/sanitizadas/IAM-009/README.md#reconexao). |
| 4 | Restauração e reteste | [06 — grupo restaurado e leitura permitida](../evidencias/sanitizadas/IAM-009/README.md#restauracao). |

A captura nominal de 12:25 contém o teste das 12:10 e precede a de restauração na ordem dos eventos. O horário do comando orienta a leitura; o nome original do arquivo não redefine quando o teste ocorreu.

## Riscos e reversão

Risco: remover a associação sem verificar acesso pela conexão existente. Reversão executada: Felipe readicionado ao GG_FIN_READ, conexão renovada e leitura comprovada. Nenhuma alteração de ACL foi relatada.

## Limitações e pendências

- Horários vêm de Get-Date próximo aos comandos, não de eventos de auditoria das operações.
- Na prova 05, /delete retorna 2250 (conexão não encontrada); net use mostra lista vazia antes da reconexão. A desconexão anterior bem-sucedida não foi capturada.
- Sem exportação de sessões/tokens, identificação Kerberos/NTLM ou auditoria da remoção. Aprovação e horário simulados. Sem cálculo de SLA.

## Fechamento

Reprodução concluída: acesso persistiu na conexão mantida após remoção, foi negado após reconexão e voltou após restauração do grupo e nova conexão. Estado final de Felipe restaurado e comprovado.

<a id="iam-010"></a>

# IAM-010 — Recertificação de acessos e segregação de funções

- Ambiente: laboratório fictício; AD e Entra independentes; SoD em dados locais.
- Tipo: revisão de acessos e avaliação de SoD.
- Preparação: 26/09/2026; coletas e execução: 28–29/09/2026.
- Status: **Fechado em 29/09/2026, no escopo documentado**.
- Execução técnica: Wesley; responsáveis de negócio simulados por acesso.

## Contexto e estado anterior

Verificar se as concessões continuam necessárias, registrar manter/remover/investigar e tratar os achados. O inventário inicial reuniu nove pessoas do RH, nove contas AD e doze contas Entra, coletadas em horários distintos.

Foram encontrados Bruno sem grupo de Suporte, Gabriela em OU Suporte após o Mover e três vínculos da rotina de serviço já encerrada. A comparação inicial cobria Financeiro, Suporte e RH. Na revisão de cobertura de 29/09, [o RH já continha Isabela e Diego em TI, mas a matriz inicial não definia recursos para essa área](../evidencias/sanitizadas/IAM-010/00-fontes-rh-e-lacuna-ti.md). A regra de acesso de TI foi então acrescentada; não foi criado um novo departamento no RH.

## Aprovação e fundamento

- **Fontes de RH:** [28/09 — inventário inicial](../evidencias/sanitizadas/fontes-rh/rh-2026-09-28-mover.csv) e [29/09 — fechamento](../evidencias/sanitizadas/fontes-rh/rh-2026-09-29.csv), com nove pessoas fictícias em cada versão. A antecipação do prazo de Diego tem fonte própria no IAM-004; não substitui o arquivo da coleta inicial.
- **28/09:** [regra por sistema e encaminhamentos](REV-2026-09-28-escopo-reconciliacao.md), definidos por Wesley às 16:14 UTC−03:00. A nova regra não transforma a ausência anterior de Bruno em descumprimento de uma aprovação antiga.
- **Recertificação inicial:** [quinze decisões por associação](../evidencias/sanitizadas/IAM-010/08-recertificacao-simulada.md#decisoes-2809), com responsáveis e justificativas: doze manter, três investigar os vínculos do serviço.
- **29/09, serviço — decisão sobre os acessos da rotina encerrada:** retirar os três vínculos residuais, mantendo conta e tarefa desabilitadas e os grupos preservados, pois não havia necessidade futura de reativação documentada. Carlos Lima representa o responsável financeiro no cenário; Wesley registra a decisão simulada e executa o tratamento. O registro das **12:23:24** foi escrito depois da retirada, comprovada até **12:14:13**; esse horário documenta a decisão, mas não comprova autorização anterior à execução. Refere-se somente ao tratamento da conta de serviço, não à aprovação de todo o IAM-010. [Decisão, sequência e provas](../evidencias/sanitizadas/IAM-010/10-servico-remocao-concessoes.md#decisao-servico).
- **29/09, TI:** após a lacuna de cobertura, [matriz ampliada](MAT-2026-09-29-acessos-por-sistema.md#catalogo-acessos), por solicitação de Wesley; Fernanda Souza como responsável fictícia. Isabela ativa recebe perfil de leitura de procedimentos no AD; [decisão e justificativas das duas associações](../evidencias/sanitizadas/IAM-010/08-recertificacao-simulada.md#cobertura-ti-2909). Entra planejado para outra etapa; Diego permanece encerrado pelo prazo.

**SoD-001:** no processo fictício Compras-LAB, a mesma pessoa acumular `FORNECEDOR_MANTER` e `ORCAMENTO_APROVAR` no mesmo escopo é conflito. Tratamento no modelo: manter aprovação de orçamento e retirar manutenção de fornecedor. [Regra, motivo e provas explicadas de antes/depois](../evidencias/sanitizadas/IAM-010/14-sod-resultado.md#regra). Leitura via GG_FIN_READ não confere esses direitos.

## Evidências por etapa e tratamento

As ações e suas provas seguem a mesma ordem do [índice do IAM-010](../evidencias/sanitizadas/IAM-010/README.md). Cada tratamento abre somente seu assunto; comparações coletivas têm relatório próprio.

| Ordem / quando | Ação e propósito | Evidência e resultado |
|---|---|---|
| 1 — 28/09 | Inventariar e definir o esperado | [01 — fontes e regra](../evidencias/sanitizadas/IAM-010/README.md#inventario-e-regra). Delimita população e sistemas. |
| 2 — 28/09, 16:20–16:59 | Alinhar OU de Gabriela; conceder Suporte a Bruno e testar | [Tratamentos individuais e comparação coletiva](../evidencias/sanitizadas/IAM-010/README.md#tratamentos-2809). Bruno: grupo incluído, leitura permitida/criação negada; nova coleta confirma sua associação e a OU de Gabriela. |
| 3 — 28/09, após os tratamentos | Comparar grupos e recertificar | [07 e decisões 08](../evidencias/sanitizadas/IAM-010/README.md#comparacao-e-decisoes-2809). Nove associações departamentais conformes; quinze decisões iniciais. |
| 4 — 29/09, 11:08–12:23 | Validar o encerramento de Diego e retirar os vínculos residuais da conta de serviço | [Encerramentos](../evidencias/sanitizadas/IAM-010/README.md#encerramentos-2909). Diego encerrou pelo prazo. A conta de serviço continuou desabilitada após a retirada dos três vínculos. A decisão simulada foi documentada depois da retirada. |
| 5 — 29/09, tarde | Implantar o perfil de TI para Isabela no AD | [Cadastro, GG/DL, ACL/SMB e testes](../evidencias/sanitizadas/IAM-010/README.md#cobertura-ti). Leitura permitida e criação negada; Entra continua planejado. |
| 6 — cenário SoD de 29/09 | Detectar e tratar o conflito SoD local | [Regra e duas provas de antes/depois](../evidencias/sanitizadas/IAM-010/README.md#sod). Demonstração refeita de Gabriela: um conflito antes e zero depois, preservando a aprovação; sem alterar direitos reais. |
| 7 — 29/09, 17:24 em diante | Coletar novamente, comparar e encerrar | [18 — coleta → 17 — comparação](../evidencias/sanitizadas/IAM-010/README.md#fechamento). Oito associações AD conformes, zero ausentes/excedentes. |

## Validação e limites

A conferência final AD sustenta TI presente, vínculos do serviço retirados e oito associações conformes. A captura 18 comprova coleta às 17:24:44–17:24:48; a conformidade vem da comparação posterior dos arquivos. Não houve nova coleta Entra no fechamento.

A parte de grupos pode ser conferida com [entradas sanitizadas, regra e comando públicos](../evidencias/sanitizadas/IAM-010/conferencia-final-ad/README.md). Esse recorte foi preparado em 11/11 a partir dos arquivos originais; não altera a coleta nem o fechamento de 29/09.

O escopo cobre os campos e associações exportados, sem auditoria integral de ACLs, sessões, privilégios ou dependências externas. As contagens das comparações inicial e final não são somadas: representam datas e regras diferentes. SoD foi validado apenas no modelo local; as decisões de negócio são simuladas.

Reversão prevista: se uma retirada precisar ser desfeita por necessidade confirmada, restaurar somente os vínculos justificados e retestar. Não houve reversão executada nesta revisão.

## Fechamento

**Fechado em 29/09/2026:** decisões e tratamentos registrados, TI validada no AD, SoD concluído e comparação final conforme no recorte documentado. Resultado incorporado à [v0.5](../CHANGELOG.md#v05--2026-09-29).

<a id="iam-011"></a>

# IAM-011 — Pré-admissão e ativação — EMP0001

- Ambiente: laboratório fictício — Microsoft Entra ID, cloud-only
- Tipo: requisição de provisionamento
- Identidade: EMP0001 — Ana Ribeiro
- Abertura: 2026-09-14
- Status: Fechado
- Responsável pela execução: Wesley
- Admissão: 2026-09-15
- Fechamento: 2026-09-15

## Contexto e objetivo

Preparar Ana antes da admissão, com entrada bloqueada. Após confirmação simulada do RH e aprovação, ativar a conta, conceder o grupo previsto e validar a entrada.

## Estado anterior

A fonte de RH de 29/08 registra Ana como PRE_ADMISSAO. A ausência inicial da conta foi conferida conforme relato do operador. Em 14/09, a conta foi criada bloqueada e sem associação direta ao grupo financeiro.

## Aprovação e fundamento

- [RH original — EMP0001](../evidencias/sanitizadas/fontes-rh/rh-2026-08-29.csv): Ana, Analista Financeiro, Financeiro, gestor Carlos Lima. [Regra do cargo](../evidencias/sanitizadas/IAM-001/EV-IAM-001-02-regra-matriz.csv): Analista Financeiro → GG_FIN_READ.
- Preparação bloqueada: aprovação simulada informada pelo operador em 14/09.
- 15/09/2026, 11:24 UTC−03:00: confirmação simulada da admissão pelo RH e aprovação de Carlos Lima, Gestor Financeiro, registradas por Wesley na fila antes da execução.

## Ações realizadas

- **Concluído — 14/09:** conferir a identidade, criar a conta bloqueada e validar atributos/troca obrigatória (01 e 02).
- **Concluído — 14/09:** conferir ausência direta no GG_FIN_READ e testar entrada bloqueada (03 e 04).
- **Concluído — 15/09:** registrar confirmação e aprovação simuladas; habilitar a conta e adicionar ao GG_FIN_READ (05).
- **Concluído — 15/09:** trocar a senha no fluxo do usuário e cadastrar as informações de autenticação exigidas (05).
- **Concluído — 15/09:** conferir entrada positiva com MFA, preservar os dois JSONs e anexar extratos sanitizados (06).

## Validação

Horários de Brasília (UTC−03:00). Auditoria: AccountEnabled false → true às 11:30:41; inclusão no GG_FIN_READ às 11:33:44; troca de senha e ForceChangePassword True → False às 11:38:51. Cadastro do Authenticator às 11:39:49 e conclusão das informações exigidas às 11:40:18, com sucesso.

## Teste de acesso

- **Negativo:** 14/09 às 16:18:05, My Profile, 50057 — conta desabilitada.
- **Intermediário:** 15/09 às 11:37:59, Azure Portal, 50055 — troca de senha necessária; senha correta não concluiu o login.
- **Positivo:** 15/09 às 11:40:18, Azure Portal, errorCode=0 e MFA completed in Azure AD.

**Medidas do caso.** Três entradas documentadas em dois aplicativos. O [bloqueio antes da admissão](../evidencias/sanitizadas/IAM-011/EV-IAM-011-04-entrada-bloqueada.md) e as [entradas depois da ativação](../evidencias/sanitizadas/IAM-011/EV-IAM-011-06-entrada-positiva.md) verificam etapas diferentes do Joiner.

## Evidências

[Roteiro do IAM-011](../evidencias/sanitizadas/IAM-011/README.md): Ana/EMP0001, da pré-admissão à ativação e validação.

| Ordem | Etapa e propósito | Provas do assunto |
|---|---|---|
| 1 | Preparar a identidade sem habilitar entrada | [02 — criação](../evidencias/sanitizadas/IAM-011/EV-IAM-011-02-auditoria-criacao.md), [01 — estado da pré-admissão](../evidencias/sanitizadas/IAM-011/EV-IAM-011-01-estado-pre-admissao.md) e [03 — grupo sem Ana](../evidencias/sanitizadas/IAM-011/EV-IAM-011-03-grupo-sem-ana.md). |
| 2 | Validar o bloqueio anterior | [04 — tentativa negada](../evidencias/sanitizadas/IAM-011/EV-IAM-011-04-entrada-bloqueada.md). |
| 3 | Ativar e validar — 15/09 | [Ações e testes intercalados por horário](../evidencias/sanitizadas/IAM-011/README.md#ativacao-e-testes): habilitar → grupo → tentativa interrompida → troca/cadastro → entrada positiva. |

## Riscos e reversão

Risco: acesso antecipado ou excessivo. Conta mantida bloqueada até a admissão/aprovação. Reversão: bloquear a conta, remover concessões indevidas e avaliar/revogar sessões.

## Limitações e pendências

- Aprovações são simuladas. A conferência anterior à criação foi informada pelo operador.
- Estado após ativação comprovado por alterações auditadas e entrada, sem nova exportação cadastral anexada.
- Cadastro do Authenticator e MFA concluído estão comprovados; o evento de entrada não detalha o método específico (null).
- Grupo no Entra e entrada no Azure Portal não comprovam acesso ao relatório do AD ou privilégios administrativos Azure. Não há cálculo de SLA.

## Fechamento

Encerrado em 15/09: pré-admissão bloqueada, ativação e grupo aprovados, troca de senha e entrada com MFA comprovadas no Entra.

**Complemento de 18/09.** A [comparação do RH](../evidencias/sanitizadas/IAM-011/EV-IAM-011-09-atualizacao-rh.md) registra a atualização documental simulada de Ana para ATIVO e preserva as duas versões do CSV.

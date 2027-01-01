# Matriz geral fictícia — cargos, recursos e acesso por sistema

**Regra vigente no recorte: 29/09/2026.** Define o acesso esperado das nove pessoas do laboratório. Decisão de desenho simulada no [IAM-010](fila-de-tickets.md#iam-010); não comprova execução. Texto reorganizado em 07/10, sem alterar concessões.

RH informa pessoa, área, cargo e situação: [arquivo completo vigente de 29/09](../evidencias/sanitizadas/fontes-rh/rh-2026-09-29.csv). Esta matriz define perfil e sistemas previstos. A decisão do ticket autoriza a execução; suas evidências mostram o resultado.

<a id="catalogo-acessos"></a>

## 1. Perfis e recursos

Aplicar à pessoa ativa, com necessidade e decisão registradas. Área, cargo ou OU não concedem acesso automaticamente.

- **Área / cargo / responsável simulado:** **Financeiro** / Analista Financeiro / Carlos Lima<br>**Recurso e necessidade:** `RelatoriosFin`: consultar relatórios<br>**AD: grupo e permissão:** `GG_FIN_READ → DL_FIN_RELATORIOS_READ`; NTFS ReadAndExecute e SMB Read; sem gravação<br>**Entra: associação prevista:** `GG_FIN_READ`; sem aplicação financeira integrada
- **Área / cargo / responsável simulado:** **Suporte** / Analista de Suporte / Daniela Alves<br>**Recurso e necessidade:** `SuporteLab`: consultar chamados fictícios<br>**AD: grupo e permissão:** `GG_SUP_TICKET → DL_SUP_TICKET_READ`; NTFS ReadAndExecute e SMB Read; sem gravação<br>**Entra: associação prevista:** `GG_SUP_TICKET`; sem sistema de chamados integrado
- **Área / cargo / responsável simulado:** **RH** / Analista de RH / Gabriel Nunes<br>**Recurso e necessidade:** Representar o perfil de RH; recurso de negócio ainda não modelado<br>**AD: grupo e permissão:** Sem conta ou recurso AD previsto nesta fase<br>**Entra: associação prevista:** `GG_RH_READ`; sem documento/aplicação integrado
- **Área / cargo / responsável simulado:** **TI** / Analista de Sistemas / Fernanda Souza<br>**Recurso e necessidade:** `ProcedimentosTI`: consultar procedimentos<br>**AD: grupo e permissão:** `GG_TI_READ → DL_TI_PROCEDIMENTOS_READ`; NTFS ReadAndExecute e SMB Read; sem gravação<br>**Entra: associação prevista:** Planejado para o híbrido; sem concessão cloud vigente para Isabela nesta entrega

AD e Entra são independentes neste recorte. Associação no Entra não comprova acesso ao arquivo SMB. TI não recebe administração, reset de senhas ou acesso a outras áreas pelo cargo.

**Origem da ampliação de TI:** Isabela e Diego já constavam nessa área no RH; faltava o perfil de recursos na matriz inicial. A revisão do IAM-010 definiu a cobertura e implementou Isabela no AD. [Fontes, lacuna e decisão de 29/09](../evidencias/sanitizadas/IAM-010/00-fontes-rh-e-lacuna-ti.md).

<a id="populacao"></a>

## 2. Pessoas e sistemas previstos — 29/09

Usar junto com o catálogo. As ausências abaixo são intencionais; conta encontrada fora desse escopo exige investigação.

| Pessoa | Perfil / situação |
|---|---|
| Ana — EMP0001 | Analista Financeiro / ativa<br>**AD esperado:** Não provisionar nesta fase<br>**Entra esperado:** Habilitada; `GG_FIN_READ` |
| Bruno — EMP0002 | Analista de Suporte / ativo<br>**AD esperado:** Habilitada; `GG_SUP_TICKET`<br>**Entra esperado:** Habilitada; `GG_SUP_TICKET` |
| Carla — EMP0003 | Assistente Financeiro / desligada<br>**AD esperado:** Não provisionar<br>**Entra esperado:** Bloqueada; sem concessões departamentais |
| Diego — EMP0004 | Terceiro de Sistemas, TI / encerrado<br>**AD esperado:** Expirada desde 29/09 às 08:00 UTC−03:00; Enabled=True compatível com esse controle; sem concessões departamentais<br>**Entra esperado:** Bloqueada; revogação de sessões requerida; sem concessões departamentais |
| Elisa — EMP0005 | Analista de RH / ativa<br>**AD esperado:** Não provisionar nesta fase<br>**Entra esperado:** Habilitada; `GG_RH_READ` |
| Felipe — EMP0006 | Analista Financeiro / ativo<br>**AD esperado:** Habilitada; `GG_FIN_READ`<br>**Entra esperado:** Habilitada; `GG_FIN_READ` |
| Gabriela — EMP0007 | Analista Financeiro / ativa<br>**AD esperado:** Habilitada; OU Financeiro; `GG_FIN_READ`; sem `GG_SUP_TICKET`<br>**Entra esperado:** Habilitada; `GG_FIN_READ`; sem `GG_SUP_TICKET` |
| Henrique — EMP0008 | Analista de RH / ativo<br>**AD esperado:** Não provisionar nesta fase<br>**Entra esperado:** Habilitada; `GG_RH_READ` |
| Isabela — EMP0009 | Analista de Sistemas / ativa<br>**AD esperado:** Habilitada; OU TI; `GG_TI_READ`<br>**Entra esperado:** Planejado para o híbrido; não criar conta cloud separada nesta fase |

Desligamento ou prazo vencido prevalece sobre o perfil departamental. Carla e Diego não recebem novas concessões. Cargo/recurso ainda sem regra exige **PENDÊNCIA_DE_REGRA** e decisão antes de conceder.

<a id="controles-transversais"></a>

## 3. Contas especiais e restrições

Categoria e regra de acesso:

- **Terceiros:** Responsável, finalidade, início e término; revisar concessões e sessões no encerramento. Expiração AD não agenda bloqueio Entra neste ambiente.
- **Administração:** Conta técnica separada; `adm.wesley → GG_AD_SUP_RESET` é delegação específica, fora do perfil comum de TI.
- **Serviço:** `svc_relatorio_fin` e tarefa desabilitadas; sem vínculo ao `GG_SVC_RELATORIO_FIN`; esse GG sem vínculo às DL de leitura/escrita. Nova finalidade exige nova decisão.
- **Emergência:** Duas contas cloud-only separadas dos grupos departamentais e do piloto híbrido; atribuições conforme [procedimento próprio](PROC-BG-001-acesso-emergencia.md).
- **Convidado:** Sponsor, finalidade e prazo; manter encerramento definido na [requisição Guest](REQ-GUEST-001.md); fora da sincronização AD.
- **Internas AD:** Administrator, Guest e krbtgt fora da população RH; ausência de matrícula não caracteriza conta órfã.
- **SoD:** No exercício fictício, manutenção de fornecedor + aprovação de orçamento pela mesma pessoa no mesmo escopo é conflito. `GG_FIN_READ` não concede esses direitos. [Regra do microcaso](../evidencias/sanitizadas/IAM-010/14-sod-resultado.md).

<a id="uso-nos-tickets"></a>

<details>
<summary>Versões e referência nos tickets</summary>

- **IAM-001:** [regra original do cargo](../evidencias/sanitizadas/IAM-001/EV-IAM-001-02-regra-matriz.csv). **IAM-002:** [RH e decisão de 28/09](fila-de-tickets.md#iam-002-regra-acesso). **IAM-011:** [admissão e decisão de 15/09](fila-de-tickets.md#iam-011).
- **IAM-003/004:** desligamento/prazo individual prevalece sobre o cargo. **IAM-005:** perfil próprio da rotina, com retirada posterior no IAM-010. **IAM-008/009:** regra financeira e configuração consultada em 17/09.
- **IAM-010:** [regra de 28/09](REV-2026-09-28-escopo-reconciliacao.md) na primeira comparação; matriz de 29/09, com TI, no [fechamento AD](../evidencias/sanitizadas/IAM-010/17-conferencia-final-ad.md). O comparador histórico de três grupos não aplica automaticamente esta versão.
- **IAM-006/007:** autenticação comprovada por logs e verificações de senha/MFA; sem mudança da regra de recursos.

Esta consolidação não é aprovação retroativa. Datas, ações, testes e limites permanecem nos [tickets e suas evidências](fila-de-tickets.md).

</details>

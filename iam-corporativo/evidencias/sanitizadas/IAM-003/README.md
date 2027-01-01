# O desligamento de Carla impede uma nova entrada?

**Sim. Depois do tratamento, a nova tentativa foi negada com o código `50057`, conta desabilitada.** Carla estava desligada no RH desde 28/08, mas a conta seguia habilitada no Entra. A comparação entre as duas fontes encontrou a diferença em 23/09/2026.

<a id="execucao"></a>
<a id="validacao"></a>

| O que conferi | Antes e depois, com a prova |
|---|---|
| **RH × Entra** | Antes: desligada no RH, com a conta habilitada, uma [exceção](../reconciliacao-2026-09-23/excecoes-entra.csv)<br>Depois: conforme, na [comparação final](08-validacao-final.md) |
| **Conta** | Antes: [habilitada](../inventario-entra-2026-09-23/05-carla-conta-habilitada.png)<br>Depois: desabilitada às 17:10:26, na [auditoria](05-auditoria-leaver.md) e no [perfil](02-carla-conta-desabilitada.png) |
| **Sessões** | Antes: não avaliadas<br>Depois: revogação registrada às 17:15:36. Veja o [significado do evento](05-auditoria-leaver.md#revogacao) |
| **Grupo `GG_FIN_READ`** | Antes: [membro](../inventario-entra-2026-09-23/01-carla-grupos.png)<br>Depois: retirada às 17:17:18, na [auditoria](05-auditoria-leaver.md), e [sem grupos](03-carla-sem-grupos.png) |
| **Nova entrada** | Antes: não testada<br>Depois: **negada às 17:29:19**, no [log e na captura](06-sign-in-bloqueado.md) |

**Por que testar a entrada.** A auditoria mostra que a conta foi desabilitada. Só a tentativa mostra o efeito para quem tenta entrar.

**O que a prova não cobre.** Sessões que já estavam abertas. A revogação impede renovar o acesso, mas não comprova que toda aplicação encerrou a sessão na hora. No [caso de Felipe](../IAM-009/README.md), uma conexão aberta continuou lendo depois da retirada do grupo.

<a id="estado-anterior"></a>
<a id="decisao"></a>
<a id="comparacao-final"></a>
<a id="limites-e-origem"></a>

<details>
<summary>Origem da divergência, decisão e limites</summary>

- **Fonte.** A [linha de Carla no RH de 23/09](00-fonte-rh-carla.md) mostra DESLIGADO desde 28/08. A conta foi criada em 21/09 para reproduzir a divergência, então não demonstra acesso contínuo desde agosto.
- **Outros acessos no início.** Nenhum [papel de diretório](../inventario-entra-2026-09-23/02-carla-papeis-diretorio.png) e nenhuma [aplicação atribuída](../inventario-entra-2026-09-23/03-carla-aplicacoes.png).
- **Decisão simulada.** Wesley solicitou e executou o tratamento. O registro é das 17:10 e o bloqueio das 17:10:26, o que não comprova aprovação anterior à ação. O [dono do grupo](01-owner-grupo-financeiro.png) aparece como apoio, sem provar aprovação de negócio.
- **Auditoria.** Cinco eventos representam três ações, em UTC−03:00: `AccountEnabled` de true para false, `Update StsRefreshTokenValidFrom Timestamp` e remoção do grupo.
- **Alcance.** O código `50057` comprova a entrada negada por conta desabilitada e não valida a senha. A comparação cadastral não verifica grupos. Não houve teste em aplicação financeira, no Azure RBAC ou no AD, que era independente.
- **Capturas.** Uma tarja cinza cobre o domínio da conta. Fora isso, sem edição. As telas de grupos, papéis e aplicações não mostram o fuso. A captura que acompanha o log da entrada negada é apoio visual, sem horário. Os extratos omitem IPs e identificadores de sessão.

</details>

**Continue:** [ticket IAM-003](../../../operacao-itsm/fila-de-tickets.md#iam-003) · [a entrada de Ana](../IAM-011/README.md) · [voltar ao portfólio](../../../../README.md#iam-corporativo)

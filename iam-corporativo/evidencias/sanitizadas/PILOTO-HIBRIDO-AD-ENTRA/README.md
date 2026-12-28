# A mudança de cargo chegou ao Entra?

**Sim, na ida e na volta.** Mudei o cargo de uma usuária piloto no Active Directory, e o novo valor apareceu no Microsoft Entra ID. Restaurei o cargo original, e ele também voltou. Uma conta fora do grupo do piloto não foi sincronizada. Teste de 04/12/2026, com Entra Cloud Sync.

```mermaid
flowchart LR
    AD["Active Directory<br/>fonte do cargo"] --> AG["Agente do Cloud Sync<br/>servidor Windows"]
    AG --> EN["Microsoft Entra ID<br/>conta e grupo"]
    EN --> APP["My Apps<br/>entrada conferida"]
```

<a id="escopo-e-validação"></a>

## O que foi testado

| Teste | Resultado observado |
|---|---|
| **Escopo** | O piloto usou um grupo com uma única integrante. Antes de começar, a conta existia no AD e não existia no Entra. [Grupo e filtro](registros.md#escopo) |
| **Criação** | Conta e grupo criados no Entra pelo ciclo regular. Os identificadores de origem e destino bateram. [Eventos de criação](registros.md#provisionamento) |
| **Entrada** | A conta abriu o My Apps, com MFA satisfeito por uma declaração no token. O método usado não aparece no evento. [Registro de entrada](registros.md#entrada) |
| **Mudança de cargo** | O valor temporário e o original foram conferidos no AD, no evento `Update` e no perfil do Entra. [Alteração e reversão](registros.md#mudança-de-cargo) |
| **Conta de controle** | Fora do grupo, continuou com `On-premises sync enabled = No`. [Conta de controle](registros.md#controle) |

A proteção contra exclusões acidentais ficou ligada, com limite **1**, e a sincronização de senha usou **Password Hash Sync**.

<a id="incidente-e-reteste"></a>

## Quando a sincronização parou

O cargo mudou no AD às 17:26, e às 18:29 o portal mostrava o agente `Inactive`. Segui o caminho da nuvem até o notebook.

| Onde procurei | O que encontrei |
|---|---|
| Teste sob demanda no Entra | Falhou na importação (`ResourceNotFound`). |
| Consulta direta ao AD | O objeto existia. O problema não era o cadastro. |
| Serviços do agente no servidor | Todos em `Running`, embora o portal mostrasse `Inactive`. |
| Rede da máquina virtual | Não resolvia o endereço de login da Microsoft. |
| Notebook | O serviço de NAT do VMware estava parado. |

Iniciei o NAT, e a conexão HTTPS voltou. O agente ainda aparecia inativo, então reiniciei o serviço dele. Às 18:50, o portal mostrou `Active` e o cargo chegou ao Entra. [Registros da falha e da recuperação](registros.md#incidente).

**O que levo desse caso.** Serviço em `Running` não significa que a mudança chegou. Só considerei resolvido quando o cargo novo apareceu no destino. A causa da parada do NAT ficou indeterminada.

**Tecnologias:** Active Directory Domain Services, Microsoft Entra ID, Entra Cloud Sync, PowerShell, VMware Workstation e Microsoft Authenticator.

**Referências:** [configurar o Cloud Sync](https://learn.microsoft.com/en-us/entra/identity/hybrid/cloud-sync/how-to-configure) · [diagnosticar o Cloud Sync](https://learn.microsoft.com/en-us/entra/identity/hybrid/cloud-sync/how-to-troubleshoot) · [interpretar os eventos de MFA](https://learn.microsoft.com/en-us/entra/identity/authentication/howto-mfa-reporting#note-about-interpreting-mfa)

**Continue:** [a revisão de acessos no AD](../IAM-010/README.md) · [voltar ao portfólio](../../../../README.md#iam-corporativo)

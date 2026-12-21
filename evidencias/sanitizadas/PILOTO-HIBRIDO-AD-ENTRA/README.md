# Piloto híbrido de identidade — Active Directory → Microsoft Entra ID

Se o cargo mudar no AD, como saber se a informação chegou ao Entra? Acompanhe uma usuária do piloto, uma conta de controle e uma alteração reversível. Depois compare a saúde do agente com o valor efetivamente recebido no destino.

Sincronizei uma usuária fictícia e o grupo do piloto de um Active Directory local para o Microsoft Entra ID com Cloud Sync. Validei o provisionamento, o acesso ao My Apps, a propagação e a reversão do cargo e o comportamento de uma conta fora do escopo.

```mermaid
flowchart TD
    AD["AD DS local · Grupo com uma usuária piloto"] --> AG["Agente do Cloud Sync · Servidor Windows em VMware NAT"]
    AG --> EN["Microsoft Entra ID · Usuária e grupo sincronizados"]
    EN --> APP["My Apps · Entrada conferida separadamente"]
```

## Escopo e validação

O piloto usou um grupo de segurança com uma única integrante direta, um sufixo de login do tenant e **Password Hash Sync** habilitado. O AD foi a fonte do cargo. A proteção contra exclusões acidentais ficou habilitada com limite **1**. O controle de escopo foi conferido após o ciclo regular, que aplica o filtro do grupo.

| Teste | Resultado esperado | Resultado observado |
| --- | --- | --- |
| Estado inicial e escopo | Restringir a execução ao grupo selecionado | A usuária piloto existia no AD. A busca pelo UPN planejado no Entra não retornou conta. Validei o grupo, sua integrante direta e a configuração antes de habilitar. [Grupo e filtro](registros.md#escopo) |
| Provisionamento | Criar a usuária e o grupo no Entra pelo ciclo regular | Dois eventos `Create / Success`. Cruzei os IDs de origem e destino e conferi o vínculo da usuária com o grupo no Entra. [Eventos de criação](registros.md#provisionamento) |
| Entrada | Abrir o My Apps com a conta sincronizada | Sessão aberta e evento `Success`. O evento registrou MFA satisfeito por uma declaração no token e ficou sem detalhe do método primário. [Registro de entrada](registros.md#entrada) |
| Mudança e reversão | Propagar o cargo de teste e, em seguida, o valor original | Confirmei os dois valores no AD, em eventos `Update` e no perfil do Entra. [Alteração e reversão](registros.md#mudança-de-cargo) |
| Controle fora do escopo | Preservar o estado da conta já existente no Entra | A conta de controle existia no AD e estava fora do grupo. No Entra, ela ficou com `On-premises sync enabled = No`, enquanto a piloto mostrou `Yes`. [Conta de controle](registros.md#controle) |
| Recuperação | Voltar a sincronizar uma alteração depois da falha de conectividade | A conexão HTTPS voltou, o agente retornou a `Active` e um `Update` levou o cargo de teste ao Entra. [Falha e recuperação](registros.md#incidente) |

## Incidente e reteste

Durante a alteração controlada, o teste sob demanda falhou na importação (`ResourceNotFound`). A consulta direta ao AD encontrou o objeto. Os serviços locais estavam `Running`, enquanto o agente aparecia `Inactive` no Entra. Na VM, a resolução do endereço de login da Microsoft falhou. No notebook, encontrei o serviço de NAT do VMware parado.

Após iniciar o NAT, retestei a conexão HTTPS com sucesso. O agente ainda aparecia inativo, então reiniciei o serviço de provisionamento na VM. Em seguida, conferi o retorno a `Active`, o evento `Update` e o novo cargo no perfil do Entra. Restaurei o cargo original no AD e confirmei a volta no destino. A causa da parada do NAT ficou indeterminada, e a recuperação foi validada pelo ciclo regular.

[Registros de conectividade e do agente](registros.md#incidente) · [Cargo antes e depois no destino](registros.md#mudança-de-cargo)

## Habilidades e tecnologias

- **Habilidades demonstradas.** Definir o escopo e os critérios de aceite, cruzar IDs e horários entre sistemas, investigar uma falha por etapas e confirmar a recuperação com um reteste. A matriz registra o esperado, o observado e a evidência de cada decisão.
- **Tecnologias usadas.** Active Directory Domain Services, Microsoft Entra ID, Entra Cloud Sync com Password Hash Sync, PowerShell, VMware Workstation em NAT e Microsoft Authenticator. A validação usou os logs de provisionamento e entrada do Entra.

## Referências

[Configurar o Cloud Sync](https://learn.microsoft.com/en-us/entra/identity/hybrid/cloud-sync/how-to-configure) · [Diagnosticar o Cloud Sync](https://learn.microsoft.com/en-us/entra/identity/hybrid/cloud-sync/how-to-troubleshoot) · [Interpretar os eventos de MFA](https://learn.microsoft.com/en-us/entra/identity/authentication/howto-mfa-reporting#note-about-interpreting-mfa)

[Roteiro de investigação](../../investigacao-iam.md#controles) · [Casos IAM](../../README.md#identidade-híbrida) · [Portfólio](../../../README.md#iam-corporativo)

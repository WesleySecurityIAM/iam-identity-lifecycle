# Por que o console do diretório parou de abrir?

**Porque a máquina virtual do domínio estava sem rede.** O serviço de NAT do VMware estava parado no notebook. Depois da orientação para iniciá-lo, o console voltou a abrir e a mostrar as contas. Nada mudou no domínio, nas contas ou nas permissões.

Falha não planejada, em 11/09/2026. O Active Directory Users and Computers (ADUC) deixou de abrir o domínio de laboratório `empresa.lab` durante uma sessão de estudo.

## Do sintoma à causa

| Hora | O que foi conferido | O que apareceu |
|---|---|---|
| 11:14 | Console do diretório | “The server is not operational.” [Erro inicial](evidencias/01-aduc-servidor-nao-operacional.png) |
| 11:19 | DNS e LDAP no servidor | Nenhum servidor DNS configurado, e a porta 389 não respondeu. [DNS e LDAP](evidencias/02-dns-e-ldap-loopback-falharam.png) |
| 11:21 | Placa de rede da máquina virtual | `Ethernet0 = Disconnected`. [Placa e porta](evidencias/03-ethernet-desconectada-sem-listener-389.png) |
| 11:25 | Teste direto pelo endereço IP | Sem conexão. [Teste por IP](evidencias/04-teste-ip-389-sem-conexao.png) |
| 11:30 | Serviços do VMware **no notebook** | `VMware NAT Service = Stopped`. [Serviço parado](evidencias/06-servico-nat-parado-no-host.png) |
| 11:35 | Console, depois da correção | Contas visíveis de novo. [Console](evidencias/07-aduc-recuperado-cargo-departamento.png) e [consulta à conta](evidencias/08-aduc-recuperado-matricula-ou.png) |

**O passo que resolveu.** Às 11:29, a consulta de serviços foi feita [dentro da máquina virtual](evidencias/05-servicos-vmware-tools-no-guest.png) e não mostrou o problema. O serviço de NAT roda no notebook. Separar os dois ambientes foi decisivo.

**O que evitei.** Mudar IP, DNS, firewall ou recriar o domínio. Investigar na ordem console, serviços, DNS, conexão, placa e notebook mostrou que o problema não era de identidade.

<details>
<summary>Ambiente e comandos da correção</summary>

- Notebook Windows com VMware Workstation e rede da máquina virtual em NAT (VMnet8).
- Máquina virtual `DC01`, Windows Server 2025, com AD DS e DNS. Endereço `192.168.21.10/24`, gateway `192.168.21.2`.

No PowerShell do notebook, como administrador:

```powershell
Start-Service -Name "VMware NAT Service"
Get-Service -Name "VMware NAT Service"
```

Reteste dentro da máquina virtual:

```powershell
Get-NetAdapter
Test-NetConnection 192.168.21.10 -Port 389
```

</details>

<details>
<summary>O que está comprovado e o que não está</summary>

- **Por capturas.** Erro no ADUC, placa desconectada, falhas de DNS e TCP, NAT parado no notebook e a consulta posterior à conta de Diego no ADUC.
- **Por relato do operador.** Recuperação depois da orientação para iniciar o NAT, cinco serviços do AD em execução (NTDS, DNS, Netlogon, Kdc e ADWS) e as opções de conexão da placa selecionadas.
- **Não comprovado.** Execução do `Start-Service`, reteste positivo na porta 389, placa em `Up`, motivo da parada do NAT e se a correção resiste a uma reinicialização.
- **O que não concluir.** O LDAP local não depende de acesso à internet pelo NAT, então uma parada do NAT não derruba sempre o LDAP. O mecanismo exato que deixou a placa desconectada não foi determinado. A consulta à conta também não testa permissão em uma pasta.
- **Se acontecer de novo.** Coletar o tipo de inicialização do serviço, os eventos do Service Control Manager e o `vmware.log` antes de atribuir a falha a um defeito.
- Os horários vêm dos nomes das capturas, em Brasília. As oito imagens foram mantidas sem edição.

</details>

**Referências:** [Microsoft · localização de controladores de domínio](https://learn.microsoft.com/en-us/troubleshoot/windows-server/windows-security/troubleshoot-domain-controller-location-issues) · [Broadcom · rede no VMware Workstation](https://knowledge.broadcom.com/external/article?legacyId=1008367)

**Continue:** [a mesma parada do NAT no piloto híbrido](../../evidencias/sanitizadas/PILOTO-HIBRIDO-AD-ENTRA/README.md#incidente-e-reteste) · [voltar ao portfólio](../../../README.md#iam-corporativo)

# Registros sanitizados do piloto híbrido

A mudança feita no diretório de origem chegou à nuvem? Siga os horários das consultas, da interrupção e do novo ciclo para localizar em que ponto a atualização ficou pendente.

Recortes transcritos de consultas PowerShell, logs e telas do laboratório de **04/12/2026**, com nomes substituídos por **conta piloto**, **conta de controle**, **grupo piloto** e **servidor do laboratório**. Os recortes preservam o resultado e a relação entre os objetos. Os horários abaixo estão em **Brasília (UTC−3)**. Valores com precisão de minuto vêm de conferências de tela.

## Escopo

- Antes de habilitar, a consulta ao AD mostrou a usuária piloto habilitada e como única integrante direta do grupo. A busca pelo UPN planejado no Entra retornou zero usuários.
- A revisão no portal mostrou o filtro **Selected security groups**, o grupo piloto como único grupo selecionado, PHS habilitado e proteção contra exclusões com limite **1**.

## Provisionamento

| Hora e objeto | Ação e conferência |
|---|---|
| 16:02:18<br>Conta piloto | **Ação:** `Create` · **Resultado:** `Success`<br>**Correlação conferida:** O `Source ID` bateu com o GUID no AD. O `Target ID` bateu com o `Object ID` da integrante no grupo no Entra. |
| 16:02:18<br>Grupo piloto | **Ação:** `Create` · **Resultado:** `Success`<br>**Correlação conferida:** O `Source ID` bateu com o GUID do grupo no AD. A lista de membros do grupo no Entra mostrou a usuária piloto. |

## Entrada

Às **16:52:11**, o log registrou entrada `Success` no My Apps com o mesmo identificador da conta provisionada. A sessão também foi conferida no navegador. O resumo indicou MFA satisfeito por uma declaração no token. O teste foi conduzido com a senha do AD, conforme registro da sessão. A aba de detalhes desse evento ficou sem etapas de autenticação para comprovar o método primário de forma independente.

## Mudança de cargo

| Hora | Onde conferi |
|---|---|
| 17:24 | Perfil no Entra<br>**Resultado:** Cargo original `Analista de Sistemas`. |
| 17:26:08 | PowerShell no AD<br>**Resultado:** Cargo temporário `Analista de Sistemas - Teste B1`. |
| 18:50:00 | Log de provisionamento<br>**Resultado:** `Update` na mesma conta. Em `Modified Properties`, `Title` mostrou o valor temporário. |
| 18:52 | Perfil no Entra<br>**Resultado:** Cargo temporário visível. |
| 19:06:21 | PowerShell no AD<br>**Resultado:** Cargo original restaurado. |
| 19:15:44 | Log de provisionamento<br>**Resultado:** `Update` na mesma conta, com `Title` de volta ao valor original. |
| 19:25 | Perfil no Entra<br>**Resultado:** Cargo original confirmado. |

## Controle

Às **19:08:42**, a consulta ao AD encontrou a conta de controle e a listagem do grupo mostrou somente a piloto. Às **19:12**, a lista do Entra mostrou a conta de controle já existente com `On-premises sync enabled = No` e a piloto com `Yes`. O resultado cobre as duas contas observadas.

## Incidente

| Hora | Evidência |
| --- | --- |
| 18:29 | O portal mostrou o agente `Inactive`. |
| Na investigação | O teste sob demanda registrou `ResourceNotFound` na importação. A consulta direta ao AD encontrou a usuária pelo mesmo caminho. |
| 18:35:46 | Os serviços do agente estavam `Running` e a VM falhou ao resolver o endereço testado. |
| 18:37:10 | `VMware NAT Service` estava `Stopped` no notebook. |
| 18:39:59 | Após iniciar o NAT, o teste TCP/443 da VM retornou `True`. |
| 18:50 | Após reiniciar o agente local, o portal mostrou `Active`. O log registrou o `Update` do cargo às 18:50:00. |

Esse reteste valida a volta do ciclo regular. A causa da parada do NAT e o resultado de uma nova execução sob demanda ficaram indeterminados.

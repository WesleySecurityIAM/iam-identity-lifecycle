# Emergência — eventos das duas contas e do grupo validado

Qual conta de emergência executou cada operação? Siga os horários e os responsáveis para verificar a ação administrativa e a limpeza ao fim do exercício.

Recorte de leitura preparado em 07/10/2026 a partir dos registros 05–06. Horários de 24/09/2026 em Brasília (UTC−03:00). A publicação usa aliases dos eventos e objetos.

<a id="criacao"></a>

## 1. Criar as contas — 17:24–17:25

| Horário | Executor / alvo |
|---|---|
| 17:24:17 | ADMIN-LAB-001 → bg-lab-01<br>**Evento:** Add user<br>**Resultado:** success |
| 17:25:52 | ADMIN-LAB-001 → bg-lab-02<br>**Evento:** Add user<br>**Resultado:** success |

<a id="papeis"></a>

## 2. Atribuir administração — 19:03–19:04

| Horário | Conta que recebeu o papel |
|---|---|
| 19:03:43 | bg-lab-01<br>**Alteração / executor:** Global Administrator / ADMIN-LAB-001<br>**Resultado:** success |
| 19:04:04 | bg-lab-02<br>**Alteração / executor:** Global Administrator / ADMIN-LAB-001<br>**Resultado:** success |

<a id="entradas"></a>

## 3. Confirmar entradas no portal — 19:07 e 19:21

| Horário | Conta |
|---|---|
| 19:07:05 | bg-lab-01<br>**Aplicação / código:** Azure Portal / 0<br>**Interpretação:** Êxito; MFA satisfeita por claim anterior, sem identificar novo desafio. |
| 19:21:25 | bg-lab-02<br>**Aplicação / código:** Azure Portal / 0<br>**Interpretação:** Êxito; MFA satisfeita por claim anterior, sem identificar novo desafio. |

Esses eventos comprovam entrada na aplicação. As provas de método 07–10 são eventos distintos, descritos no [recorte das capturas](12-recortes-das-capturas.md#mfa).

<a id="grupo"></a>

## 4. Operar e excluir o mesmo grupo — 19:12–19:26

As três operações da tabela se referem ao mesmo objeto, identificado como `GRUPO-EMERG-01`.

| Horário | Executor |
|---|---|
| 19:12:10 | bg-lab-01<br>**Ação:** Add group<br>**Resultado:** success |
| 19:24:38 | bg-lab-02<br>**Ação:** Update group<br>**Resultado:** success |
| 19:26:14 | bg-lab-02<br>**Ação:** Delete group<br>**Resultado:** success |

Criação com descrição “Teste administrativo bg-lab-01”; alteração para “Teste2 administrativo bg-lab-02”; exclusão posterior. Essas ações demonstram administração pelas duas contas. Não representam recuperação durante indisponibilidade real.

<details>
<summary>Fontes e rastreabilidade — consultar somente se necessário</summary>

[05 — Auditoria](05-audit-extrato.json) e [06 — Sign-ins](06-signins-extrato.json) identificam eventos e entidades por aliases e preservam os hashes das fontes privadas. O 05 também contém cadastro de passkeys e ensaio de outro grupo pelo administrador habitual. O 06 contém a entrada habitual e um desafio anterior.

</details>

# Emergência — recortes das capturas de 24/09/2026

O que as telas comprovam sobre as contas de emergência? Compare a etapa de autenticação, o estado geral da entrada e as ações administrativas registradas.

Transcrição dos campos relevantes das oito capturas do laboratório. Os números de prova remetem aos originais preservados em área privada. Os identificadores públicos são aliases. Horários dos eventos em Brasília (UTC−03:00).

<a id="contas"></a>

## 01–02 — Contas e papéis

| Prova | Observação |
|---|---|
| 01 | As duas contas alternativas bg-lab-01 e bg-lab-02 aparecem como Member e cloud-only.<br>**Limite:** Consulta do estado das contas. A criação está na auditoria. |
| 02 | As duas contas alternativas aparecem com atribuição direta de Global Administrator, mantida na conferência.<br>**Limite:** Atribuição registrada. Independência de custódia e recuperação ainda a validar. |

<a id="operacoes"></a>

## 03–04 — Operações no mesmo grupo

| Prova | Horário auditado | Ação e estado observado |
|---|---|---|
| 03 | 19:12:10 | A bg-lab-01 criou o grupo de teste GRUPO-EMERG-01. O grupo foi consultado sem membros. |
| 04 | 19:24:38 | A bg-lab-02 alterou a descrição do mesmo grupo. A exclusão às 19:26:14 está registrada na auditoria. |

[Criação, alteração e exclusão auditadas](11-eventos-do-teste.md#grupo).

<a id="mfa"></a>

## 07–10 — Identidade e etapas de autenticação

| Provas | Evento | Identidade e resultado |
|---|---|---|
| 07–08 | MFA-BG-01, 18:55:22 | bg-lab-01, etapas de senha e notificação concluídas. As duas abas se referem à mesma tentativa. |
| 09–10 | MFA-BG-02, 19:23:09 | bg-lab-02, etapas de senha e código OATH concluídas. As duas abas se referem à mesma tentativa. |

Nas duas tentativas, as etapas registraram êxito e MFA concluída. O estado geral exibido foi Interrupted, associado à pergunta sobre permanecer conectado. As entradas no portal com código 0 estão em [eventos distintos](11-eventos-do-teste.md#entradas). A coleta das telas de MFA ocorreu às 20:25–20:26.

# IAM-009 — Acesso após remoção de grupo

Felipe já tinha uma conexão com o servidor quando saiu do grupo financeiro. A empresa precisa saber quando o arquivo ficou protegido. Compare a leitura na conexão existente, após reconectar e após restaurar o grupo.

**Após a retirada de Felipe do grupo `GG_FIN_READ`, a leitura continuou na conexão SMB aberta.** Quando ele se reconectou, o servidor aceitou a conexão e negou a leitura. Após restaurar o grupo e reconectar, Felipe voltou a abrir o arquivo em 17/09/2026.

O [registro da solicitação de teste e da restauração prevista](../../../00-operacao-itsm/05-fila-tickets.md#iam-009) inclui uma aprovação simulada às 11:50. Esse horário é fictício. Os horários das provas aparecem junto aos comandos, em UTC−03:00.

[Confirmar a leitura inicial](#1-estado-e-teste-antes-da-retirada) · [Testar a conexão mantida](#2-retirada-do-grupo-e-leitura-na-conexão-mantida) · [Repetir após reconectar](#3-nova-conexão-e-leitura-negada) · [Validar a restauração](#4-restauração-e-validação-final) · [Interpretar a sequência](#o-que-a-sequência-permite-concluir) · [Limites do reteste](#origem-e-limites)

<a id="antes"></a>

**Como conferir a retirada.** Compare a associação no AD com a leitura do mesmo arquivo por Felipe. Se apenas o grupo tivesse sido consultado, a leitura ainda possível às 12h07 passaria despercebida.

## 1. Estado e teste antes da retirada

| Prova | Horário | Resultado |
|---|---|---|
| [01 — Grupo e pasta antes do teste](01-grupo-e-compartilhamento-iniciais.png) | 11:51:53 | Felipe no grupo de leitura. Pasta RelatoriosFin e caminho conferidos. |
| [02 — Conexão e leitura como Felipe](02-conexao-felipe-leitura-permitida.png) | 11:55:20 | `net use` aceito como Felipe. Arquivo lido antes da retirada. |

<a id="retirada"></a>

## 2. Retirada do grupo e leitura na conexão mantida

| Prova | Horário | Resultado |
|---|---|---|
| [03 — Felipe ausente do grupo](03-felipe-ausente-do-grupo.png) | 12:06:10 | FelipePresente=False e TotalMembros=0 após a retirada relatada. |
| [04 — Leitura com a conexão mantida](04-leitura-permitida-apos-remocao.png) | 12:07:07 | Conteúdo ainda lido após remoção; operador informa que manteve a conexão. |

<a id="reconexao"></a>

## 3. Nova conexão e leitura negada

| Prova | Horário | Resultado |
|---|---|---|
| [05 — Nova conexão e leitura negada](05-reconexao-leitura-negada.png) | 12:10:22 | Lista `net use` vazia, conexão aceita como Felipe e leitura negada. |

<a id="restauracao"></a>

## 4. Restauração e validação final

[06 — Grupo restaurado e leitura permitida](06-grupo-restaurado-leitura-permitida.png) mostra Felipe novamente no grupo às **12:12:19** e, após desconexão/reconexão, leitura permitida às **12:16:59**, encerrando o exercício com a associação original restabelecida.

## O que a sequência permite concluir

O resultado distingue alteração de associação no diretório de acesso pela conexão existente. A manutenção do contexto de autorização anterior é uma explicação compatível com a sequência, sem inspeção direta de tokens. A conexão SMB aceita na prova 05 não significa autorização para ler o arquivo.

[Comparar com L04 no Flask](../../../00-CIAM-001/04-engenharia-iam-ciam/autorizacao-por-empresa.md#vinculo) · A mesma pergunta sobre uma sessão já aberta foi testada em outra aplicação, com vínculo consultado a cada leitura.

## Origem e limites

- Capturas sem edição. Ordenação pelos horários dos comandos: o arquivo original de 12:25:23 mostra o teste das 12:10:22 e foi capturado novamente pelo operador para incluir mais contexto; vem antes do arquivo de 12:17:44, que mostra a restauração.
- Na prova 05, /delete informa que a conexão não foi encontrada (2250), não que acabou de ser excluída. A lista vazia e a reconexão estão visíveis; a desconexão anterior não está.
- Get-Date registra o relógio próximo ao teste, não o instante auditado de cada operação. A remoção é sustentada pelo estado posterior e relato; não há evento de auditoria anexado.
- A identificação do token/protocolo e um inventário completo das sessões não foram coletados. Não generalizar o comportamento para toda aplicação ou sessão.
- Senhas foram solicitadas por entrada oculta; nenhum valor aparece. IP privado do laboratório mantido como contexto. Origens e SHA-256 preservados no manifesto privado.

[Roteiro de investigação](../../investigacao-iam.md#retirada) · [Casos IAM](../../README.md#investigações-iam) · [Portfólio](../../../README.md#iam-corporativo)

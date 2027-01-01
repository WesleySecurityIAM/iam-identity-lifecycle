# IAM-011 — Atualização do cadastro fictício de RH

A atualização posterior do RH altera a interpretação da pré-admissão? Compare as duas versões do cadastro e preserve a data em que cada uma estava disponível.

Em 18/09/2026, a pedido do operador Wesley, foi criada uma nova versão da fonte fictícia de RH de 29/08. A única alteração de conteúdo é o status de EMP0001, Ana Ribeiro: **PRE_ADMISSAO → ATIVO**. A admissão permanece em 15/09/2026.

## Linha relevante para este ticket

| Campo de EMP0001 — Ana Ribeiro | O que dizem as duas fontes |
|---|---|
| Cargo / área | **RH de 29/08:** Analista Financeiro / Financeiro<br>**Cópia atualizada em 18/09:** Mantidos. |
| Gestor | **RH de 29/08:** Carlos Lima<br>**Cópia atualizada em 18/09:** Mantido. |
| Admissão | **RH de 29/08:** 15/09/2026<br>**Cópia atualizada em 18/09:** Mantida. |
| Status | **RH de 29/08:** PRE_ADMISSAO<br>**Cópia atualizada em 18/09:** ATIVO. |

Esta atualização manual simulada alinha o cadastro ao resultado da ativação já demonstrada pelas evidências 05 e 06. Não é exportação de um sistema de RH, nem prova de atualização do RH em 15/09. Os demais oito registros foram copiados sem nova validação do estado atual.

Validação: comparação por employee_id; nove registros nas duas versões; somente EMP0001/status difere. O arquivo original de 29/08 foi preservado e o fechamento histórico do ticket permanece em 15/09.

## Consultar os arquivos completos utilizados

| Versão | Papel |
|---|---|
| [RH de 29/08 — prova 07](../fontes-rh/rh-2026-08-29.csv) | Nove registros fictícios; Ana em PRE_ADMISSAO. |
| [RH atualizado em 18/09 — prova 08](../fontes-rh/rh-2026-09-18.csv) | Nove registros fictícios; somente o status de Ana foi alterado. |

As cópias originais das provas [07](EV-IAM-011-07-rh-2026-08-29.csv) e [08](EV-IAM-011-08-rh-2026-09-18.csv) foram mantidas e têm conteúdo idêntico às versões do catálogo. O recorte acima permite revisar Ana; os CSVs completos permitem conferir origem e preservação das demais pessoas.

[Voltar à sequência de evidências de Ana](README.md) · [Ticket IAM-011](../../../operacao-itsm/fila-de-tickets.md#iam-011).

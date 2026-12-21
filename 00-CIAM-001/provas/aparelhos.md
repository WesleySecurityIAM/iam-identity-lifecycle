# D01 · Autorização do aparelho

Depois da troca simulada, o celular antigo recebeu somente a negativa, mesmo com o cookie de sessão preservado. O novo recebeu o relatório.

**[Objetivo, regra e interpretação do teste](../04-engenharia-iam-ciam/troca-de-aparelho.md)** · [Fonte da rodada](../recuperacao-pj/rodada-02.txt#L30-L39)

## Extrato do Flask local · 20/12/2026

Sessões e dados simulados. Os horários da rodada usam UTC−03:00.

```text
[D01] python primeiro_teste.py --testar-aparelhos
Decisao interna: aparelho_sem_autorizacao | cadastros preservados
Novo pendente: 403 FORBIDDEN | Leitura negada.
Decisao interna: leitura_permitida | cadastros preservados
Antigo ainda autorizado: 200 OK | Relatorio A - Empresa A
Decisao interna: leitura_permitida | cadastros preservados
Novo autorizado: 200 OK | Relatorio A - Empresa A
Decisao interna: aparelho_sem_autorizacao | cadastros preservados
Antigo revogado, mesma sessao: 403 FORBIDDEN | Leitura negada.
PASSOU - Mesmo cookie de sessao antes e depois da revogacao.
```

[Preparar o ambiente](../recuperacao-pj/README.md#como-reproduzir) e executar `python reproduzir.py D01`.

[Engenharia](../04-engenharia-iam-ciam/README.md) · [CIAM-001](../README.md)

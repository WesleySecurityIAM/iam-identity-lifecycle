# L01–L04 · Vínculo empresarial

B consegue ler o relatório de B. A recebe a negativa no mesmo relatório. Ao perder o próprio vínculo com A, o operador A também deixa de ler o relatório de A na mesma sessão.

**[Objetivo, regra e interpretação do teste](../04-engenharia-iam-ciam/autorizacao-por-empresa.md)** · [Fonte da rodada](../recuperacao-pj/rodada-02.txt#L3-L28)

## Extrato do Flask local · 20/12/2026

Sessões e dados simulados. Os horários da rodada usam UTC−03:00.

```text
[L01] python primeiro_teste.py --empresa A --operador A
Decisao interna: leitura_permitida | cadastros preservados
GET /relatorios/relatorio-a -> 200 OK
Relatorio A - Empresa A
PASSOU - Operador A leu o relatorio da Empresa A.
```

```text
[L02] python primeiro_teste.py --empresa B --operador B
Decisao interna: leitura_permitida | cadastros preservados
GET /relatorios/relatorio-b -> 200 OK
Relatorio B - Empresa B
PASSOU - Operador B leu o relatorio da Empresa B.
```

```text
[L03] python primeiro_teste.py --empresa B --operador A
Decisao interna: vinculo_ausente_ou_inativo | cadastros preservados
GET /relatorios/relatorio-b -> 403 FORBIDDEN
Leitura negada.
PASSOU - Operador A teve a leitura negada sem receber o relatorio.
```

```text
[L04] python primeiro_teste.py --retestar-vinculo
Decisao interna: leitura_permitida | cadastros preservados
Antes da inativacao: 200 OK
Relatorio A - Empresa A
Decisao interna: vinculo_ausente_ou_inativo | cadastros preservados
Depois da inativacao: 403 FORBIDDEN
Leitura negada.
PASSOU - Mesma sessao, vinculo inativo e relatorio protegido.
```

[Preparar o ambiente](../recuperacao-pj/README.md#como-reproduzir) e executar `python reproduzir.py L01 L02 L03 L04`.

[Engenharia](../04-engenharia-iam-ciam/README.md) · [CIAM-001](../README.md)

# L01–L04 · Vínculo empresarial

O teste começa com cada operador lendo o relatório da própria empresa. Depois compara a leitura entre empresas e a retirada do vínculo com a sessão aberta.

**[Como interpretar a decisão do servidor](../04-engenharia-iam-ciam/autorizacao-por-empresa.md)** · [Código da regra e dos testes](../04-engenharia-iam-ciam/autorizacao-por-empresa.md#codigo) · [Fonte da rodada](../recuperacao-pj/rodada-02.txt#L3-L28)

## Extrato do Flask local · 20/12/2026

Sessões e aparelhos simulados. Cada trecho vem da mesma rodada local, em UTC−03:00.

<a id="l01"></a>

### Operador A abre o relatório da Empresa A · L01

A leitura da própria empresa estabelece a referência de acesso do operador A antes de retirar o vínculo em L04.

[Ver o teste em Python](../recuperacao-pj/primeiro_teste.py#L61-L89) · [Localizar na rodada completa](../recuperacao-pj/rodada-02.txt#L3-L7)

```text
[L01] python primeiro_teste.py --empresa A --operador A
Decisao interna: leitura_permitida | cadastros preservados
GET /relatorios/relatorio-a -> 200 OK
Relatorio A - Empresa A
PASSOU - Operador A leu o relatorio da Empresa A.
```

<a id="l02"></a>

### Operador B abre o relatório da Empresa B · L02

O relatório B existe e pode ser lido por alguém vinculado à Empresa B. A próxima comparação mantém o recurso e troca o operador.

[Ver o teste em Python](../recuperacao-pj/primeiro_teste.py#L61-L89) · [Localizar na rodada completa](../recuperacao-pj/rodada-02.txt#L9-L13)

```text
[L02] python primeiro_teste.py --empresa B --operador B
Decisao interna: leitura_permitida | cadastros preservados
GET /relatorios/relatorio-b -> 200 OK
Relatorio B - Empresa B
PASSOU - Operador B leu o relatorio da Empresa B.
```

<a id="l03"></a>

### Operador A tenta abrir o relatório da Empresa B · L03

A resposta a A não contém dados de B. O motivo interno atribui a recusa ao vínculo com a empresa do relatório.

[Ver o teste em Python](../recuperacao-pj/primeiro_teste.py#L75-L87) · [Localizar na rodada completa](../recuperacao-pj/rodada-02.txt#L15-L19)

```text
[L03] python primeiro_teste.py --empresa B --operador A
Decisao interna: vinculo_ausente_ou_inativo | cadastros preservados
GET /relatorios/relatorio-b -> 403 FORBIDDEN
Leitura negada.
PASSOU - Operador A teve a leitura negada sem receber o relatorio.
```

<a id="l04"></a>

### Operador A perde o vínculo com a empresa durante a sessão · L04

Só o vínculo foi inativado. O teste confere a identidade na sessão após a recusa e restaura o cadastro ao final.

[Ver o teste em Python](../recuperacao-pj/primeiro_teste.py#L92-L118) · [Localizar na rodada completa](../recuperacao-pj/rodada-02.txt#L21-L28)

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

[Reproduzir apenas este grupo](../recuperacao-pj/README.md#como-reproduzir) · Use os identificadores `L01 L02 L03 L04` após `reproduzir.py`.

[Matriz completa](../recuperacao-pj/README.md) · [Engenharia](../04-engenharia-iam-ciam/README.md) · [CIAM-001](../README.md)

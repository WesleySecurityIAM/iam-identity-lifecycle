# L01–L04 · Vínculo empresarial

O operador tenta consultar um relatório. A equipe precisa distinguir uma sessão ausente de uma permissão retirada. Compare primeiro dois operadores no mesmo recurso e depois o mesmo operador antes e depois da mudança de vínculo.

**[Entender como a empresa do relatório afeta a leitura](../04-engenharia-iam-ciam/autorizacao-por-empresa.md)** · [Ver como o servidor consulta o vínculo](../04-engenharia-iam-ciam/autorizacao-por-empresa.md#codigo) · [Conferir o trecho original da rodada de 20/12](../recuperacao-pj/rodada-02.txt#L3-L28)

## Extrato do Flask local · 20/12/2026

Sessões e aparelhos simulados. Cada trecho vem da mesma rodada local, em UTC−03:00.

<a id="l01"></a>

### Operador A abre o relatório da Empresa A · L01

**Qual leitura serve de referência para testar uma retirada posterior?**

A leitura da própria empresa estabelece a referência de acesso do operador A antes de retirar o vínculo em L04.

[L01 em Python · Conferir a referência da Empresa A](../recuperacao-pj/primeiro_teste.py#L61-L89) · [Conferir a saída original de L01](../recuperacao-pj/rodada-02.txt#L3-L7)

```text
[L01] python primeiro_teste.py --empresa A --operador A
Decisao interna: leitura_permitida | cadastros preservados
GET /relatorios/relatorio-a -> 200 OK
Relatorio A - Empresa A
PASSOU - Operador A leu o relatorio da Empresa A.
```

<a id="l02"></a>

### Operador B abre o relatório da Empresa B · L02

**Como confirmar que o relatório B existe e pode ser consultado por um leitor da empresa?**

O relatório B existe e pode ser lido por alguém vinculado à Empresa B. A próxima comparação mantém o recurso e troca o operador.

[L02 em Python · Conferir a leitura de referência da Empresa B](../recuperacao-pj/primeiro_teste.py#L61-L89) · [Conferir a saída original de L02](../recuperacao-pj/rodada-02.txt#L9-L13)

```text
[L02] python primeiro_teste.py --empresa B --operador B
Decisao interna: leitura_permitida | cadastros preservados
GET /relatorios/relatorio-b -> 200 OK
Relatorio B - Empresa B
PASSOU - Operador B leu o relatorio da Empresa B.
```

<a id="l03"></a>

### Operador A tenta abrir o relatório da Empresa B · L03

**Mantendo o relatório B e trocando o leitor, os dados da empresa continuam protegidos?**

A resposta a A não contém dados de B. O motivo interno atribui a recusa ao vínculo com a empresa do relatório.

[L03 em Python · Comparar o corpo recebido com a resposta prevista para A](../recuperacao-pj/primeiro_teste.py#L75-L87) · [Conferir a saída original de L03](../recuperacao-pj/rodada-02.txt#L15-L19)

```text
[L03] python primeiro_teste.py --empresa B --operador A
Decisao interna: vinculo_ausente_ou_inativo | cadastros preservados
GET /relatorios/relatorio-b -> 403 FORBIDDEN
Leitura negada.
PASSOU - Operador A teve a leitura negada sem receber o relatorio.
```

<a id="l04"></a>

### Operador A perde o vínculo com a empresa durante a sessão · L04

**Se só o vínculo mudar, o que acontece na próxima leitura da mesma sessão?**

Só o vínculo foi inativado. O teste confere a identidade na sessão após a recusa e restaura o cadastro ao final.

[L04 em Python · Localizar a alteração, o reteste e a restauração do vínculo](../recuperacao-pj/primeiro_teste.py#L92-L118) · [Conferir a saída original de L04](../recuperacao-pj/rodada-02.txt#L21-L28)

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

**Alcance desta prova.** O caso L04 isola a mudança de vínculo com sessão simulada. Para confirmar o comportamento após autenticação pelo provedor, é preciso repetir a retirada no navegador.

[Repetir estes cenários no Flask local](../recuperacao-pj/README.md#como-reproduzir) · Use os identificadores `L01 L02 L03 L04` após `reproduzir.py`.

[Comparar as 12 previsões com as respostas](../recuperacao-pj/README.md) · [Investigar outra causa da recusa](../04-engenharia-iam-ciam/README.md) · [Voltar à jornada do operador](../README.md)

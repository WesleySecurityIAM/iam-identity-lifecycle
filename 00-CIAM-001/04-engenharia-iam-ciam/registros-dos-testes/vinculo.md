# Vínculo empresarial

<a id="l01l04--vínculo-empresarial"></a>

O operador tenta consultar um relatório. A equipe precisa distinguir uma sessão ausente de uma permissão retirada. Compare primeiro dois operadores no mesmo recurso e depois o mesmo operador antes e depois da mudança de vínculo.

**[Entender como a empresa do relatório afeta a leitura](../autorizacao-por-empresa.md)** · [Ver como o servidor consulta o vínculo](../autorizacao-por-empresa.md#codigo) · [Conferir o trecho original da rodada de 30/12](../testes-de-acesso/rodada-03.txt#L60-L85)

<a id="extrato-do-flask-local--20122026"></a>

## Extrato do Flask local · 30/12/2026

Sessões e aparelhos simulados. Cada trecho vem da mesma rodada local, em UTC−03:00.

<a id="l01"></a>

<a id="operador-a-abre-o-relatório-da-empresa-a--l01"></a>

### Operador A abre o relatório da Empresa A

**Qual leitura serve de referência para testar uma retirada posterior?**

A leitura da própria empresa mostra o acesso normal do operador A, antes de o vínculo ser retirado no último teste.

[Conferir a referência da Empresa A, em Python](../testes-de-acesso/primeiro_teste.py#L61-L89) · [Conferir a saída original](../testes-de-acesso/rodada-03.txt#L60-L64)

```text
[Operador A abre o relatorio da Empresa A] python primeiro_teste.py --empresa A --operador A
Decisao interna: leitura_permitida | cadastros preservados
GET /relatorios/relatorio-a -> 200 OK
Relatorio A - Empresa A
PASSOU - Operador A leu o relatorio da Empresa A.
```

<a id="l02"></a>

<a id="operador-b-abre-o-relatório-da-empresa-b--l02"></a>

### Operador B abre o relatório da Empresa B

**Como confirmar que o relatório B existe e pode ser consultado por um leitor da empresa?**

O relatório B existe e pode ser lido por alguém vinculado à Empresa B. A próxima comparação mantém o recurso e troca o operador.

[Conferir a leitura de referência da Empresa B, em Python](../testes-de-acesso/primeiro_teste.py#L61-L89) · [Conferir a saída original](../testes-de-acesso/rodada-03.txt#L66-L70)

```text
[Operador B abre o relatorio da Empresa B] python primeiro_teste.py --empresa B --operador B
Decisao interna: leitura_permitida | cadastros preservados
GET /relatorios/relatorio-b -> 200 OK
Relatorio B - Empresa B
PASSOU - Operador B leu o relatorio da Empresa B.
```

<a id="l03"></a>

<a id="operador-a-tenta-abrir-o-relatório-da-empresa-b--l03"></a>

### Operador A pede o relatório da Empresa B

**Mantendo o relatório B e trocando o leitor, os dados da empresa continuam protegidos?**

A resposta ao operador A não contém dados da Empresa B. O motivo interno atribui a recusa ao vínculo com a empresa do relatório.

[Comparar o corpo recebido com a resposta prevista para o operador A, em Python](../testes-de-acesso/primeiro_teste.py#L75-L87) · [Conferir a saída original](../testes-de-acesso/rodada-03.txt#L72-L76)

```text
[Operador A pede o relatorio da Empresa B] python primeiro_teste.py --empresa B --operador A
Decisao interna: vinculo_ausente_ou_inativo | cadastros preservados
GET /relatorios/relatorio-b -> 403 FORBIDDEN
Leitura negada.
PASSOU - Operador A teve a leitura negada sem receber o relatorio.
```

<a id="l04"></a>

<a id="operador-a-perde-o-vínculo-com-a-empresa-durante-a-sessão--l04"></a>

### Operador A perde o vínculo sem sair da conta

**Se só o vínculo mudar, o que acontece na próxima leitura da mesma sessão?**

Só o vínculo foi inativado. O teste confere a identidade na sessão após a recusa e restaura o cadastro ao final.

[Localizar a alteração, o reteste e a restauração do vínculo, em Python](../testes-de-acesso/primeiro_teste.py#L92-L118) · [Conferir a saída original](../testes-de-acesso/rodada-03.txt#L78-L85)

```text
[Operador A perde o vinculo sem sair da conta] python primeiro_teste.py --retestar-vinculo
Decisao interna: leitura_permitida | cadastros preservados
Antes da inativacao: 200 OK
Relatorio A - Empresa A
Decisao interna: vinculo_ausente_ou_inativo | cadastros preservados
Depois da inativacao: 403 FORBIDDEN
Leitura negada.
PASSOU - Mesma sessao, vinculo inativo e relatorio protegido.
```

**Alcance desta prova.** O último teste muda só o vínculo, com uma sessão simulada. [Com login pelo Keycloak](../login-keycloak/README.md#vinculo-retirado), o resultado foi o mesmo.

[Repetir estes cenários no Flask local](../testes-de-acesso/README.md#como-reproduzir) · Use os nomes curtos `operador-a operador-b relatorio-de-outra-empresa vinculo-retirado` depois de `reproduzir.py`.

[Comparar as 12 previsões com as respostas](../testes-de-acesso/README.md) · [Investigar outra causa da recusa](../README.md) · [Voltar à jornada do operador](../../README.md)

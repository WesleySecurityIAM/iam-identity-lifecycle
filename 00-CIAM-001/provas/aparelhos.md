# Troca de celular · D01

Depois da troca simulada, o celular antigo recebeu somente a negativa, mesmo com o cookie de sessão preservado. O novo recebeu o relatório.

**[Como interpretar a decisão do servidor](../04-engenharia-iam-ciam/troca-de-aparelho.md)** · [Código da regra e dos testes](../04-engenharia-iam-ciam/troca-de-aparelho.md#codigo) · [Fonte da rodada](../recuperacao-pj/rodada-02.txt#L30-L39)

## Extrato do Flask local · 20/12/2026

Sessões e aparelhos simulados. Cada trecho vem da mesma rodada local, em UTC−03:00.

<a id="d01"></a>

### Operador troca de celular e testa a leitura nos dois aparelhos · D01

O teste altera os estados no servidor e repete a leitura. O mesmo cookie no aparelho antigo permite verificar a recusa sem encerrar a sessão.

[Ver o teste em Python](../recuperacao-pj/primeiro_teste.py#L128-L166) · [Localizar na rodada completa](../recuperacao-pj/rodada-02.txt#L30-L39)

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

[Reproduzir apenas este grupo](../recuperacao-pj/README.md#como-reproduzir) · Use os identificadores `D01` após `reproduzir.py`.

[Matriz completa](../recuperacao-pj/README.md) · [Engenharia](../04-engenharia-iam-ciam/README.md) · [CIAM-001](../README.md)

# Troca de celular · D01

O operador precisa voltar a usar o celular novo. A empresa também precisa saber se o antigo ainda consegue consultar dados. Compare o mesmo relatório nas duas sessões antes e depois da troca.

**[Interpretar a autorização em cada aparelho](../04-engenharia-iam-ciam/troca-de-aparelho.md)** · [Ver como o teste mantém as sessões separadas](../04-engenharia-iam-ciam/troca-de-aparelho.md#codigo) · [Conferir o trecho original da rodada de 20/12](../recuperacao-pj/rodada-02.txt#L30-L39)

## Extrato do Flask local · 20/12/2026

Sessões e aparelhos simulados. Cada trecho vem da mesma rodada local, em UTC−03:00.

<a id="d01"></a>

### Operador troca de celular e testa a leitura nos dois aparelhos · D01

**O que acontece em cada celular quando a autorização muda sem encerrar a sessão antiga?**

O teste altera os estados no servidor e repete a leitura. O mesmo cookie no aparelho antigo permite verificar a recusa sem encerrar a sessão.

[D01 em Python · Conferir a troca de estado e a continuidade da sessão antiga](../recuperacao-pj/primeiro_teste.py#L128-L166) · [Conferir a saída original de D01](../recuperacao-pj/rodada-02.txt#L30-L39)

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

**Alcance desta prova.** A comparação verifica a autorização simulada em cada leitura. Ela não comprova posse física do celular ou vínculo criptográfico.

[Repetir estes cenários no Flask local](../recuperacao-pj/README.md#como-reproduzir) · Use os identificadores `D01` após `reproduzir.py`.

[Comparar as 12 previsões com as respostas](../recuperacao-pj/README.md) · [Investigar outra causa da recusa](../04-engenharia-iam-ciam/README.md) · [Voltar à jornada do operador](../README.md)

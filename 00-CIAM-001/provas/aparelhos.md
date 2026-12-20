# O celular antigo ainda consegue ler o relatório?

**Após a troca de autorização, o celular antigo perdeu a leitura mesmo com a sessão aberta.** Em D01, o mesmo operador pediu o mesmo relatório em duas sessões, uma para cada aparelho fictício.

| [D01 · respostas observadas](../recuperacao-pj/rodada-02.txt#L30-L39) | Antes da troca | Depois da troca |
|---|---|---|
| Celular novo | Pendente · `403` | Autorizado · `200` |
| Celular antigo | Autorizado · `200` | Revogado · `403` |

O teste alterou o estado dos dois aparelhos no servidor e confirmou que o cookie do celular antigo permaneceu igual. A negativa devolveu “Leitura negada.” e o motivo interno foi `aparelho_sem_autorizacao`.

**Limite.** A prova cobre a política de leitura em um cadastro simulado. O teste não verifica posse física do aparelho nem encerramento da sessão no provedor.

[Ver quando a recuperação efetivamente termina](retomada.md)

### Como conferir

Na [pasta da matriz](../recuperacao-pj/README.md#como-reproduzir), com o ambiente preparado, execute `python reproduzir.py D01`. Os links nos resultados abrem os trechos da rodada local de 20/12/2026, com sessões simuladas no Flask.

[Teste das duas sessões](../recuperacao-pj/primeiro_teste.py#L128-L157) · [Voltar à jornada PJ](../README.md)

# O celular antigo ainda consegue ler depois da troca?

**O antigo perdeu a leitura mesmo com a sessão aberta. O novo só recebeu o relatório após a autorização.** O objetivo de D01 é verificar se o servidor aplica o estado atual de cada aparelho.

**Para Produto.** Na troca planejada, o operador precisa voltar a trabalhar no aparelho novo e ter segurança de que o antigo perdeu a leitura. Testar só o novo deixaria a segunda pergunta sem resposta.

## D01 · Mesmo operador, duas sessões

No Flask local, cada aparelho fictício usa uma sessão própria do operador A. A empresa, o relatório e a permissão permanecem iguais. O teste altera o estado dos dois aparelhos no cadastro do servidor e repete a leitura.

| Aparelho | Antes | Depois | Resultado esperado |
|---|---|---|---|
| Novo | Pendente · `403` | Autorizado · `200` | Ler só depois da troca. |
| Antigo | Autorizado · `200` | Revogado · `403` | Perder a leitura na sessão já aberta. |

**Para Engenharia.** A [consulta no servidor](../recuperacao-pj/primeiro_teste.py#L41-L47) usa a combinação de operador, empresa e aparelho. [O reteste](../recuperacao-pj/rodada-02.txt#L30-L39) registrou `aparelho_sem_autorizacao` nas recusas e “Leitura negada.” no lugar do relatório. O cookie da sessão antiga permaneceu igual.

**Limite.** D01 altera o cadastro diretamente. A prova cobre autorização por aparelho simulado, sem demonstrar posse de uma chave, reconhecimento físico do celular ou encerramento de sessão no provedor.

**Reprodução** · [Preparar o ambiente](../recuperacao-pj/README.md#como-reproduzir) e executar `python reproduzir.py D01`.

[Teste em Python](../recuperacao-pj/primeiro_teste.py#L128-L157) · [Extrato D01](../provas/aparelhos.md) · [Engenharia](README.md) · [CIAM-001](../README.md)

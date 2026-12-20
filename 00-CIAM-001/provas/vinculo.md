# A sessão continua ativa quando o vínculo termina?

**Na simulação, o operador A permaneceu identificado e perdeu a leitura na requisição seguinte.** O teste L04 manteve o operador, a sessão, o aparelho, a permissão de leitura e o relatório. Só o vínculo de A com a empresa mudou.

| [L04 · mesma sessão e mesmo relatório](../recuperacao-pj/rodada-02.txt#L21-L28) | Resposta | Motivo interno |
|---|---|---|
| Vínculo ativo | `200` com o relatório A | `leitura_permitida` |
| Vínculo inativo | `403` com “Leitura negada.” | `vinculo_ausente_ou_inativo` |

**Controle complementar.** No mesmo relatório B, [B recebeu o conteúdo](../recuperacao-pj/rodada-02.txt#L9-L13) e [A recebeu apenas a negativa](../recuperacao-pj/rodada-02.txt#L15-L19). O Flask encontra a empresa pelo cadastro do relatório e consulta o vínculo a cada leitura.

**Limite.** L04 começa com uma sessão preparada. No [teste pelo navegador com Keycloak](../login-clientes/README.md#resultados-no-navegador), L02 e L03 têm evidências parciais e L04 está pendente.

### Como conferir

Na [pasta da matriz](../recuperacao-pj/README.md#como-reproduzir), com o ambiente preparado, execute `python reproduzir.py L02 L03 L04`. Os links nos resultados abrem os trechos da rodada local de 20/12/2026, com sessões simuladas no Flask.

[Teste de retirada e restauração do vínculo](../recuperacao-pj/primeiro_teste.py#L92-L118) · [Voltar à jornada PJ](../README.md)

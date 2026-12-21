# O que acontece quando o operador perde o vínculo com a empresa?

**Sim, no teste local. A sessão continuou identificando A e a leitura do mesmo relatório mudou de `200` para `403`.** A pergunta é se a aplicação consulta o direito atual ou continua usando a permissão do momento da entrada.

**Para Produto.** Quando a sessão reconhece a pessoa, pedir que entre de novo pode repetir o bloqueio. Se o motivo for o vínculo, orientar a conferência da permissão junto à empresa.

## L04 · Uma condição alterada

O teste manteve o operador A, a sessão, o aparelho, a permissão de leitura e o relatório A. A única mudança foi inativar o vínculo com a Empresa A.

| Vínculo | Corpo e status esperados | [Resposta observada](../recuperacao-pj/rodada-02.txt#L21-L28) | Motivo no servidor |
|---|---|---|---|
| Ativo | Relatório permitido | `200` · Relatorio A - Empresa A | `leitura_permitida` |
| Inativo | Recusa sem relatório | `403` · Leitura negada. | `vinculo_ausente_ou_inativo` |

O [teste](../recuperacao-pj/primeiro_teste.py#L92-L118) confere que a identidade permaneceu na sessão e restaura o vínculo ao final. Na [aplicação OIDC com sessão preparada](../login-clientes/README.md#reteste-local), outra execução também confirmou `/sessao` com `200` antes e depois. Repetir essa retirada após login pelo navegador continua pendente.

## Controle de isolamento entre empresas

No relatório B, [B recebeu o conteúdo](../recuperacao-pj/rodada-02.txt#L9-L13) e [A recebeu somente a negativa](../recuperacao-pj/rodada-02.txt#L15-L19). Ambos podiam ler relatórios. O servidor obteve a empresa pelo recurso solicitado e verificou o vínculo. O status isolado não revelaria qual regra causou a recusa.

**Para Engenharia.** A lista `LEITORES` representa a permissão de ação. A relação operador–empresa restringe o recurso e o estado do aparelho acrescenta uma condição. Se o cadastro não confirmar o vínculo, a [regra](../recuperacao-pj/primeiro_teste.py#L35-L44) nega a leitura por padrão.

**Reprodução** · [Preparar o ambiente](../recuperacao-pj/README.md#como-reproduzir) e executar `python reproduzir.py L01 L02 L03 L04` com o Python do ambiente virtual.

[Regra de leitura](../recuperacao-pj/primeiro_teste.py#L25-L47) · [Extrato L01–L04](../provas/vinculo.md) · [Engenharia](README.md) · [CIAM-001](../README.md)

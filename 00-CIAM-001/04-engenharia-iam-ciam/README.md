# Engenharia IAM/CIAM · Recuperação de acesso PJ

<a id="regras-testadas-no-flask-local"></a>

## 12 cenários automatizados no Flask local

**[Abrir a matriz dos 12 cenários](../recuperacao-pj/README.md)** · O cliente de testes do Flask prepara sessões com identidades e aparelhos fictícios. Assim, é possível alterar uma condição por vez e observar como o servidor decide, sem depender do login pelo Keycloak.

| Prova local | O que a tarefa investiga |
|---|---|
| [Autorização por empresa · L01 a L04](autorizacao-por-empresa.md) | Quem pode ler o relatório de cada empresa e o que acontece se o vínculo mudar durante a sessão? |
| [Alçada do representante · A01 a A04](alcada-na-confirmacao.md) | Quem pode confirmar um pedido se o representante perder a alçada, pertencer a outra empresa ou for substituído? |
| [Troca de aparelho · D01](troca-de-aparelho.md) | Ao trocar de celular, como verificar o acesso no novo e no antigo sem confundir as duas sessões? |
| [Verificação e uso único · V01 a V03](recuperacao-e-uso-unico.md) | O que encerra uma recuperação e como testar se a aprovação de um pedido interfere em outro? |

[Reproduzir os testes no ambiente local](../recuperacao-pj/README.md#como-reproduzir) · [Examinar a regra de leitura em Python](../recuperacao-pj/primeiro_teste.py#L25-L47) · [Consultar o registro da execução](../recuperacao-pj/rodada-02.txt)

<a id="keycloak"></a>
<a id="autenticação-e-sessão"></a>

## Quais cenários repetir com Keycloak, navegador e Flask?

No teste integrado, o operador entra pelo Keycloak e o Flask associa a identidade à sessão. O objetivo é investigar se as regras da matriz se aplicam também a essa sessão. O [fluxo OIDC em dois diagramas](arquitetura-oidc.md) mostra onde procurar a decisão de login e a de leitura.

### Quatro cenários prioritários

| Cenário | Objetivo no navegador |
|---|---|
| L01 · Operador A e relatório A | Estabelecer uma referência de sessão e leitura antes de alterar o vínculo. |
| L02 · Operador B e relatório B | Conferir o conteúdo da própria empresa para ter uma referência ao comparar as contas. |
| L03 · Operador A e relatório B | Repetir a consulta de L02 com outro operador e confrontar a resposta com o motivo no servidor. |
| L04 · Operador A após mudança de vínculo | Repetir as consultas à sessão e ao relatório A sem novo login para separar perda de sessão de perda de autorização. |

[Ver o que já foi observado no navegador em L01–L04](../login-clientes/README.md#resultados-no-navegador) · [Conferir o roteiro do próximo reteste](../login-clientes/README.md#próxima-verificação)

### Três cenários opcionais

Se houver tempo após as entregas de Produto, Dados e apresentação, a ordem de aprofundamento é a seguinte.

1. **D01 · Troca de celular.** Comparar os dois aparelhos do mesmo operador em sessões distintas. A aplicação precisa representar cada aparelho separadamente.
2. **A01 e A02 · Confirmação pelo representante.** Repetir em conjunto o caso com alçada vigente e o caso em que ela é retirada entre a abertura e a confirmação. Exige uma conta de representante e as rotas de aprovação integradas.

### Cinco cenários mantidos no Flask local

**A03 e A04** cobrem a empresa do representante e a substituição do aprovador. **V01, V02 e V03** cobrem falha de verificação, conclusão com uso único e independência dos pedidos. As sessões simuladas permitem controlar essas condições na matriz.

[CIAM-001](../README.md) · [Portfólio](../../README.md#engenharia-ciam)

# Engenharia IAM/CIAM · Como o servidor decide o acesso?

**A mesma resposta `403` pode ter causas diferentes.** Para isolar a regra, compare a ação, o recurso, a sessão e o motivo interno. As provas abaixo separam o login pelo provedor das regras exercitadas com sessões simuladas.

## Autenticação e sessão

- [Arquitetura e fluxo OIDC](arquitetura-oidc.md) · Quem redireciona o navegador, quem troca o código e onde a aplicação verifica o direito de leitura.
- [Login com Keycloak e Flask](../login-clientes/README.md) · Sessão de A e leitura da própria empresa confirmadas no navegador. L02 e L03 parciais. L04 pendente nesse ambiente.

## Regras testadas no Flask local

| Ação | Condição que muda a decisão | Prova |
|---|---|---|
| Operador lê um relatório | Empresa dona do relatório e vínculo atual do operador. | [Isolamento e perda de vínculo · L01–L04](autorizacao-por-empresa.md) |
| Representante confirma um pedido | Poder de aprovar na empresa do pedido no instante da confirmação. | [Alçada na confirmação · A01–A04](alcada-na-confirmacao.md) |
| Operador usa duas sessões | Estado de autorização do aparelho para o operador e a empresa. | [Bloqueio do celular antigo · D01](troca-de-aparelho.md) |
| Operador conclui uma recuperação | Verificação, leitura do relatório esperado e estado do pedido individual. | [Retomada e uso único · V01–V03](recuperacao-e-uso-unico.md) |

[**Matriz e reprodução dos 12 cenários**](../recuperacao-pj/README.md) · [Regra de leitura em Python](../recuperacao-pj/primeiro_teste.py#L25-L47) · [Registro das 12 execuções](../recuperacao-pj/rodada-02.txt)

O cliente de testes prepara as identidades em memória. Uma negativa esperada conta como teste aprovado. As taxas da jornada usam tentativas de clientes em uma base sintética separada.

[CIAM-001](../README.md) · [Portfólio](../../README.md)

# Matriz automatizada · Autorização e recuperação PJ

**Quais decisões do servidor precisam continuar corretas se a jornada no celular mudar?** Acompanhe uma aprovação, a troca de aparelho e a primeira leitura. Para Produto, a matriz mostra quando a interface pode orientar o operador a avançar. Para Engenharia, cada ID liga uma condição controlada à resposta e ao estado que o teste confere.

**12 de 12 cenários passaram no Flask local.** A [rodada de 15/12](rodada-01.txt) e o [reteste de 20/12/2026](rodada-02.txt) produziram os mesmos resultados. O executor prepara sessões com identidades e aparelhos fictícios. Não precisa de Keycloak. Desde 21/12, o [GitHub Actions](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/actions/workflows/matriz-ciam-001.yml) repete a rodada a cada push.

[Conferir quem pode aprovar](#aprovação-pelo-representante) · [Comparar a leitura nos dois aparelhos](#leitura-e-aparelhos) · [Verificar quando o pedido termina](#verificação-retomada-e-uso-único) · [Repetir um cenário em Python](#como-reproduzir)

<a id="decisão-de-produto"></a>

Na [jornada do protótipo](../01-produto-e-experiencia/prototipo/README.md), o operador acompanha um pedido. Os testes também cobrem outra empresa, outro representante e um segundo pedido. Uma recusa esperada pode ser um teste bem-sucedido. Esses resultados ficam fora da [taxa de recuperação dos clientes](../02-dados-e-desempenho/README.md).

<a id="onde-o-flask-decide"></a>

Os testes comparam a resposta com a regra para o ator, a ação e o recurso. Conforme o cenário, conferem o corpo da resposta, o motivo interno e o estado dos cadastros após a ação. [Decisão de leitura no servidor](primeiro_teste.py#L25-L47) · [Fluxo de autorização](../04-engenharia-iam-ciam/decisao-leitura.svg)

## Matriz de testes

Escolha a etapa afetada, compare o esperado com o observado e abra o nome do cenário para conferir a saída original e o teste em Python. O [executor dos 12 cenários](reproduzir.py#L8-L39) roda cada um em um processo separado e interrompe a rodada na primeira divergência.

### Leitura e aparelhos

[L01 a L04 · Como testar o vínculo por empresa](../04-engenharia-iam-ciam/autorizacao-por-empresa.md) · [D01 · Como comparar as duas sessões](../04-engenharia-iam-ciam/troca-de-aparelho.md)

A ação **Abrir Relatório A** exige autorização de leitura. Os dois operadores estão na lista de leitores, cada um vinculado à própria empresa. As negativas retornam apenas `Leitura negada.`. Nos cenários abaixo, o teste confere o motivo interno e verifica se a consulta preservou os cadastros.

| Simulação e evidência | Esperado | Observado |
|---|---|---|
| [Operador A abre o relatório da Empresa A · L01](../provas/vinculo.md#l01) | Permitir | `200` com o relatório A |
| [Operador B abre o relatório da Empresa B · L02](../provas/vinculo.md#l02) | Permitir | `200` com o relatório B |
| [Operador A tenta abrir o relatório da Empresa B · L03](../provas/vinculo.md#l03) | Negar por falta de vínculo com B | `403` sem relatório |
| [Operador A perde o vínculo com a empresa durante a sessão · L04](../provas/vinculo.md#l04) | Negar na próxima leitura | `200 → 403`. Operador, aparelho e recurso mantidos |
| [Operador troca de celular e testa a leitura nos dois aparelhos · D01](../provas/aparelhos.md#d01) | Permitir apenas no autorizado | Novo `403 → 200`. Antigo `200 → 403`, com o mesmo cookie antes e depois |

### Aprovação pelo representante

[A01 a A04 · Como testar a alçada na confirmação](../04-engenharia-iam-ciam/alcada-na-confirmacao.md) · [Código da regra](teste_aprovacao.py#L19-L51)

Na [tela de espera](../01-produto-e-experiencia/prototipo/README.md#espera), o operador depende da empresa. O representante atua em sessão própria. A alçada é o poder de aprovar aquela operação pela empresa do pedido. O servidor verifica vínculo e alçada tanto na abertura (`GET`) quanto na confirmação (`POST`). Nos quatro cenários, o novo aparelho permaneceu pendente e o antigo autorizado.

| Simulação e evidência | Esperado | Observado |
|---|---|---|
| [Representante confirma o pedido com alçada vigente · A01](../provas/alcada.md#a01) | Liberar a verificação | `200` ao confirmar. Pedido aguarda verificação |
| [Representante perde a alçada com o pedido aberto · A02](../provas/alcada.md#a02) | Negar ao confirmar | `200` ao abrir, `403` ao confirmar. Pedido pendente |
| [Representante de outra empresa tenta aprovar o pedido · A03](../provas/alcada.md#a03) | Ocultar o pedido e negar a ação | `403` nas duas operações. Pedido pendente |
| [Outro representante assume o pedido pendente · A04](../provas/alcada.md#a04) | Registrar quem aprovou | Primeiro `403`, segundo `200`. Autoria do segundo confirmada |

### Verificação, retomada e uso único

[V01 e V02 · Quando a recuperação termina](../04-engenharia-iam-ciam/recuperacao-e-uso-unico.md#verificacao) · [V03 · Como isolar a aprovação por pedido](../04-engenharia-iam-ciam/recuperacao-e-uso-unico.md#dois-testes-de-uso-indevido)

Depois da [tela de aprovação](../01-produto-e-experiencia/prototipo/README.md#aprovado), o operador deve verificar a identidade. O teste prepara no servidor o resultado da verificação para o pedido, operador e aparelho. A mudança de aparelho ocorre após verificação favorável. O pedido passa a `aguardando_retomada` e só fica `consumido` quando a sessão correspondente recebe o relatório esperado.

| Simulação e evidência | Esperado | Observado |
|---|---|---|
| [Verificação de identidade falha após a aprovação · V01](../provas/retomada.md#v01) | Preservar os aparelhos e aguardar verificação | Verificação `403`. Novo `403`, antigo `200` |
| [Operador abre o relatório e tenta reutilizar o pedido · V02](../provas/retomada.md#v02) | Trocar os estados e concluir uma vez | Novo `200`, antigo `403`. Repetição `409` sem alterar aparelhos nem horário de conclusão |
| [Operador tenta verificar um segundo pedido sem nova aprovação · V03](../provas/retomada.md#v03) | Exigir aprovação própria da REC-002 | `409` antes e `200` após a própria aprovação. [Comparar os pedidos](#por-que-comparar-dois-pedidos-em-python) |

<a id="por-que-comparar-dois-pedidos-em-python"></a>

**V03 · por que comparar dois pedidos?** O teste mantém a sessão e a verificação favorável da REC-002. Antes da própria aprovação, ela recebe `409` na verificação e `403` na leitura. Depois, ambas retornam `200`. A REC-001 segue aprovada e seu aparelho continua pendente. [Conferir os estados em Python](teste_aprovacao_por_pedido.py#L42-L71).

## Como reproduzir

Usei Python 3.12.16 e Flask 3.1.3, versão fixada em [requirements.txt](requirements.txt). Baixe o repositório e abra o terminal em `00-CIAM-001/recuperacao-pj`. O [executor](reproduzir.py) usa o cliente de testes do Flask em processos isolados. Dispensa navegador, servidor em execução, conta e credenciais.

**Windows · PowerShell**

```powershell
py -3.12 -m venv .venv
& '.\.venv\Scripts\python.exe' -m pip install -r requirements.txt
& '.\.venv\Scripts\python.exe' reproduzir.py
```

**Linux ou macOS**

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python reproduzir.py
```

A última linha esperada é `12/12 cenarios passaram.` O [workflow do GitHub Actions](../../.github/workflows/matriz-ciam-001.yml) roda os mesmos comandos no Linux com Python 3.12 e falha se essa linha mudar. Para executar apenas um cenário ou assunto, acrescente os IDs ao último comando. Por exemplo, use `reproduzir.py A02` para repetir a perda de alçada com o mesmo interpretador.

<a id="codigo-completo"></a>

### Código e resultados por assunto

| IDs | Código da simulação | Registro do grupo |
|---|---|---|
| `L01 L02 L03 L04` | [Leitura por empresa](primeiro_teste.py#L61-L89) e [vínculo inativo](primeiro_teste.py#L92-L118) | [Quatro testes de leitura](../provas/vinculo.md) |
| `D01` | [Duas sessões e troca de aparelho](primeiro_teste.py#L128-L166) | [Antes e depois nos dois celulares](../provas/aparelhos.md) |
| `A01 A02 A03 A04` | [Confirmação pelo representante](teste_aprovacao.py#L59-L135) | [Alçada, empresa e autoria](../provas/alcada.md) |
| `V01 V02` | [Verificação e consumo do pedido](teste_verificacao.py#L62-L129) | [Falha, sucesso e repetição](rodada-02.txt#L87-L106) |
| `V03` | [Dois pedidos do mesmo operador](teste_aprovacao_por_pedido.py#L35-L72) | [Aprovação própria](rodada-02.txt#L108-L113) |

[Arquivos da simulação](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/tree/main/00-CIAM-001/recuperacao-pj) · [Executor completo](reproduzir.py) · [Saída dos 12 cenários](rodada-02.txt)

**Alcance da prova.** Os pedidos começam em memória. A troca planejada foi testada em sequência, sem concorrência ou persistência transacional. A simulação não comprova identidade real, posse criptográfica do aparelho, revogação emergencial, expiração ou cancelamento.

[Investigar outras causas da recusa](../04-engenharia-iam-ciam/README.md) · [Voltar à jornada PJ](../README.md) · [Voltar ao portfólio](../../README.md#recuperacao-pj)

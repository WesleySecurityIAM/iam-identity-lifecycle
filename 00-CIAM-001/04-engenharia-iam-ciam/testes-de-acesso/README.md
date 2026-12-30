# As regras respondem como previsto em cada caso?

[Base técnica](../../../README.md#autorizacao-e-dispositivos) · **Autorização e gestão de dispositivos**

**Sim, nos 12 cenários em Python e Flask.** Cada um muda uma condição por vez e compara a previsão com a resposta, o motivo interno e o estado final do pedido. A [rodada de 15/12](rodada-01.txt) e o [reteste de 20/12/2026](rodada-02.txt) deram os mesmos resultados.

[![Matriz CIAM-001 · 12 cenários](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/actions/workflows/matriz-ciam-001.yml/badge.svg?branch=main)](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/actions/workflows/matriz-ciam-001.yml)

Desde 21/12, o GitHub Actions repete os 12 a cada push. Se uma mudança quebrar uma regra de acesso, a rodada falha. As sessões, as identidades e os aparelhos são simulados, sem Keycloak.

<a id="decisão-de-produto"></a>
<a id="onde-o-flask-decide"></a>

**Uma recusa esperada é um teste que passou.** Por isso esses resultados ficam fora da [taxa de recuperação dos clientes](../../02-dados-e-desempenho/README.md).

## Matriz de testes

O nome de cada cenário leva à saída original e ao teste. O [executor](reproduzir.py#L8-L39) roda cada um em um processo separado e para na primeira divergência.

### Leitura e aparelhos

Os dois operadores podem ler relatórios, cada um vinculado à própria empresa. As negativas retornam apenas `Leitura negada.`, e o teste confere o motivo interno. Explicação da [regra por empresa](../autorizacao-por-empresa.md) e da [troca de aparelho](../troca-de-aparelho.md).

| Simulação e evidência | Esperado | Observado |
|---|---|---|
| [Operador A abre o relatório da Empresa A · L01](../registros-dos-testes/vinculo.md#l01) | Permitir | `200` com o relatório A |
| [Operador B abre o relatório da Empresa B · L02](../registros-dos-testes/vinculo.md#l02) | Permitir | `200` com o relatório B |
| [Operador A tenta abrir o relatório da Empresa B · L03](../registros-dos-testes/vinculo.md#l03) | Negar por falta de vínculo com B | `403` sem relatório |
| [Operador A perde o vínculo com a empresa durante a sessão · L04](../registros-dos-testes/vinculo.md#l04) | Negar na próxima leitura | `200 → 403`. Operador, aparelho e recurso mantidos |
| [Operador troca de celular e testa a leitura nos dois aparelhos · D01](../registros-dos-testes/aparelhos.md#d01) | Permitir apenas no autorizado | Novo `403 → 200`. Antigo `200 → 403`, com o mesmo cookie antes e depois |

### Aprovação pelo representante

A alçada é o poder de aprovar aquela operação pela empresa do pedido. O servidor confere vínculo e alçada ao abrir (`GET`) e ao confirmar (`POST`). Nos quatro cenários, o celular novo permaneceu pendente e o antigo, autorizado. Explicação da [alçada na confirmação](../alcada-na-confirmacao.md) e [código da regra](teste_aprovacao.py#L19-L51).

| Simulação e evidência | Esperado | Observado |
|---|---|---|
| [Representante confirma o pedido com alçada vigente · A01](../registros-dos-testes/alcada.md#a01) | Liberar a verificação | `200` ao confirmar. Pedido aguarda verificação |
| [Representante perde a alçada com o pedido aberto · A02](../registros-dos-testes/alcada.md#a02) | Negar ao confirmar | `200` ao abrir, `403` ao confirmar. Pedido pendente |
| [Representante de outra empresa tenta aprovar o pedido · A03](../registros-dos-testes/alcada.md#a03) | Ocultar o pedido e negar a ação | `403` nas duas operações. Pedido pendente |
| [Outro representante assume o pedido pendente · A04](../registros-dos-testes/alcada.md#a04) | Registrar quem aprovou | Primeiro `403`, segundo `200`. Autoria do segundo confirmada |

### Verificação, retomada e uso único

O resultado da verificação é preparado no servidor para aquele pedido, operador e aparelho. A troca só acontece se ela passar. O pedido fica `aguardando_retomada` e só vira `consumido` quando a sessão certa recebe o relatório. Explicação de [quando o pedido termina](../recuperacao-e-uso-unico.md).

| Simulação e evidência | Esperado | Observado |
|---|---|---|
| [Verificação de identidade falha após a aprovação · V01](../registros-dos-testes/retomada.md#v01) | Preservar os aparelhos e aguardar verificação | Verificação `403`. Novo `403`, antigo `200` |
| [Operador abre o relatório e tenta reutilizar o pedido · V02](../registros-dos-testes/retomada.md#v02) | Trocar os estados e concluir uma vez | Novo `200`, antigo `403`. Repetição `409` sem alterar aparelhos nem horário de conclusão |
| [Operador tenta verificar um segundo pedido sem nova aprovação · V03](../registros-dos-testes/retomada.md#v03) | Exigir aprovação própria da REC-002 | `409` antes e `200` após a própria aprovação. [Comparar os pedidos](#por-que-comparar-dois-pedidos-em-python) |

<a id="por-que-comparar-dois-pedidos-em-python"></a>

**V03 · por que comparar dois pedidos?** O teste mantém a sessão e a verificação favorável da REC-002. Antes da própria aprovação, ela recebe `409` na verificação e `403` na leitura. Depois, ambas retornam `200`. A REC-001 segue aprovada e seu aparelho continua pendente. [Conferir os estados em Python](teste_aprovacao_por_pedido.py#L42-L71).

## Como reproduzir

Usei Python 3.12.16 e Flask 3.1.3, versão fixada em [requirements.txt](requirements.txt). Baixe o repositório e abra o terminal em `00-CIAM-001/04-engenharia-iam-ciam/testes-de-acesso`. O [executor](reproduzir.py) usa o cliente de testes do Flask em processos isolados. Dispensa navegador, servidor em execução, conta e credenciais.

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

A última linha esperada é `12/12 cenarios passaram.` O [workflow do GitHub Actions](../../../.github/workflows/matriz-ciam-001.yml) roda os mesmos comandos no Linux com Python 3.12 e falha se essa linha mudar. Para executar apenas um cenário ou assunto, acrescente os IDs ao último comando. Por exemplo, use `reproduzir.py A02` para repetir a perda de alçada com o mesmo interpretador.

<a id="codigo-completo"></a>

### Código e resultados por assunto

| IDs | Código da simulação | Registro do grupo |
|---|---|---|
| `L01 L02 L03 L04` | [Leitura por empresa](primeiro_teste.py#L61-L89) e [vínculo inativo](primeiro_teste.py#L92-L118) | [Quatro testes de leitura](../registros-dos-testes/vinculo.md) |
| `D01` | [Duas sessões e troca de aparelho](primeiro_teste.py#L128-L166) | [Antes e depois nos dois celulares](../registros-dos-testes/aparelhos.md) |
| `A01 A02 A03 A04` | [Confirmação pelo representante](teste_aprovacao.py#L59-L135) | [Alçada, empresa e autoria](../registros-dos-testes/alcada.md) |
| `V01 V02` | [Verificação e consumo do pedido](teste_verificacao.py#L62-L129) | [Falha, sucesso e repetição](rodada-02.txt#L87-L106) |
| `V03` | [Dois pedidos do mesmo operador](teste_aprovacao_por_pedido.py#L35-L72) | [Aprovação própria](rodada-02.txt#L108-L113) |

**Limite.** Os pedidos ficam em memória, e a troca foi testada em sequência, sem concorrência nem banco de dados. A simulação não comprova identidade real, posse criptográfica do aparelho, revogação emergencial, expiração ou cancelamento.

**Continue:** [onde procurar uma recusa](../README.md) · [saída completa dos 12 cenários](rodada-02.txt) · [voltar ao portfólio](../../../README.md#engenharia-ciam)

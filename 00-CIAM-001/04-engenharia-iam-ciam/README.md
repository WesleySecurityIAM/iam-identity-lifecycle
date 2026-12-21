# Engenharia IAM/CIAM · Recuperação de acesso PJ

<a id="regras-testadas-no-flask-local"></a>

## 12 cenários automatizados no Flask local

**[Abrir a matriz dos 12 cenários](../recuperacao-pj/README.md)** · O cliente de testes do Flask prepara sessões com identidades e aparelhos fictícios. Cada prova liga a decisão do servidor ao trecho de código, à resposta e ao estado do pedido ou do cadastro.

| Prova local | O que a tarefa investiga |
|---|---|
| [Autorização por empresa · L01 a L04](autorizacao-por-empresa.md) | Quem pode ler o relatório de cada empresa e o que acontece se o vínculo mudar durante a sessão? |
| [Alçada do representante · A01 a A04](alcada-na-confirmacao.md) | Quem pode confirmar um pedido se o representante perder a alçada, pertencer a outra empresa ou for substituído? |
| [Troca de aparelho · D01](troca-de-aparelho.md) | Ao trocar de celular, como verificar o acesso no novo e no antigo sem confundir as duas sessões? |
| [Verificação e uso único · V01 a V03](recuperacao-e-uso-unico.md) | O que encerra uma recuperação e como testar se a aprovação de um pedido interfere em outro? |

[Reproduzir no ambiente local](../recuperacao-pj/README.md#como-reproduzir) · [Código e registro de cada grupo](../recuperacao-pj/README.md#codigo-completo) · [Saída integral](../recuperacao-pj/rodada-02.txt)

## Como localizar uma recusa

- **O operador não consegue entrar.** Conferir se há [identidade na sessão após o retorno do Keycloak](../login-clientes/README.md#resultados-no-navegador). A matriz local começa com a sessão preparada.
- **Entrou e recebeu `403` ao abrir o relatório.** Verificar a [ordem das condições na rota](../recuperacao-pj/primeiro_teste.py#L25-L47). Vínculo e aparelho podem gerar a mesma mensagem. Comparar o motivo interno sem expor o relatório.
- **A empresa aprovou e o relatório continua fechado.** Localizar o pedido, verificar o [estado dos dois aparelhos e a primeira leitura](recuperacao-e-uso-unico.md#verificacao). Se não há evento, [conferir a coleta](../02-dados-e-desempenho/aprovacoes-sem-retomada.md) antes de atribuir a falha a uma regra.

<a id="keycloak"></a>
<a id="autenticação-e-sessão"></a>

## Do protótipo ao teste com Keycloak no navegador

O protótipo simula a jornada sem conexão com o servidor. Nos testes integrados, o operador entra pelo Keycloak e o Flask avalia a leitura na sessão criada pelo login. As telas ajudam a definir **o que testar**. A resposta do servidor mostra **o que aconteceu**.

[Fluxo OIDC e decisão de leitura](arquitetura-oidc.md) · [Evidências no navegador](../login-clientes/README.md#resultados-no-navegador) · [Roteiro de reteste](../login-clientes/README.md#próxima-verificação)

### Prioridade · O operador tenta abrir o relatório

Na [etapa final do protótipo](../01-produto-e-experiencia/prototipo/README.md#desfechos), o operador tenta abrir o Relatório A. Para testar o isolamento, o laboratório acrescenta uma segunda empresa e outro operador.

<a id="propria-empresa"></a>

**Abrir o relatório da própria empresa**

- **Operador A abre o relatório da Empresa A · L01.** Confirmar a identidade da sessão e conferir o conteúdo da Empresa A. [Leitura confirmada no navegador](../login-clientes/README.md#extrato-sanitizado-do-login-e-de-l01).
- **Operador B abre o relatório da Empresa B · L02.** Registrar o conteúdo autorizado que servirá de referência para o teste seguinte. O status foi anotado. Falta preservar o corpo da resposta.

<a id="outra-empresa"></a>

**Operador A tenta abrir o relatório da Empresa B · L03**

Manter o recurso de L02 e mudar a conta. Conferir se a resposta omite os dados de B e qual regra impediu a leitura. O status foi anotado. Faltam o corpo sanitizado e o motivo interno. [Comparar as leituras no Flask local](autorizacao-por-empresa.md#codigo).

<a id="perda-de-vinculo"></a>

**Operador A perde o vínculo com a empresa durante a sessão · L04**

Repetir a leitura de L01 sem novo login. Conferir a sessão antes e depois de retirar o vínculo para distinguir perda de identidade de perda de autorização. [Teste local concluído](autorizacao-por-empresa.md#vinculo) e [reteste no navegador pendente](../login-clientes/README.md#próxima-verificação). Esse cenário investiga uma possível causa da tela de leitura negada, sem reproduzir a recuperação inteira.

### Opcionais · Após Produto, Dados e apresentação

<a id="dois-celulares"></a>

**1. Operador troca de celular e testa a leitura nos dois aparelhos · D01**

Após a verificação, a tela informa que o aparelho anterior foi desativado. Tentar abrir o mesmo relatório no novo celular e na sessão antiga. A integração precisa distinguir os dois aparelhos. [Simulação local e código de D01](troca-de-aparelho.md).

<a id="confirmacao"></a>

**2. Confirmar a liberação enquanto o operador aguarda no celular · A01 e A02**

O protótipo [simula a liberação externa](../01-produto-e-experiencia/prototipo/README.md#espera). Para testar os dois casos no navegador, a aplicação precisa de uma conta de representante e das rotas de aprovação integradas.

- **Representante confirma o pedido com alçada vigente · A01.** Conferir a passagem da espera para a verificação, com o novo aparelho ainda pendente.
- **Representante perde a alçada com o pedido aberto · A02.** Repetir a confirmação e verificar se o pedido continua pendente, sem aprovador.

[Comparar as duas confirmações no Flask local](alcada-na-confirmacao.md#codigo).

<a id="apenas-local"></a>

### Cinco cenários mantidos no Flask local

- [Representante de outra empresa tenta aprovar o pedido · A03](../provas/alcada.md#a03).
- [Outro representante assume o pedido pendente · A04](../provas/alcada.md#a04).
- [Verificação de identidade falha após a aprovação · V01](../provas/retomada.md#v01).
- [Operador abre o relatório e tenta reutilizar o pedido · V02](../provas/retomada.md#v02).
- [Operador tenta verificar um segundo pedido sem nova aprovação · V03](../provas/retomada.md#v03).

[Investigações de IAM corporativo](../../evidencias/investigacao-iam.md) · [CIAM-001](../README.md) · [Portfólio](../../README.md#engenharia-ciam)

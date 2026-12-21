# Engenharia IAM/CIAM · Recuperação de acesso PJ

**O operador não consegue abrir o relatório. Que evidência muda a orientação que ele deve receber?** Investigue se ele entrou, se o pedido foi aprovado por quem podia aprovar e se a permissão vale para aquele aparelho e empresa. Isso ajuda a evitar pedir outro login quando a dúvida é sobre autorização.

Use a [comparação das etapas da jornada](../README.md) para entender o impacto no cliente. Para auditar uma decisão específica, [escolha o extrato pelo que estava sendo testado](../provas/README.md).

<a id="regras-testadas-no-flask-local"></a>

## 12 cenários automatizados no Flask local

O cliente de testes prepara sessões e aparelhos fictícios. A [matriz de testes](../recuperacao-pj/README.md) mostra a regra, o resultado e o estado final de cada pedido. Para verificar a reprodução, [execute os casos em Python](../recuperacao-pj/README.md#como-reproduzir) e compare a saída com o [registro integral do reteste](../recuperacao-pj/rodada-02.txt).

**Duas causas para investigar.** Compare a [retirada do vínculo empresarial em L04](autorizacao-por-empresa.md) com a [troca do aparelho autorizado em D01](troca-de-aparelho.md). Em cada prova, confira o motivo interno e o corpo da resposta para identificar qual regra determinou a recusa.

## Como localizar uma recusa

- **O operador não consegue entrar.** Conferir se há [identidade na sessão após o retorno do Keycloak](../login-clientes/README.md#resultados-no-navegador). A matriz local começa com a sessão preparada.
- **Entrou e recebeu `403` ao abrir o relatório.** Verificar a [ordem das condições na rota](../recuperacao-pj/primeiro_teste.py#L25-L47). Vínculo e aparelho podem gerar a mesma mensagem. Comparar o motivo interno sem expor o relatório.
- **A empresa aprovou e o relatório continua fechado.** Localizar o pedido, verificar o [estado dos dois aparelhos e a primeira leitura](recuperacao-e-uso-unico.md#verificacao). Se não há evento, [conferir a coleta](../02-dados-e-desempenho/aprovacoes-sem-retomada.md) antes de atribuir a falha a uma regra.

<a id="keycloak"></a>
<a id="autenticação-e-sessão"></a>

## Do protótipo ao teste com Keycloak no navegador

O protótipo simula a jornada sem conexão com o servidor. Nos testes integrados, o operador entra pelo Keycloak e o Flask avalia a leitura na sessão criada pelo login. As telas ajudam a definir **o que testar**. A resposta do servidor mostra **o que aconteceu**.

Nos [diagramas do fluxo OIDC](arquitetura-oidc.md), localize quem confirma a identidade e quem decide a leitura. Compare com as [evidências do navegador](../login-clientes/README.md) para identificar o que o login já demonstrou. O [roteiro de reteste](../login-clientes/README.md#próxima-verificação) indica o que falta registrar para atribuir uma recusa ao vínculo.

**Como ler a cobertura.** Dos 12 cenários, quatro compõem a verificação prioritária com login OIDC. L01 já tem evidência. Restam três verificações prioritárias (L02 a L04) e até três extensões (D01, A01 e A02). Cinco cenários permanecem na simulação. Cada execução vale apenas para o ambiente em que ocorreu.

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

Confirmar a leitura de L01, retirar só o vínculo, repetir a leitura e restaurar a condição inicial. Conferir a sessão, a resposta e a decisão do servidor nas três etapas. Um novo login torna a comparação inconclusiva. [Teste local concluído](autorizacao-por-empresa.md#vinculo) e [reteste no navegador pendente](../login-clientes/README.md#próxima-verificação). Esse cenário investiga uma possível causa da tela de leitura negada, sem reproduzir a recuperação inteira.

### Extensões que dependem da integração

<a id="dois-celulares"></a>

**1. Operador troca de celular e testa a leitura nos dois aparelhos · D01**

Após a verificação, a tela informa que o aparelho anterior foi desativado. Tentar abrir o mesmo relatório no novo celular e na sessão antiga. O fluxo OIDC atual associa um aparelho conhecido a cada operador. Para comparar dois aparelhos do mesmo operador, a aplicação precisa distingui-los em sessões independentes. [Simulação local e código de D01](troca-de-aparelho.md).

<a id="confirmacao"></a>

**2. Confirmar a liberação enquanto o operador aguarda no celular · A01 e A02**

O protótipo [simula a liberação externa](../01-produto-e-experiencia/prototipo/README.md#espera). Para testar os dois casos no navegador, a aplicação precisa de uma conta de representante e das rotas de aprovação integradas. Usar um pedido novo em cada teste e manter A01 como controle positivo de A02.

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

[Investigações de IAM corporativo](../../evidencias/investigacao-iam.md) · [Voltar à jornada PJ](../README.md) · [Voltar ao portfólio](../../README.md#engenharia-ciam)

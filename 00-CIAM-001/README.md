# CIAM-001 · Do pedido à primeira leitura no celular novo

> “A empresa já aprovou meu pedido. Por que ainda não consigo abrir o relatório?”

**Este laboratório segue um operador que trocou de celular, do pedido até o relatório da empresa abrir de novo.** No caminho, um representante da empresa aprova, o operador confirma a identidade, e o servidor decide se aquele celular pode ler. Cada pasta responde a uma parte da história.

| Pasta e pergunta | O que pratico |
|---|---|
| **[Produto e experiência](01-produto-e-experiencia/README.md)**<br>A pessoa sabe o que fazer em cada etapa? | Jornada digital, hipótese e critérios de aceite<br>`Planejado` Teste com pessoas |
| **[Dados e desempenho](02-dados-e-desempenho/README.md)**<br>Onde o pedido parou, e quantos terminam no prazo? | Investigação e indicadores<br>`Planejado` Relatos de clientes, Excel e SQL |
| **[Comunicação executiva](03-comunicacao-executiva/README.md)**<br>O que mudar primeiro? | Recomendação para a liderança<br>`Planejado` PowerPoint |
| **[Engenharia IAM/CIAM](04-engenharia-iam-ciam/README.md)**<br>Quem está entrando, o que pode ler e em qual celular? | Autenticação, autorização e gestão de dispositivos, com [login pelo Keycloak](04-engenharia-iam-ciam/login-keycloak/README.md) e [12 cenários simulados](04-engenharia-iam-ciam/testes-de-acesso/README.md) |

As telas, os eventos e os testes de acesso são exercícios separados, com pessoas, empresas e dados fictícios. Um não comprova o outro. `Planejado` marca o que ainda não entreguei.

<a id="produto--qual-problema-investigar-primeiro"></a>
<a id="problema-e-hipótese"></a>
<a id="1-o-operador-pede-ajuda-no-celular-novo"></a>

## Evoluir a jornada · De quem é a vez em cada momento

Esta tabela liga a tela à regra e ao teste. É por ela que uma mudança de texto encontra o controle que não pode regredir.

| Momento | De quem é a vez | O que a tela diz | O que o servidor confere | Testes |
|---|---|---|---|---|
| **Espera** | Representante | [Quem aprova e onde](01-produto-e-experiencia/prototipo/README.md#espera) | [A alçada na hora de confirmar](04-engenharia-iam-ciam/alcada-na-confirmacao.md) | [4 testes](04-engenharia-iam-ciam/testes-de-acesso/README.md#quem-aprova) |
| **Aprovado** | Operador | [Que falta confirmar a identidade](01-produto-e-experiencia/prototipo/README.md#aprovado) | [A verificação daquele pedido](04-engenharia-iam-ciam/recuperacao-e-uso-unico.md#verificacao) | [2 testes](04-engenharia-iam-ciam/testes-de-acesso/README.md#fim-do-pedido) |
| **Leitura** | Operador | [Um de três desfechos](01-produto-e-experiencia/prototipo/README.md#desfechos) | [O vínculo com a empresa](04-engenharia-iam-ciam/autorizacao-por-empresa.md) e [o aparelho](04-engenharia-iam-ciam/troca-de-aparelho.md) | [5 testes](04-engenharia-iam-ciam/testes-de-acesso/README.md#qual-celular) |
| **Recuperado** | Ninguém | Que o relatório abriu no celular novo | [Que o pedido não vale outra vez](04-engenharia-iam-ciam/recuperacao-e-uso-unico.md#codigo) | [1 teste](04-engenharia-iam-ciam/testes-de-acesso/README.md#fim-do-pedido) |

## Investigar · Onde o pedido parou

**O mesmo relato pode esconder situações diferentes, e cada uma pede uma ação.** Antes de mudar a tela ou pedir outro login, eu descobriria qual delas aconteceu.

<a id="dispositivos-pj"></a>
<a id="2-a-empresa-aprova-e-o-operador-volta-ao-celular"></a>
<a id="3-o-relatório-ainda-não-abriu"></a>

| O que o registro mostra | Onde aparece no laboratório | O que eu faria |
|---|---|---|
| **A verificação falhou.** | [REC-A](02-dados-e-desempenho/aprovacoes-sem-retomada.md), no registro de eventos. | Ver o motivo com a equipe de identidade e conferir se a orientação para tentar de novo está clara. |
| **Nada depois da aprovação.** | [REC-C](02-dados-e-desempenho/aprovacoes-sem-retomada.md), em que a aprovação é o último evento. | Comparar o servidor com a coleta, pelo mesmo pedido, antes de mexer na tela. |
| **A leitura foi recusada.** | [Vínculo retirado](04-engenharia-iam-ciam/autorizacao-por-empresa.md#vinculo) e [aparelho antigo](04-engenharia-iam-ciam/troca-de-aparelho.md), no Flask local. | Olhar o motivo registrado no servidor. Um novo login não devolve a permissão. |

Nenhum teste deste laboratório identifica a causa do REC-C.

<a id="indicadores-da-jornada"></a>

## Acompanhar indicadores · Quantos recuperaram o acesso

Defini [duas taxas](02-dados-e-desempenho/README.md). O login mede a entrada. A recuperação mede a primeira leitura no prazo, depois da aprovação e da verificação.

Na [contagem manual](02-dados-e-desempenho/aprovacoes-sem-retomada.md#calculo), três dos quatro pedidos completaram os 15 minutos, e **um dos três registrou a retomada**. A amostra só tem recuperações, então ainda não há taxa de login.

O próximo passo é comparar dois períodos fictícios: no [Excel, para localizar a diferença por aparelho](02-dados-e-desempenho/README.md#excel), e no [SQL, para conferir se as duas ferramentas contam os mesmos pedidos](02-dados-e-desempenho/README.md#sql). Mesmo que os totais concordem, um evento perdido na coleta continua faltando nos dois.

<a id="próximos-testes-da-jornada-pj"></a>
<a id="discovery-e-delivery"></a>

## Discovery e delivery · Da observação à mudança

- **Observar.** No [teste com pessoas](01-produto-e-experiencia/prototipo/README.md#teste), ver a primeira ação sem ajuda e perguntar quando a pessoa considera que o acesso voltou.
- **Escolher.** Se ela insistir durante a espera, avaliar a [sugestão de texto da IA](01-produto-e-experiencia/avaliacao-da-ia.md). Se parar depois da aprovação, o próximo teste é a mensagem que chama de volta para a verificação.
- **Entregar.** A [história com critérios de aceite](01-produto-e-experiencia/hipotese-e-reteste.md#proposta-para-o-backlog) separa o que a tela mostra do que o servidor permite.
- **Decidir.** O [roteiro de três slides](03-comunicacao-executiva/README.md) leva a escolha à liderança.

O teste com pessoas e a apresentação ainda estão planejados. O caso é um exercício individual de como eu levaria a decisão a Produto e Engenharia.

<a id="acompanhar-melhoria"></a>
<a id="6-como-eu-saberia-se-a-mudança-ajudou"></a>

### Como saber se a mudança ajudou?

**Com três sinais juntos: a pessoa entendeu, o acesso voltou no prazo e nenhuma regra de acesso regrediu.** Se só o segundo melhorar, a causa pode ser outra.

| O que acompanhar | Como decidir |
|---|---|
| **Compreensão.** No [reteste da tela](01-produto-e-experiencia/prototipo/README.md#teste), a pessoa inicia a verificação sem ajuda e reconhece quando o acesso voltou? | Se ainda parar na aprovação, rever a instrução. Se tentar abrir o relatório e receber uma recusa, investigar a autorização. |
| **Resultado para o cliente.** A [recuperação no prazo](02-dados-e-desempenho/README.md) melhorou em períodos comparáveis, com o mesmo tipo de aparelho? | Conferir os pedidos e a cobertura dos eventos. Se os dois períodos serviram para descobrir o problema, medir de novo depois da mudança. |
| **Proteção da empresa.** Nos [testes de alçada](04-engenharia-iam-ciam/alcada-na-confirmacao.md#codigo) e nos [dois aparelhos](04-engenharia-iam-ciam/recuperacao-e-uso-unico.md#verificacao), só quem tem alçada aprova e o celular novo segue bloqueado se a verificação falhar? | Se a mudança permitir uma aprovação indevida ou bloquear uma leitura legítima, interromper, corrigir e testar de novo. |

Uma diferença entre dois períodos fictícios exercita essa decisão. Ela não prova que a mensagem causou a melhora para clientes reais.

<a id="engenharia--qual-regra-protege-cada-etapa"></a>
<a id="critérios-de-aceite-e-provas"></a>
<a id="4-como-conferir-o-que-foi-provado"></a>

## O que está provado e o que continua em aberto

| Evidência | O que ela permite concluir | O que continua em aberto |
|---|---|---|
| [Telas e 30 percursos automatizados](01-produto-e-experiencia/prototipo/README.md#validacao-tecnica) | Os botões e desfechos seguem o fluxo previsto nas larguras testadas. | Uma pessoa entende o que fazer sem ajuda? |
| [Sete testes com login no navegador](04-engenharia-iam-ciam/login-keycloak/README.md#resultados-no-navegador) | O operador A e o operador B abriram o relatório da própria empresa, e o servidor recusou quem não tinha vínculo. | As mensagens de recusa ficam claras para outras pessoas? |
| [12 cenários em Python, com sessões e celulares simulados](04-engenharia-iam-ciam/testes-de-acesso/README.md) | As regras locais deram as respostas esperadas, e qualquer pessoa pode repetir. | A recuperação inteira funciona com o provedor de identidade e o celular conectados? |

Para conferir a saída original de um teste, use os [extratos por etapa](04-engenharia-iam-ciam/registros-dos-testes/README.md).

<a id="próximas-verificações"></a>
<a id="roteiro-das-provas"></a>
<a id="5-qual-evidência-falta-para-escolher-a-próxima-melhoria"></a>

### Próxima verificação de Engenharia

A leitura por empresa já foi testada com o login pelo Keycloak. Seria a vez de levar para esse login o que hoje só existe na simulação: os [dois celulares do mesmo operador](04-engenharia-iam-ciam/README.md#dois-celulares) e a [aprovação do representante](04-engenharia-iam-ciam/README.md#confirmacao). Os dois dependem de ajustes na aplicação.

<a id="referências-públicas-e-escolhas-do-laboratório"></a>

**Fora da demonstração.** Tela completa do representante, expiração e cancelamento do pedido. A [origem do cenário](01-produto-e-experiencia/README.md#referencias) separa as referências públicas das escolhas do laboratório.

[Voltar ao portfólio](../README.md#recuperacao-pj)

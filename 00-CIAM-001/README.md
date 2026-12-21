# CIAM-001 · Recuperação de acesso PJ após troca de celular

**Um operador precisa abrir um relatório no celular novo.** A empresa diz que já aprovou o pedido. Antes de sugerir outra tentativa, quero saber até onde o operador chegou e se a aplicação pode entregar aquele relatório.

Neste laboratório com dados fictícios, as telas, os eventos e os testes de acesso são exercícios independentes. As telas mostram o que o cliente pode fazer. Os eventos ajudam a medir a jornada. Os testes verificam o que o servidor permite.

<a id="produto--qual-problema-investigar-primeiro"></a>
<a id="problema-e-hipótese"></a>
<a id="1-o-operador-pede-ajuda-no-celular-novo"></a>

## 1. Evoluir a jornada no celular · Quem precisa agir agora?

Reconstruí [o caminho entre o celular e o computador](01-produto-e-experiencia/README.md). O mesmo botão, “Continuar recuperação”, pode sugerir ações diferentes conforme o estado do pedido. Enquanto a empresa decide, o operador só pode consultar o andamento. Assim que o representante aprova, o operador já pode iniciar a verificação.

| Momento da jornada | O que a tela precisa explicar | O que a aplicação precisa conferir |
|---|---|---|
| O pedido está em análise. | Compare [as duas orientações de espera](01-produto-e-experiencia/prototipo/README.md#espera). Fica claro quem pode liberar o pedido e onde? | [A permissão do representante no momento da confirmação](04-engenharia-iam-ciam/alcada-na-confirmacao.md) determina se ele ainda pode aprovar. |
| A empresa aprovou. | Na [tela de aprovação](01-produto-e-experiencia/prototipo/README.md#aprovado), a ação volta para o operador. O que falta fazer? | [Os estados dos dois celulares](04-engenharia-iam-ciam/recuperacao-e-uso-unico.md#verificacao) mostram o que muda se a verificação falhar ou passar. |
| O operador quer voltar ao trabalho. | Percorra [os três desfechos](01-produto-e-experiencia/prototipo/README.md#desfechos) para comparar o que fazer quando a verificação falha, a leitura é negada ou o relatório abre. | [A primeira leitura e a tentativa de reutilizar o pedido](04-engenharia-iam-ciam/recuperacao-e-uso-unico.md) permitem conferir quando a recuperação termina. |

<a id="dispositivos-pj"></a>
<a id="2-a-empresa-aprova-e-o-operador-volta-ao-celular"></a>
<a id="3-o-relatório-ainda-não-abriu"></a>

## 2. Investigar problemas e oportunidades · A empresa aprovou. Por que o relatório não abriu?

O relato do operador pode corresponder a situações diferentes. Segui [os horários de quatro pedidos fictícios](02-dados-e-desempenho/aprovacoes-sem-retomada.md) e encontrei dois que receberam aprovação sem registrar a leitura no prazo.

- **REC-A · A verificação falhou.** Eu investigaria o motivo da falha e se a orientação para tentar de novo é compreensível.
- **REC-C · O último evento foi a aprovação.** Eu começaria por este pedido. Se o servidor registrou a leitura e a coleta a perdeu, a correção é na medição. Sem essa comparação, a causa continua aberta.

**E se houve uma recusa de leitura?** Essa hipótese foi testada à parte. Segui o [fluxo de autenticação pelo Keycloak](04-engenharia-iam-ciam/arquitetura-oidc.md) para localizar onde o Flask identifica o operador. Em um teste local do Flask com sessão simulada, [retirei apenas o vínculo com a empresa](04-engenharia-iam-ciam/autorizacao-por-empresa.md#vinculo). A sessão continuou identificando A, mas a resposta passou de `200` para `403`, sem expor o relatório.

O [teste com as sessões dos dois celulares](04-engenharia-iam-ciam/troca-de-aparelho.md) também produziu uma recusa quando o aparelho antigo perdeu a autorização. Para orientar o cliente, eu conferiria o motivo registrado pelo servidor antes de recomendar outro login. Esses testes ilustram causas possíveis e não identificam a causa do REC-C.

<a id="indicadores-da-jornada"></a>

## 3. Acompanhar indicadores e desempenho · O operador voltou a trabalhar?

Defini [duas taxas de conclusão](02-dados-e-desempenho/README.md). O login acompanha a entrada. A recuperação exige aprovação, verificação e primeira leitura autorizada no novo aparelho dentro do prazo.

**O que consegui medir.** Na [contagem manual](02-dados-e-desempenho/aprovacoes-sem-retomada.md#calculo), REC-A, REC-B e REC-C completaram a janela de 15 minutos. Só o REC-B registrou a retomada no prazo, portanto a fração foi **1 de 3**. O REC-D ainda tinha oito minutos. A amostra contém apenas recuperações e não permite calcular a taxa de login.

**Como vou investigar uma diferença entre períodos.** Se a taxa de login subir e a de recuperação cair, quero descobrir em quais aparelhos a dificuldade aparece e se a contagem explica a diferença. Essa comparação ainda será feita com uma base fictícia ampliada.

- **[Excel · Localizar a diferença](02-dados-e-desempenho/README.md#excel).** Comparar períodos e aparelhos em uma tabela dinâmica. No grupo com queda, separar os pedidos aprovados pelo último evento.
- **[SQL · Conferir os pedidos no SQLite](02-dados-e-desempenho/README.md#sql).** Comparar os identificadores das tentativas nas duas ferramentas. O REC-B atravessa a meia-noite e tem uma leitura duplicada. Deve contar uma vez, na data de início.

Mesmo que Excel e SQL concordem, a dúvida do REC-C permanece se a fonte estiver incompleta. E a contagem, por si só, não revela o que a pessoa entendeu ao ver “Aprovado”.

<a id="próximos-testes-da-jornada-pj"></a>
<a id="discovery-e-delivery"></a>

## 4. Discovery e delivery · Que mudança levar a Produto e Tecnologia?

**Discovery · Observar antes de escolher o que mudar.** No [teste com participante](01-produto-e-experiencia/prototipo/README.md#teste), vou observar a primeira ação sem ajuda e perguntar quando a pessoa considera que o acesso voltou. Se tentar avançar enquanto depende da empresa, vou avaliar a [sugestão de texto da IA](01-produto-e-experiencia/avaliacao-da-ia.md). Se souber aguardar, mas parar depois da aprovação, o próximo teste será a mensagem que orienta a voltar à verificação.

**Delivery · Definir o que precisa funcionar.** Preparei uma [proposta de backlog com critérios de aceite](01-produto-e-experiencia/hipotese-e-reteste.md#proposta-para-o-backlog). No protótipo, consultar o andamento deve manter o pedido pendente. No servidor, quem perdeu a alçada deve ficar impedido de aprovar. A primeira leitura permitida no aparelho novo é o critério para comunicar sucesso.

**Decisão para a liderança.** O [roteiro do PowerPoint](03-comunicacao-executiva/README.md) organiza em três slides o momento da dificuldade, os indicadores conferidos e a primeira mudança a testar. A apresentação e a observação com participante ainda estão planejadas. O caso é um exercício individual de como eu levaria essa decisão a Produto e Engenharia.

<a id="acompanhar-melhoria"></a>

<a id="6-como-eu-saberia-se-a-mudança-ajudou"></a>

### Como eu saberia se a mudança ajudou?

Se a proposta avançar, acompanharia três aspectos. O primeiro indica se a instrução ficou clara, o segundo se a jornada terminou e o terceiro se a autorização continua correta.

| O que acompanhar após a mudança | Como decidir |
|---|---|
| **Compreensão.** No [reteste da tela](01-produto-e-experiencia/prototipo/README.md#teste), a pessoa inicia a verificação sem ajuda e identifica quando o acesso voltou? | Se ainda parar na aprovação, rever a instrução. Se tentar abrir o relatório e receber uma recusa, investigar a autorização. |
| **Resultado para o cliente.** A [taxa de recuperação no prazo](02-dados-e-desempenho/README.md) melhorou em períodos comparáveis, com a mesma janela e o mesmo tipo de aparelho? | Conferir os pedidos e a cobertura dos eventos. Se os dois períodos serviram para descobrir o problema, será preciso medir de novo depois da mudança. |
| **Proteção da empresa.** Repetir os [testes de alçada](04-engenharia-iam-ciam/alcada-na-confirmacao.md#codigo) e [comparar os dois aparelhos](04-engenharia-iam-ciam/recuperacao-e-uso-unico.md#verificacao). Só quem tem alçada pode aprovar. O celular novo deve continuar bloqueado se a verificação falhar. | Se a mudança permitir uma aprovação indevida ou bloquear uma leitura legítima, interromper a mudança, corrigir e retestar. |

Eu recomendaria manter a proposta se a observação e os indicadores sustentassem a hipótese e os controles continuassem válidos. Uma diferença entre dois períodos fictícios permite exercitar essa decisão, sem provar que a mensagem causou uma melhora para clientes reais.

<a id="engenharia--qual-regra-protege-cada-etapa"></a>
<a id="critérios-de-aceite-e-provas"></a>

<a id="4-como-conferir-o-que-foi-provado"></a>

### Resultados e limites das provas

| Evidência | O que ela permite concluir | O que continua em aberto |
|---|---|---|
| [Telas e 30 percursos automatizados](01-produto-e-experiencia/prototipo/README.md#validacao-tecnica) | Os botões e desfechos seguiram o fluxo previsto nas larguras testadas. | Uma pessoa entende o que fazer sem ajuda? |
| [Matriz de 12 cenários com sessões simuladas](recuperacao-pj/README.md) | As regras locais produziram as respostas esperadas. É possível repetir cada caso em Python. | A recuperação inteira funciona com o provedor de identidade e o celular conectados à aplicação? |
| [Login e leitura observados no navegador](login-clientes/README.md#resultados-no-navegador) | O operador A entrou pelo Keycloak e leu o relatório da própria empresa. | Faltam os registros completos de dois operadores no mesmo relatório e o teste de retirada do vínculo nessa integração. |

Os [extratos por etapa](provas/README.md) levam da dúvida do operador à tela, ao teste ou à saída original. Os pedidos do CSV são fictícios e independentes desses testes. Eles ajudam a validar a forma de contar e não medem impacto em clientes reais.

<a id="próximas-verificações"></a>
<a id="roteiro-das-provas"></a>

<a id="5-qual-evidência-falta-para-escolher-a-próxima-melhoria"></a>

### Próximas verificações de Engenharia

- **Prioridade.** No [reteste com Keycloak](login-clientes/README.md#próxima-verificação), registrar as respostas sanitizadas das consultas de B e A ao mesmo relatório da Empresa B (L02 e L03). Em seguida, repetir a leitura de A com vínculo ativo, retirado e restaurado na mesma sessão (L04). Conferir identidade, resposta e motivo no servidor permite decidir se a recusa está ligada à autorização ou se a sessão precisa ser investigada.
- **Extensões condicionais.** Se a aplicação passar a distinguir os dois aparelhos, [comparar as sessões em D01](04-engenharia-iam-ciam/README.md#dois-celulares) ajudará a verificar se o aparelho antigo ainda tem acesso. Com uma conta própria de representante e rotas de aprovação, [comparar A01 e A02](04-engenharia-iam-ciam/README.md#confirmacao) permitirá testar a retirada de alçada entre abrir e confirmar. Essas extensões vêm depois das entregas de Produto e Dados.

<a id="referências-públicas-e-escolhas-do-laboratório"></a>

A [origem do cenário PJ](01-produto-e-experiencia/README.md#referencias) distingue referências públicas e escolhas do laboratório. A recuperação integrada de ponta a ponta continua em aberto. A demonstração não inclui a tela completa do representante, expiração ou cancelamento.

[Voltar à história no portfólio](../README.md#recuperacao-pj) · [Consultar as provas de IAM corporativo](../evidencias/README.md#iam-corporativo)

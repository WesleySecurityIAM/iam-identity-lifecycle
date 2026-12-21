# CIAM-001 · Recuperação de acesso PJ após troca de celular

**Um operador precisa abrir um relatório no celular novo.** A empresa diz que já aprovou o pedido. Antes de sugerir outra tentativa, quero saber até onde o operador chegou e se a aplicação pode entregar aquele relatório.

O caso acompanha uma empresa fictícia. As telas ilustram escolhas de interface. Os eventos sintéticos servem para investigar a jornada. As requisições ao servidor testam as regras de acesso. Cada fonte responde a uma pergunta diferente.

<a id="produto--qual-problema-investigar-primeiro"></a>
<a id="problema-e-hipótese"></a>

## 1. O operador pede ajuda no celular novo

Na [jornada do operador e do representante](01-produto-e-experiencia/README.md), acompanhe a passagem do celular para o computador da empresa. O objetivo é identificar onde uma instrução imprecisa pode levar o operador a repetir uma ação que depende de outra pessoa.

| Para melhorar a experiência | Para proteger a empresa |
|---|---|
| Compare [as duas mensagens de espera](01-produto-e-experiencia/prototipo/README.md). O operador consegue identificar quem aprova, onde e como acompanhar o pedido? | Confira [a alçada do representante quando ele confirma](04-engenharia-iam-ciam/alcada-na-confirmacao.md). Como agir se a permissão mudar com o pedido já aberto? |

<a id="dispositivos-pj"></a>

## 2. A empresa aprova e o operador volta ao celular

O operador ainda precisa passar pela verificação de identidade. Se ele disser que terminou, que evidência permite saber se já consegue trabalhar?

| Para melhorar a experiência | Para proteger a empresa |
|---|---|
| Percorra [os três desfechos do protótipo](01-produto-e-experiencia/prototipo/README.md#desfechos). Compare o próximo passo oferecido quando a verificação falha e quando a leitura é recusada. | Compare [as sessões do celular antigo e do novo](04-engenharia-iam-ciam/troca-de-aparelho.md) para testar a troca. Depois siga [a aprovação até o encerramento do pedido](04-engenharia-iam-ciam/recuperacao-e-uso-unico.md) para verificar o risco de reutilização. |

<a id="indicadores-da-jornada"></a>

## 3. O relatório ainda não abriu

**Produto.** Nos [quatro pedidos fictícios](02-dados-e-desempenho/aprovacoes-sem-retomada.md), siga os horários e o último evento disponível. A decisão é se vale investigar a verificação, a autorização ou a própria coleta. Use as [regras dos dois indicadores](02-dados-e-desempenho/README.md) para conferir como cada tentativa afeta as taxas de login e recuperação.

**Engenharia.** Siga o [fluxo de autenticação pelo Keycloak](04-engenharia-iam-ciam/arquitetura-oidc.md) para localizar a sessão. Na [prova de autorização por empresa](04-engenharia-iam-ciam/autorizacao-por-empresa.md), compare dois operadores e depois retire apenas o vínculo de um deles. Isso permite investigar por que a mesma pessoa poderia perder a leitura sem sair da aplicação.

<a id="engenharia--qual-regra-protege-cada-etapa"></a>
<a id="critérios-de-aceite-e-provas"></a>

<a id="4-como-conferir-o-que-foi-provado"></a>

## 4. O que a investigação mostrou e o que eu faria agora

**Produto · Conferir a medição antes de mudar a tela.** Dos três pedidos com uma janela completa de 15 minutos, só o REC-B teve leitura registrada no prazo. No REC-A, a verificação falhou. No REC-C, o último evento foi a aprovação. Eu começaria procurando uma leitura autorizada do REC-C no servidor. Se ela ocorreu no prazo e a coleta a perdeu, a contagem muda. A ausência de registro, sozinha, não demonstra abandono.

**Engenharia · Conferir a autorização antes de pedir outro login.** Ao retirar apenas o vínculo com a empresa no Flask local, a mesma sessão continuou identificando o operador. A leitura passou de `200` para `403` e o relatório ficou protegido. Na [prova de retirada do vínculo](04-engenharia-iam-ciam/autorizacao-por-empresa.md#vinculo), confira como o teste distingue essa recusa de um bloqueio do aparelho.

**Como conferir os resultados e seus limites**

| Evidência | O que ela permite concluir | O que continua em aberto |
|---|---|---|
| [Telas e 30 percursos automatizados](01-produto-e-experiencia/prototipo/README.md#validacao-tecnica) | Os botões e desfechos seguiram o fluxo previsto nas larguras testadas. | Uma pessoa entende o que fazer sem ajuda? |
| [Matriz de 12 cenários com sessões simuladas](recuperacao-pj/README.md) | As regras locais produziram as respostas esperadas. É possível repetir cada caso em Python. | A recuperação inteira funciona com o provedor de identidade e o celular conectados à aplicação? |
| [Login e leitura observados no navegador](login-clientes/README.md#resultados-no-navegador) | O operador A entrou pelo Keycloak e leu o relatório da própria empresa. | Faltam os registros completos de dois operadores no mesmo relatório e o teste de retirada do vínculo nessa integração. |

Os [extratos por etapa](provas/README.md) levam da dúvida do operador à tela, ao teste ou à saída original. Os pedidos do CSV são fictícios e independentes desses testes. Eles ajudam a validar a forma de contar e não medem impacto em clientes reais.

<a id="próximas-verificações"></a>
<a id="próximos-testes-da-jornada-pj"></a>
<a id="roteiro-das-provas"></a>

## 5. Qual evidência falta para escolher a próxima melhoria?

Para decidir o que mudar, preciso observar a pessoa usando a tela, repetir a autorização após o login e conferir a medição. As entregas a seguir estão planejadas.

### A autorização funciona com uma sessão iniciada pelo cliente?

- **Prioridade.** No [reteste com Keycloak](login-clientes/README.md#próxima-verificação), registrar as respostas sanitizadas das consultas de B e A ao mesmo relatório da Empresa B (L02 e L03). Em seguida, repetir a leitura de A com vínculo ativo, retirado e restaurado na mesma sessão (L04). Conferir identidade, resposta e motivo no servidor permite decidir se a recusa está ligada à autorização ou se a sessão precisa ser investigada.
- **Extensões condicionais.** Se a aplicação passar a distinguir os dois aparelhos, [comparar as sessões em D01](04-engenharia-iam-ciam/README.md#dois-celulares) ajudará a verificar se o aparelho antigo ainda tem acesso. Com uma conta própria de representante e rotas de aprovação, [comparar A01 e A02](04-engenharia-iam-ciam/README.md#confirmacao) permitirá testar a retirada de alçada entre abrir e confirmar. Essas extensões vêm depois das entregas de Produto e Dados.

### A orientação ajuda a pessoa a retomar o pedido?

No [teste com participante](01-produto-e-experiencia/prototipo/README.md#teste), registrar a primeira ação, quem a pessoa espera que aprove e em que momento considera que o acesso voltou. Usar a observação para [decidir sobre a sugestão da IA](01-produto-e-experiencia/avaliacao-da-ia.md) e [retestar uma mudança de cada vez](01-produto-e-experiencia/hipotese-e-reteste.md). Isso orienta a próxima versão da tela. Uma observação individual não estima o efeito sobre todos os clientes.

### Uma diferença nas taxas merece uma mudança na jornada?

Imagine que, em um segundo período fictício, a taxa de login aumente e a de recuperação caia. Para saber se vale mexer na tela, eu seguiria os pedidos que formaram esses números.

1. **[Excel · Localizar a diferença](02-dados-e-desempenho/README.md#excel).** Comparar as taxas em aparelhos novos e conhecidos. Se a queda se concentrar nos novos, separar os pedidos já aprovados pelo último evento registrado.
2. **[SQL · Conferir a contagem no SQLite](02-dados-e-desempenho/README.md#sql).** Verificar os mesmos pedidos nas duas ferramentas. O REC-B, por exemplo, atravessa a meia-noite e tem uma leitura duplicada. Ele deve contar uma vez, na data em que começou. Se os pedidos divergirem, corrigir a conta antes de recomendar uma mudança.
3. **[PowerPoint · Defender a próxima decisão](03-comunicacao-executiva/README.md).** Nos três slides, relacionar a dificuldade observada, os números conferidos e a regra de autorização. Se a pessoa interpretar a aprovação como acesso recuperado, propor um teste da mensagem que a orienta a voltar ao celular.

Mesmo que Excel e SQL concordem, ambos usam a mesma fonte. Se o registro do servidor revelar uma leitura do REC-C que a coleta perdeu, a prioridade passa a ser corrigir a medição.

<a id="acompanhar-melhoria"></a>

## 6. Como eu saberia se a mudança ajudou?

Suponha que, ao ver “Aprovado”, a pessoa guarde o celular sem tentar abrir o relatório. Eu testaria uma instrução que deixe claro o próximo passo. **Essa é uma hipótese para o teste com participante.** Os pedidos fictícios, sozinhos, não revelam o que a pessoa entendeu.

| O que acompanhar após a mudança | Como decidir |
|---|---|
| **Compreensão.** No [reteste da tela](01-produto-e-experiencia/prototipo/README.md#teste), a pessoa inicia a verificação sem ajuda e identifica quando o acesso voltou? | Se ainda parar na aprovação, rever a instrução. Se tentar abrir o relatório e receber uma recusa, investigar a autorização. |
| **Resultado para o cliente.** A [taxa de recuperação no prazo](02-dados-e-desempenho/README.md) melhorou em períodos comparáveis, com a mesma janela e o mesmo tipo de aparelho? | Conferir os pedidos e a cobertura dos eventos. Se os dois períodos serviram para descobrir o problema, será preciso medir de novo depois da mudança. |
| **Proteção da empresa.** Repetir os [testes de alçada](04-engenharia-iam-ciam/alcada-na-confirmacao.md#codigo) e [comparar os dois aparelhos](04-engenharia-iam-ciam/recuperacao-e-uso-unico.md#verificacao). Só quem tem alçada pode aprovar. O celular novo deve continuar bloqueado se a verificação falhar. | Se a mudança permitir uma aprovação indevida ou bloquear uma leitura legítima, interromper a mudança, corrigir e retestar. |

Eu recomendaria manter a proposta se a observação e os indicadores sustentassem a hipótese e os controles continuassem válidos. Uma diferença entre dois períodos fictícios permite exercitar essa decisão, sem provar que a mensagem causou uma melhora para clientes reais.

<a id="referências-públicas-e-escolhas-do-laboratório"></a>

A [origem do cenário PJ](01-produto-e-experiencia/README.md#referencias) distingue referências públicas e escolhas do laboratório. A recuperação integrada de ponta a ponta continua em aberto. A demonstração não inclui a tela completa do representante, expiração ou cancelamento.

[Voltar à história no portfólio](../README.md#recuperacao-pj) · [Consultar as provas de IAM corporativo](../evidencias/README.md#iam-corporativo)

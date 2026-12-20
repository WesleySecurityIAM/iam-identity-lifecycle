# CIAM-001 · Recuperação de acesso após troca de aparelho

**Concluído em 14/12/2026 · Autenticação e autorização no laboratório corporativo.** Isabela e Ana concluíram a entrada pelo Entra. O Flask aplicou a regra de leitura a cada consulta e entregou o relatório apenas à Isabela.

**Provas do login corporativo** · [Fluxograma do login](autenticacao-e-autorizacao/README.md#login-e-sessão) · [Autorização no Flask](autenticacao-e-autorizacao/README.md#onde-o-servidor-decidiu) · [Logs e reteste](autenticacao-e-autorizacao/README.md#mesma-leitura-duas-decisões) · [Portfólio](../README.md)

**Testado em 15/12/2026 · Recuperação PJ no Flask local.** Com dados e sessões simulados, testei o acesso entre empresas, a perda de alçada e a troca de aparelho. A aprovação permite verificar a identidade. A primeira leitura permitida no novo celular marca a retomada do acesso.

[Decisão de Produto](recuperacao-pj/README.md#decisão-de-produto) · [Matriz de testes](recuperacao-pj/README.md#matriz-de-testes) · [Comparação em Python](recuperacao-pj/README.md#por-que-comparar-dois-pedidos-em-python) · [Saída da rodada](recuperacao-pj/rodada-01.txt) · [Reproduzir no Flask](recuperacao-pj/README.md#como-reproduzir)

**Testado em 16/12/2026 · [Login de clientes com Keycloak e Flask](login-clientes/README.md).** A sessão criada pelo login OIDC permitiu ao Operador A ler o relatório da Empresa A. No Relatório B, foram registrados os status de B e de A em sessões distintas. [Fluxo e decisão de acesso](login-clientes/README.md#onde-o-acesso-é-decidido) · [Limites e reteste](login-clientes/README.md#reteste-local)

## Situação das entregas

| Entrega | Situação |
|---|---|
| Autenticação com Microsoft Entra ID e Flask | ✅ Concluída |
| Sessão e cookies | ✅ Verificados |
| Logout e comportamento de SSO | ✅ Testados e documentados. O encerramento global das sessões no Entra ficou indeterminado. |
| Autorização de leitura no Flask | ✅ Concluída |
| Login de clientes com Keycloak | ✅ Login OIDC, sessão local e leitura de A em L01 demonstrados no navegador. |
| Leitura por empresa após login OIDC | 🟡 L02 e L03 com status informados. Faltam completar os registros e executar L04 no navegador. |
| Recuperação de acesso PJ | 🟡 Aprovação, verificação simulada, retomada e uso único testados localmente com sessões preparadas. Teste de compreensão pendente. |
| Autorização contextual por empresa | ✅ Testada em sessões simuladas, inclusive após inativar o vínculo. |
| Indicadores em Excel e SQL | 🟡 Definições documentadas. Cálculo e comparação entre períodos planejados. |

**Em andamento.** A [matriz local](recuperacao-pj/README.md#matriz-de-testes) passou nos 12 cenários no reteste de 20/12/2026. A confirmação no navegador usa outro procedimento, com uma sessão criada pelo Keycloak e pelo Flask.

## Próximos testes da jornada PJ

- **Jornada.** Vou testar se a tela de pendência orienta o operador sobre a próxima ação.
- **Segurança.** Vou registrar o corpo das respostas de L02 e L03 e conferir o motivo interno da negativa. Em [L04](login-clientes/README.md#próxima-verificação), vou retirar apenas o vínculo com a Empresa A e comparar a sessão e a leitura antes e depois.
- **Indicadores.** Vou comparar as taxas de conclusão de login e de recuperação em dois períodos fictícios com Excel e SQL, distinguindo a aprovação do representante da retomada efetiva do acesso.

## Problema e hipótese

Um operador troca de aparelho e precisa recuperar acesso à empresa. A hipótese é que explicitar o estado, o responsável e a próxima ação ajuda o operador a entender como retomar a jornada. A leitura guiada motivou um ajuste na mensagem. O teste com participante e o cálculo das taxas com dados sintéticos estão planejados. [Reinstalação do iToken](https://www.itau.com.br/atendimento-itau/para-empresas/itoken/quais-sao-os-tipos-de-itoken-e-como-faco-o-cadastro) · [Perfis de acesso](https://www.itau.com.br/atendimento-itau/para-empresas/acessos/quais-sao-os-tipos-de-clientes-que-possuem-acesso-aos-canais-digitais)

## Critérios de aceite e provas

| Etapa da jornada | Resultado esperado e prova |
|---|---|
| **1. Iniciar e entrar** | Diagramar o login OIDC com Authorization Code e PKCE. Guardar a entrada e conferir o acesso à rota após sair, distinguindo o efeito na aplicação da saída no provedor. Registrar eventual reentrada via SSO do provedor. |
| **2. Recuperar o acesso, quando necessário** | No protótipo, o operador inicia a assistência sem o aparelho antigo e passa por verificação independente. A aprovação exige vínculo ativo e poder vigente do representante na empresa da solicitação. Percorrer um caso concluído e outro pendente ou expirado. Pendência, cancelamento e expiração mantêm o recurso protegido. Na tela **“Aguardando liberação do representante”**, conferir legibilidade e contraste. Observar a primeira ação sem dar pistas e depois perguntar qual é o estado, quem deve agir e como retomar. Se houver MFA executado, guardar o resultado. |
| **3. Consultar o recurso da empresa** | No servidor, associar `iss` + `sub` ao operador interno e conferir empresa, vínculo ativo e permissão. Na matriz esperado × observado, registrar A→A e B→B permitidos, A→B negado com o mesmo papel e acesso de A à própria empresa negado após inativar o vínculo, com a sessão ou o token ainda válido. Usar em B→B o mesmo recurso testado em A→B. |

**Antes de aprovar.** No protótipo, verificar se o representante consegue identificar o operador, a empresa, o aparelho, a operação solicitada e o efeito da aprovação. A liberação permite ao operador prosseguir com a recuperação. Só contar a recuperação como concluída após a verificação e a retomada efetiva do acesso. Conferir vínculo e alçada na empresa no momento da confirmação.

**API, se executada.** Registrar como a API valida assinatura, emissor, audiência, validade e escopo de leitura do access token conforme o contrato. Conferir `200` para acesso permitido, `401` para credencial ausente ou inválida e a negativa de autorização prevista para uma credencial válida. Guardar os resultados sanitizados.

## Indicadores da jornada

Preparar um CSV com alvo de 20–30 tentativas sintéticas. Registrar `event_id`, `attempt_id`, horário UTC, jornada, aparelho no início, etapa, resultado e motivo. Deduplicar por `event_id` e contar uma vez cada `attempt_id` na sua jornada. Registrar o início antes do login. Se houver vários desafios na mesma tentativa, usar `challenge_id`.

| Medida | Denominador e leitura |
|---|---|
| Conclusão do login | Entre os logins iniciados com janela completa, proporção que concluiu no prazo. |
| Conclusão da recuperação | Entre as recuperações iniciadas com janela completa, proporção com acesso retomado após verificação e dentro do prazo. A aprovação é intermediária. |

Comparar dois períodos fictícios com a mesma elegibilidade, contagem, janela e definição de conclusão. Declarar a data de corte e apresentar numerador e denominador por aparelho conhecido ou novo. Conferir a composição dos grupos e separar quem aguarda liberação de quem já obteve aprovação e ainda não retomou o acesso. Marcar taxa indisponível se o denominador for zero. Mostrar separadamente falha, pendência, abandono registrado, janela aberta e ausência de desfecho após a janela. O bloqueio entre empresas pertence à matriz de segurança. Medir desafio MFA com eventos de início e conclusão disponíveis.

**Investigação da jornada.** No item de backlog, registrar o problema observado, a evidência de um `attempt_id`, a hipótese e o teste que poderia refutá-la. Distinguir falha de medição, falha de autenticação, negativa de autorização e dificuldade de compreensão. Propor uma melhoria ligada ao achado ou, se faltar evidência, indicar o que verificar antes de alterar a jornada.

## Roteiro das provas

**Próximas provas.** Completar as evidências de leitura no navegador e testar a compreensão da tela de pendência. Revisar a mensagem de pendência com apoio de IA e registrar a decisão humana. Validar um recorte do CSV à mão e reproduzir as duas taxas no Excel e no SQLite. Resumir em três slides a jornada, o achado e o próximo teste. Registrar um item de backlog com hipótese e critério de aceite que preserve a verificação. Identificar quais provas foram executadas e quais etapas ficaram modeladas.

O [IAM-006](../evidencias/sanitizadas/IAM-006/README.md#linha-do-tempo) inspira a linha do tempo da investigação, o [IAM-007](../evidencias/sanitizadas/IAM-007/README.md) mostra como documentar uso de MFA e o [IAM-009](../evidencias/sanitizadas/IAM-009/README.md#reconexao) motiva o reteste após mudança de permissão.

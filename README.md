# Portfólio IAM — ciclo de vida e governança de acessos

Sou Wesley. Neste laboratório, investigo falhas de autenticação e valido controles de acesso com Microsoft Entra ID, Active Directory e PowerShell.

A [v0.5](CHANGELOG.md#v05--2026-09-29) reúne 11 cenários de identidade corporativa. No [IAM-006](evidencias/sanitizadas/IAM-006/README.md#linha-do-tempo), cruzei logs para entender por que o login foi interrompido mesmo com a senha correta. No [IAM-009](evidencias/sanitizadas/IAM-009/README.md#reconexao), removi o usuário de um grupo e testei a leitura de um arquivo. A sessão aberta ainda permitia a leitura, mas o acesso foi negado após a reconexão.

## CIAM-001 · Recuperação de acesso PJ após troca de aparelho

**Planejado — laboratório com organizações, contas e eventos fictícios.** [Ver o ticket e os critérios de aceite](00-operacao-itsm/CIAM-001-recuperacao-de-acesso-pj.md)

Depois de trocar de celular, como o operador sabe quem precisa liberar o acesso e o que fazer após a aprovação? O projeto pretende conectar a experiência de recuperação à proteção efetiva dos recursos da empresa.

**Escopo e provas previstos (ainda não executados):**

- **Jornada e orientação.** Mapear a troca de aparelho e testar se a tela de pendência deixa claro o estado da solicitação, quem deve agir e como retomar. Cancelamento, pendência e expiração devem manter o recurso protegido.
- **Autorização por empresa.** Na matriz simulada, permitir A→A e B→B e negar A→B sobre o mesmo recurso. Também retestar o acesso da própria empresa após inativar o vínculo, mantendo a sessão válida. Uma variação retira a alçada do representante entre a abertura e a confirmação: a aprovação deve ser negada e a solicitação permanecer pendente.
- **Indicadores e qualidade dos dados.** Comparar conclusão de login e conclusão de recuperação em dois períodos sintéticos. A aprovação do representante será tratada como etapa intermediária, não como recuperação concluída. Analisar também a composição por aparelho conhecido/novo e conferir os `attempt_id` que formam cada numerador e denominador. Uma tentativa que atravessa a meia-noite será atribuída ao período de início em UTC, desde que termine dentro da janela definida.
- **Entregáveis planejados.** Jornada, tela de pendência, matriz de autorização, CSV sanitizado, cálculos reproduzidos em Excel e SQLite e três slides com achado, hipótese e próximo teste. A reprodução em Python ficará para o B3.

Os cenários são sintéticos e servem para demonstrar método, critérios de segurança e qualidade da análise. Não representam dados, resultados ou comportamento medido de clientes do Itaú. O status permanecerá **Planejado** até que as provas sejam executadas e revisadas.

## Lifecycle/JML — Joiner | Mover | Leaver

| Etapa | Resultado demonstrado |
|---|---|
| **Joiner · Entrada** | A conta ficou bloqueada na pré-admissão. Após a ativação, foram validados o grupo previsto, a troca de senha e a entrada com MFA. [IAM-011](evidencias/sanitizadas/IAM-011/README.md) |
| **Mover · Mudança de área** | A mesma identidade passou de Suporte para Financeiro. O acesso antigo foi negado, a leitura no Financeiro foi permitida e a criação de arquivo foi negada. [IAM-002](evidencias/sanitizadas/IAM-002/README.md) |
| **Leaver · Desligamento** | A conta foi bloqueada, a revogação dos tokens de renovação foi registrada, o grupo foi removido e uma nova tentativa de entrada foi negada. [IAM-003](evidencias/sanitizadas/IAM-003/README.md) |

## Fundamentos demonstrados

- **[Provisionamento](evidencias/sanitizadas/IAM-001/README.md).** Conta criada no Entra, grupo previsto atribuído e quatro campos conferidos com o RH na coleta posterior.
- **[Autenticação · IAM-006](evidencias/sanitizadas/IAM-006/README.md#linha-do-tempo).** Cruzei logs de entrada e eventos de senha para diagnosticar a expiração da senha. O reteste confirmou o login.
- **[MFA](evidencias/sanitizadas/IAM-007/README.md).** Cadastro, consulta do método e uso do Microsoft Authenticator documentados. O evento de uso é o mesmo citado no IAM-006.
- **[Autorização](evidencias/sanitizadas/agdlp-financeiro/README.md).** Leitura permitida ao perfil financeiro e criação negada. No [IAM-009](evidencias/sanitizadas/IAM-009/README.md#reconexao), a leitura persistiu na sessão SMB aberta e foi negada após reconexão.
- **[Reconciliação · IAM-010](evidencias/sanitizadas/IAM-010/conferencia-final-ad/README.md).** Comparação reproduzível entre matriz e AD, com oito associações conformes e zero ausentes ou excedentes no recorte final.
- **[SoD — segregação de funções](evidencias/sanitizadas/IAM-010/14-sod-resultado.md).** Um conflito de permissões detectado e resolvido no modelo fictício, com relatórios de antes e depois.
- **[Recertificação](evidencias/sanitizadas/IAM-010/08-recertificacao-simulada.md#decisoes-2809).** Quinze associações revisadas em uma rodada simulada. Três seguiram para investigação e tiveram a retirada documentada.

## Fila de tickets

[Fila completa](00-operacao-itsm/05-fila-tickets.md) · [Índice de evidências](evidencias/README.md) · [Automação em PowerShell](05-automacao/readme.md)

O laboratório usa identidades de negócio fictícias e aprovações simuladas. Nos casos da v0.5, as contas do AD e do Entra eram independentes. O piloto híbrido documenta a sincronização seletiva posterior. O índice descreve a origem e o alcance das evidências.

## Uso de IA generativa

Uso ChatGPT e Codex para estudar, formular hipóteses de diagnóstico e revisar scripts PowerShell e documentação. Avalio criticamente as sugestões, consulto a documentação oficial e, quando aplicável, valido comandos e conclusões com as saídas e os retestes do laboratório.

## Laboratório complementar

[Piloto híbrido AD → Microsoft Entra ID](evidencias/sanitizadas/PILOTO-HIBRIDO-AD-ENTRA/README.md). Sincronização com escopo por grupo, alteração e reversão de cargo no Entra e recuperação do agente comprovada no reteste.

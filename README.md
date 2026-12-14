# Portfólio IAM — ciclo de vida e governança de acessos

Sou Wesley. Neste laboratório, investigo falhas de autenticação e valido controles de acesso com Microsoft Entra ID, Active Directory e PowerShell.

A [versão 0.5](CHANGELOG.md#v05--2026-09-29) reúne 11 cenários de identidade corporativa. Eles mostram como conceder acessos na admissão, ajustá-los nas mudanças de função e revogá-los no desligamento. Também abrangem autenticação multifator (MFA), autorização e governança de acessos.

## CIAM-001 · Recuperação de acesso PJ após troca de aparelho

**Concluído em 14/12/2026 · Autenticação, sessão e autorização no laboratório corporativo**

Isabela e Ana entraram com o Microsoft Entra ID e abriram a mesma página de boas-vindas. Ao consultar o mesmo relatório, Isabela recebeu o conteúdo (`200`) e Ana recebeu só a mensagem de acesso negado (`403`). Repeti o teste sem roteiro. A diferença apareceu na permissão de leitura, depois do login.

[Como o login funciona](evidencias/sanitizadas/CIAM-001/README.md#login-e-sessão) · [Como o Flask decidiu o acesso](evidencias/sanitizadas/CIAM-001/README.md#onde-o-servidor-decidiu) · [Logs e reteste](evidencias/sanitizadas/CIAM-001/README.md#mesma-leitura-duas-decisões)

**Em andamento · [Jornada de recuperação PJ](00-operacao-itsm/CIAM-001-recuperacao-de-acesso-pj.md)**

Depois de trocar de celular, como o operador sabe quem precisa liberar o acesso e o que fazer após a aprovação?

- **Jornada.** Vou testar se a tela de pendência orienta o operador sobre a próxima ação.
- **Segurança.** Vou verificar se a aplicação bloqueia o acesso a outra empresa e se a retirada do vínculo impede a leitura mesmo com a sessão aberta.
- **Indicadores.** Vou comparar as taxas de conclusão de login e de recuperação em dois períodos fictícios com Excel e SQL, distinguindo a aprovação do representante da retomada efetiva do acesso.

## Do provisionamento à autorização

| Controle | Resultado demonstrado |
|---|---|
| **Provisionamento** | Criei a conta no Entra, atribuí o grupo previsto na matriz de acesso e conferi os dados cadastrais com a fonte de RH. [IAM-001](evidencias/sanitizadas/IAM-001/README.md) |
| **Autenticação** | Cruzei os logs pelo `Request ID`. A senha passou na validação, mas a expiração interrompeu o login (`50055`). Após o usuário alterar a senha às 20:33:21 UTC, os logs registraram entradas bem-sucedidas no My Profile e no My Signins. [IAM-006](evidencias/sanitizadas/IAM-006/README.md#linha-do-tempo) |
| **Autenticação multifator (MFA)** | Verifiquei separadamente o cadastro do Microsoft Authenticator, a disponibilidade do método e seu uso no login bem-sucedido do IAM-006. [IAM-007](evidencias/sanitizadas/IAM-007/README.md) |
| **Autorização** | O perfil financeiro pôde ler o relatório, mas não criar arquivos. Após a retirada do usuário do grupo, a leitura continuou permitida na conexão SMB aberta e foi negada após a reconexão. Não inspecionei os tokens nem confirmei o mecanismo responsável. [Permissões no AD](evidencias/sanitizadas/agdlp-financeiro/README.md) · [IAM-009](evidencias/sanitizadas/IAM-009/README.md#reconexao) |

## Lifecycle/JML — Joiner | Mover | Leaver

| Etapa | Resultado demonstrado |
|---|---|
| **Joiner · Entrada** | A conta ficou bloqueada na pré-admissão. Após a ativação, foram validados o grupo previsto, a troca de senha e a entrada com MFA. [IAM-011](evidencias/sanitizadas/IAM-011/README.md) |
| **Mover · Mudança de área** | A mesma identidade passou de Suporte para Financeiro. O acesso antigo foi negado, a leitura no Financeiro foi permitida e a criação de arquivo foi negada. [IAM-002](evidencias/sanitizadas/IAM-002/README.md) |
| **Leaver · Desligamento** | A conta foi bloqueada, a revogação dos tokens de renovação foi registrada, o grupo foi removido e uma nova tentativa de entrada foi negada. [IAM-003](evidencias/sanitizadas/IAM-003/README.md) |

## Governança de acessos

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

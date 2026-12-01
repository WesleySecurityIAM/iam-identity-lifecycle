# Portfólio IAM — ciclo de vida e governança de acessos

Sou Wesley. A [v0.5](CHANGELOG.md#v05--2026-09-29) reúne 11 cenários de identidade corporativa com Microsoft Entra ID, Active Directory e PowerShell. Os casos partem de uma regra de acesso e registram a decisão, a execução e a validação.

## Lifecycle/JML — Joiner | Mover | Leaver

| Etapa | Resultado demonstrado |
|---|---|
| **Joiner · Entrada** | A conta ficou bloqueada na pré-admissão. Após a ativação, foram validados o grupo previsto, a troca de senha e a entrada com MFA. [IAM-011](evidencias/sanitizadas/IAM-011/README.md) |
| **Mover · Mudança de área** | A mesma identidade passou de Suporte para Financeiro. O acesso antigo foi negado, a leitura no Financeiro foi permitida e a criação de arquivo foi negada. [IAM-002](evidencias/sanitizadas/IAM-002/README.md) |
| **Leaver · Desligamento** | A conta foi bloqueada, a revogação foi registrada, o grupo foi removido e uma nova tentativa de entrada foi negada. A comparação final confirmou o bloqueio. [IAM-003](evidencias/sanitizadas/IAM-003/README.md) |

## Fundamentos demonstrados

- **[Provisionamento](evidencias/sanitizadas/IAM-001/README.md).** Conta criada no Entra, grupo previsto atribuído e quatro campos conferidos com o RH na coleta posterior.
- **[Autenticação](evidencias/sanitizadas/IAM-006/README.md#linha-do-tempo).** Diagnóstico de entradas interrompidas por expiração de senha e reteste com login bem-sucedido.
- **[MFA](evidencias/sanitizadas/IAM-007/README.md).** Cadastro, consulta do método e uso do Microsoft Authenticator comprovados por evidências próprias.
- **[Autorização](evidencias/sanitizadas/agdlp-financeiro/README.md).** Leitura permitida ao perfil financeiro e criação negada. O [teste de sessão SMB](evidencias/sanitizadas/IAM-009/README.md#reconexao) mostra o efeito da retirada do grupo após reconexão.
- **[Reconciliação](evidencias/sanitizadas/IAM-010/conferencia-final-ad/README.md).** Comparação reproduzível entre matriz e AD, com oito associações conformes e zero ausentes ou excedentes no recorte final.
- **[SoD — segregação de funções](evidencias/sanitizadas/IAM-010/14-sod-resultado.md).** Um conflito de permissões detectado e resolvido no modelo fictício, com relatórios de antes e depois.
- **[Recertificação](evidencias/sanitizadas/IAM-010/08-recertificacao-simulada.md#decisoes-2809).** Quinze associações revisadas em uma rodada simulada. Três seguiram para investigação e tiveram a retirada documentada.

## Fila de tickets

[Fila completa](00-operacao-itsm/05-fila-tickets.md) · [Índice de evidências](evidencias/README.md) · [Automação em PowerShell](05-automacao/readme.md)

[CIAM-001 · Recuperação de acesso PJ](00-operacao-itsm/CIAM-001-recuperacao-de-acesso-pj.md). Caso planejado com login OIDC, autorização por empresa, troca simulada de aparelho e análise da jornada em Excel, SQL e PowerPoint.

O laboratório usa identidades de negócio fictícias, aprovações simuladas e contas independentes no AD e no Entra. O índice descreve a origem e o alcance das evidências.

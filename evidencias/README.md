# Evidências de produto e de controle de acesso

[Produto e dados](#produto-e-dados) · [Engenharia CIAM](#engenharia-ciam) · [Investigações IAM](#investigações-iam) · [Ciclo de vida](#ciclo-de-vida-jml) · [Entra ID e Flask](#autenticação-corporativa) · [Identidade híbrida](#identidade-híbrida) · [Governança e automação](#governança-e-automação)

## CIAM-001 · Recuperação de acesso PJ

[Do pedido de recuperação à primeira leitura](../00-CIAM-001/README.md) · [Ver as telas e experimentar o protótipo](../00-CIAM-001/01-produto-e-experiencia/prototipo/README.md)

### Produto e dados

| O que abrir | O que procurar na prova |
|---|---|
| [Jornada do operador após trocar de celular](../00-CIAM-001/01-produto-e-experiencia/README.md) | Quem age no celular, quem aprova no computador e quando o acesso volta. |
| [Tela de espera · texto inicial e proposta](../00-CIAM-001/01-produto-e-experiencia/prototipo/README.md#espera) | Compare os botões e a orientação sobre o representante. [Transcrição das duas versões](../00-CIAM-001/provas/tela-de-espera.md). |
| [Teste automatizado das telas](../00-CIAM-001/01-produto-e-experiencia/prototipo/teste-navegacao.cjs) | Código dos 30 percursos de interface. A compreensão humana ainda precisa ser testada. |
| [Hipótese e critérios de aceite da nova mensagem](../00-CIAM-001/01-produto-e-experiencia/hipotese-e-reteste.md) | Qual observação justificaria mudar o texto ou investigar o bloqueio. |
| [Análise do texto sugerido pela IA](../00-CIAM-001/01-produto-e-experiencia/avaliacao-da-ia.md) | O que o botão promete, o que faz e o que falta para a decisão humana. |
| [Taxas de login e de recuperação](../00-CIAM-001/02-dados-e-desempenho/README.md) | Numerador, denominador, prazo e cuidados para evitar contagem duplicada. |
| [Pedidos aprovados sem retomada registrada](../00-CIAM-001/02-dados-e-desempenho/aprovacoes-sem-retomada.md) | Uma falha identificada e um desfecho ausente no [CSV de quatro tentativas fictícias](../00-CIAM-001/02-dados-e-desempenho/tentativas.csv). |

**Próximas entregas** · [Teste de compreensão com participante](../00-CIAM-001/01-produto-e-experiencia/prototipo/README.md#teste) · [Comparação no Excel e conferência em SQL](../00-CIAM-001/02-dados-e-desempenho/README.md#proximas-entregas) · [Plano dos três slides](../00-CIAM-001/03-comunicacao-executiva/README.md)

### Engenharia CIAM

- [Fluxo OIDC e decisão de leitura](../00-CIAM-001/04-engenharia-iam-ciam/arquitetura-oidc.md) · Dois diagramas separam o login da autorização por empresa.
- [Login com Keycloak no navegador](../00-CIAM-001/login-clientes/README.md#resultados-no-navegador) · Sessão de A, conteúdo recebido e limites do registro das consultas a B.
- [Reteste das rotas com sessão preparada](../00-CIAM-001/login-clientes/README.md#reteste-local) · Comparação entre `/sessao` e o relatório antes e depois de retirar o vínculo.

| Regra e impacto para o operador | Resultado no Flask local | Código Python |
|---|---|---|
| [Isolamento entre empresas e perda de vínculo](../00-CIAM-001/04-engenharia-iam-ciam/autorizacao-por-empresa.md) | [Leitura permitida e negada · L01–L04](../00-CIAM-001/provas/vinculo.md) | [Consulta ao vínculo atual](../00-CIAM-001/recuperacao-pj/primeiro_teste.py#L25-L47) |
| [Alçada no momento da aprovação](../00-CIAM-001/04-engenharia-iam-ciam/alcada-na-confirmacao.md) | [Confirmação e recusas · A01–A04](../00-CIAM-001/provas/alcada.md) | [Abertura e confirmação do pedido](../00-CIAM-001/recuperacao-pj/teste_aprovacao.py#L19-L51) |
| [Troca de celular e bloqueio do aparelho antigo](../00-CIAM-001/04-engenharia-iam-ciam/troca-de-aparelho.md) | [Leituras antes e depois · D01](../00-CIAM-001/provas/aparelhos.md) | [Comparação de duas sessões](../00-CIAM-001/recuperacao-pj/primeiro_teste.py#L128-L157) |
| [Retomada e uso único do pedido](../00-CIAM-001/04-engenharia-iam-ciam/recuperacao-e-uso-unico.md) | [Falha, conclusão e reúso · V01–V03](../00-CIAM-001/provas/retomada.md) | [Primeira leitura](../00-CIAM-001/recuperacao-pj/teste_verificacao.py#L46-L59) · [Pedidos independentes](../00-CIAM-001/recuperacao-pj/teste_aprovacao_por_pedido.py#L42-L71) |

[Extratos por assunto](../00-CIAM-001/provas/README.md) · [Esperado e observado nos 12 cenários](../00-CIAM-001/recuperacao-pj/README.md#matriz-de-testes) · [Comandos para reproduzir a matriz](../00-CIAM-001/recuperacao-pj/README.md#como-reproduzir) · [Registro integral do reteste](../00-CIAM-001/recuperacao-pj/rodada-02.txt)

<a id="tickets-iam"></a>

## IAM corporativo

A [fila dos 11 tickets](../00-operacao-itsm/05-fila-tickets.md) reúne as decisões e os procedimentos. Cada título abre o caso individual com registros, decisão e limites.

### Investigações IAM

| Prova individual | Resultado documentado |
|---|---|
| [Senha expirada e recuperação do login · IAM-006](sanitizadas/IAM-006/README.md) | Correlação pelo `Request ID`, erro `50055` e entradas bem-sucedidas após a troca. [Registro posterior no ServiceNow](sanitizadas/IAM-006/servicenow/README.md). |
| [Remoção de grupo com sessão SMB aberta · IAM-009](sanitizadas/IAM-009/README.md) | Leitura mantida na conexão antiga, negada na nova e recuperada após a restauração. |
| [Cadastro e uso de MFA · IAM-007](sanitizadas/IAM-007/README.md) | Eventos de cadastro e uso do segundo fator e verificação posterior do método. |

### Ciclo de vida (JML)

| Prova individual | Resultado documentado |
|---|---|
| [Criação de conta e inclusão em grupo no Entra · IAM-001](sanitizadas/IAM-001/README.md) | Conferência da matrícula e da associação ao grupo financeiro. |
| [Admissão e ativação com MFA · IAM-011](sanitizadas/IAM-011/README.md) | Entrada bloqueada na pré-admissão e confirmada após a ativação. |
| [Mudança de área e retirada do acesso anterior · IAM-002](sanitizadas/IAM-002/README.md) | Suporte negado, leitura financeira permitida e criação bloqueada. |
| [Desligamento e tentativa de nova entrada · IAM-003](sanitizadas/IAM-003/README.md) | Bloqueio da conta, retirada do grupo e nova entrada recusada. |

### Autenticação corporativa

[Microsoft Entra ID e Flask](../00-CIAM-001/autenticacao-e-autorizacao/README.md) · [Fluxo OIDC e sessão](../00-CIAM-001/autenticacao-e-autorizacao/README.md#login-e-sessão) · [Duas contas e decisões diferentes na mesma rota](../00-CIAM-001/autenticacao-e-autorizacao/README.md#mesma-leitura-duas-decisões)

### Identidade híbrida

[Piloto Active Directory e Microsoft Entra Cloud Sync](sanitizadas/PILOTO-HIBRIDO-AD-ENTRA/README.md) · [Usuária e grupo sincronizados](sanitizadas/PILOTO-HIBRIDO-AD-ENTRA/README.md#escopo-e-validação) · [Recuperação do Cloud Sync após falha de rede](sanitizadas/PILOTO-HIBRIDO-AD-ENTRA/README.md#incidente-e-reteste)

### Governança e automação

| Prova individual | Resultado documentado |
|---|---|
| [Fim do acesso de um terceiro · IAM-004](sanitizadas/IAM-004/README.md) | Autenticação recusada no AD e bloqueio no Entra após o fim do vínculo. |
| [Conta de serviço e rotina financeira · IAM-005](sanitizadas/IAM-005/README.md) | Duas execuções, permissões verificadas e desativação da tarefa e da conta. |
| [Permissão individual redundante · IAM-008](sanitizadas/IAM-008/README.md) | A cadeia de grupos já atendia à leitura. A decisão simulada preservou a ACL. |
| [Recertificação e conferência final no AD · IAM-010](sanitizadas/IAM-010/README.md) | Decisões por associação e oito vínculos conformes no recorte final do AD. |

[Decisões sobre 15 associações](sanitizadas/IAM-010/08-recertificacao-simulada.md) · [Conferência das permissões no AD](sanitizadas/IAM-010/conferencia-final-ad/README.md) · [Segregação de funções](sanitizadas/IAM-010/14-sod-resultado.md) · [Scripts e reprodução em PowerShell](../05-automacao/readme.md)

<a id="casos-complementares"></a>

## Acessos de emergência e convidados

| Caso | Propósito | Evidências |
|---|---|---|
| PROC-BG-001 | Validar acesso administrativo pelas contas de emergência e registrar limites de independência | [Contas, autenticação e operações por horário, com limpeza ao final](sanitizadas/PROC-BG-001/README.md) |
| REQ-GUEST-001 | Acompanhar convidado do convite ao encerramento | [Solicitação, aceite, bloqueio/revogação e estado final](sanitizadas/REQ-GUEST-001/README.md) |

## Fundamentos e exercícios próprios

- [AGDLP financeiro](sanitizadas/agdlp-financeiro/README.md) · configuração de grupos/ACL e testes com Felipe e Bruno.
- [Delegação de reset por OU](sanitizadas/delegacao-reset-ou/README.md) · operação permitida em Suporte e negada em Terceiros.
- [Preparação inicial da conta de serviço](sanitizadas/conta-servico/README.md) · estado histórico anterior à rotina do IAM-005.
- [ADUC indisponível](../06-troubleshooting/2026-09-11-aduc-rede-nat/README.md) · diagnóstico e recuperação do console.

<details>
<summary>Fontes históricas por identidade e data de coleta</summary>

- [Versões das fontes fictícias de RH](sanitizadas/fontes-rh/README.md).
- [Inventário AD de 18/09](sanitizadas/inventario-ad-2026-09-18/README.md).
- [Inventário e auditoria Entra de 22/09](sanitizadas/inventario-entra-2026-09-22/README.md).
- [Conferências Entra de 23/09](sanitizadas/inventario-entra-2026-09-23/README.md).
- [Comparação RH × Entra executada em 23/09](sanitizadas/reconciliacao-2026-09-23/README.md) · Carla e Gabriela. Os índices dos casos identificam as linhas relevantes para cada pessoa.

</details>

## Escopo e integridade

Laboratório com identidades de negócio fictícias e decisões simuladas. Os casos de convidado e emergência usam extratos com aliases e recortes textuais. Capturas originais desses casos, credenciais, tokens e exportações integrais ficam privados. As provas têm as datas das coletas originais e seu escopo está indicado em cada caso.

[Voltar ao portfólio](../README.md)

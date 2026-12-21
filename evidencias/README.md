# Evidências por assunto

[Produto e dados](#produto-e-dados) · [Engenharia CIAM](#engenharia-ciam) · [Investigações IAM](#investigações-iam) · [Ciclo de vida](#ciclo-de-vida-jml) · [Entra ID e Flask](#autenticação-corporativa) · [Identidade híbrida](#identidade-híbrida) · [Governança e automação](#governança-e-automação)

## CIAM-001 · Recuperação de acesso PJ

[Acompanhar a jornada do operador e as entregas pendentes](../00-CIAM-001/README.md)

### Produto e dados

| Pergunta | Evidência |
|---|---|
| Quem deve agir enquanto o operador espera? | [Texto inicial, proposta e roteiro de teste](../00-CIAM-001/provas/tela-de-espera.md) · Observação com participante pendente. |
| Como distinguir aprovação de acesso recuperado? | [Duas tentativas aprovadas com desfechos diferentes](../00-CIAM-001/provas/retomada.md) · Comparação de V01 e V02 no Flask. |
| Como medir a conclusão de login e recuperação? | [Definições das duas taxas](../00-CIAM-001/README.md#indicadores-da-jornada) · Análise em Excel e SQL pendente. |

### Engenharia CIAM

**Login no navegador** · [Fluxo OIDC com Keycloak](../00-CIAM-001/login-clientes/README.md) · [Login, sessão e leitura de A](../00-CIAM-001/login-clientes/README.md#extrato-sanitizado-do-login-e-de-l01) · [Situação de L01 a L04](../00-CIAM-001/login-clientes/README.md#resultados-no-navegador)

**Regras no Flask com sessões simuladas**

| Regra | Evidência |
|---|---|
| Vínculo empresarial | [Isolamento entre empresas e retirada de vínculo com a sessão ativa](../00-CIAM-001/provas/vinculo.md) |
| Alçada do representante | [Perda da permissão entre abrir e confirmar o pedido](../00-CIAM-001/provas/alcada.md) |
| Dispositivos | [Leitura no celular novo e revogação no antigo](../00-CIAM-001/provas/aparelhos.md) |
| Aprovação por pedido | [Teste de dois pedidos independentes em Python](../00-CIAM-001/recuperacao-pj/teste_aprovacao_por_pedido.py) |

[Matriz dos 12 testes](../00-CIAM-001/recuperacao-pj/README.md#matriz-de-testes) · [Saída de 20/12/2026](../00-CIAM-001/recuperacao-pj/rodada-02.txt) · [Como reproduzir](../00-CIAM-001/recuperacao-pj/README.md#como-reproduzir) · [Executor em Python](../00-CIAM-001/recuperacao-pj/reproduzir.py)

<a id="tickets-iam"></a>

## IAM corporativo

A [fila dos 11 tickets](../00-operacao-itsm/05-fila-tickets.md) reúne as decisões e os procedimentos. Cada número nas tabelas abre a prova do respectivo caso.

### Investigações IAM

| Caso | Pergunta investigada |
|---|---|
| [IAM-006 · Autenticação no Entra](sanitizadas/IAM-006/README.md) | Por que a senha foi aceita e o login interrompido? [Registro posterior no ServiceNow](sanitizadas/IAM-006/servicenow/README.md) |
| [IAM-009 · Retirada de acesso](sanitizadas/IAM-009/README.md) | O que mudou entre a conexão SMB aberta e a nova conexão? |
| [IAM-007 · MFA](sanitizadas/IAM-007/README.md) | Que registros distinguem cadastro, disponibilidade e uso do método? |

### Ciclo de vida (JML)

| Caso | Pergunta investigada |
|---|---|
| [IAM-001 · Provisionamento](sanitizadas/IAM-001/README.md) | Felipe recebeu a conta e o grupo previstos? |
| [IAM-011 · Admissão](sanitizadas/IAM-011/README.md) | A conta de Ana permaneceu bloqueada até a ativação? |
| [IAM-002 · Transferência](sanitizadas/IAM-002/README.md) | Gabriela perdeu o acesso antigo ao passar para o Financeiro? |
| [IAM-003 · Desligamento](sanitizadas/IAM-003/README.md) | A conta de Carla foi bloqueada e a nova entrada recusada? |

### Autenticação corporativa

[Microsoft Entra ID e Flask](../00-CIAM-001/autenticacao-e-autorizacao/README.md) · [Fluxo OIDC e sessão](../00-CIAM-001/autenticacao-e-autorizacao/README.md#login-e-sessão) · [Mesma rota, leitura autorizada e negada](../00-CIAM-001/autenticacao-e-autorizacao/README.md#mesma-leitura-duas-decisões)

### Identidade híbrida

[Piloto Active Directory e Microsoft Entra Cloud Sync](sanitizadas/PILOTO-HIBRIDO-AD-ENTRA/README.md) · [Escopo e validação](sanitizadas/PILOTO-HIBRIDO-AD-ENTRA/README.md#escopo-e-validação) · [Falha de rede e reteste](sanitizadas/PILOTO-HIBRIDO-AD-ENTRA/README.md#incidente-e-reteste)

### Governança e automação

| Caso | Pergunta investigada |
|---|---|
| [IAM-004 · Terceiro](sanitizadas/IAM-004/README.md) | Qual foi o efeito do fim do prazo de Diego no AD e no Entra? |
| [IAM-005 · Conta de serviço](sanitizadas/IAM-005/README.md) | A rotina executou com os acessos previstos e foi desativada? |
| [IAM-008 · Permissão direta](sanitizadas/IAM-008/README.md) | O acesso por grupo já atendia à necessidade? |
| [IAM-010 · Governança](sanitizadas/IAM-010/README.md) | Quais associações foram mantidas, investigadas ou removidas? |

[Recertificação](sanitizadas/IAM-010/08-recertificacao-simulada.md) · [Reconciliação no AD](sanitizadas/IAM-010/conferencia-final-ad/README.md) · [Segregação de funções](sanitizadas/IAM-010/14-sod-resultado.md) · [Scripts e reprodução em PowerShell](../05-automacao/readme.md)

## Casos complementares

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

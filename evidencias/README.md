# Evidências de produto e de controle de acesso

**Comece pela dúvida que trouxe você até aqui.** Se o cliente trocou de celular, siga a [jornada de recuperação](../00-CIAM-001/README.md) para relacionar cada tela à decisão do servidor. Se uma conta corporativa perdeu ou conservou um acesso, [investigue a operação que a pessoa tentou realizar](investigacao-iam.md).

As tabelas indicam onde abrir a prova e o que comparar. Os casos usam identidades e dados de negócio fictícios. Os registros técnicos correspondem ao ambiente e à data indicados em cada prova.

## CIAM-001 · Recuperação de acesso PJ

Para acompanhar a visão do cliente, [experimente o protótipo no navegador](../00-CIAM-001/01-produto-e-experiencia/prototipo/README.md). Para conferir uma decisão no servidor, [localize os testes de autorização por etapa](#engenharia-ciam).

### Produto e dados

| O que abrir | O que procurar na prova |
|---|---|
| [Jornada do operador após trocar de celular](../00-CIAM-001/01-produto-e-experiencia/README.md) | Quem age no celular, quem aprova no computador e quando o acesso volta. |
| [Tela de espera · texto inicial e proposta](../00-CIAM-001/01-produto-e-experiencia/prototipo/README.md#espera) | Compare os botões e a orientação sobre o representante. [Transcrição das duas versões](../00-CIAM-001/provas/tela-de-espera.md). |
| [Teste automatizado das telas](../00-CIAM-001/01-produto-e-experiencia/prototipo/teste-navegacao.cjs) | Código dos 30 percursos de interface. A compreensão humana ainda precisa ser testada. |
| [Hipótese e critérios de aceite da nova mensagem](../00-CIAM-001/01-produto-e-experiencia/hipotese-e-reteste.md) | Qual observação justificaria mudar o texto ou investigar o bloqueio. |
| [Análise do texto sugerido pela IA](../00-CIAM-001/01-produto-e-experiencia/avaliacao-da-ia.md) | O que o botão promete, o que faz e o que falta para a decisão humana. |
| [Taxas de login e de recuperação](../00-CIAM-001/02-dados-e-desempenho/README.md) | Numerador, denominador, prazo e cuidados para evitar contagem duplicada. |
| [Pedidos aprovados sem retomada registrada](../00-CIAM-001/02-dados-e-desempenho/aprovacoes-sem-retomada.md) | Como distinguir falha de verificação de ausência de registro no [CSV de quatro tentativas fictícias](../00-CIAM-001/02-dados-e-desempenho/tentativas.csv). |

**Próximas entregas.** No [plano de validação](../00-CIAM-001/README.md#próximos-testes-da-jornada-pj), veja como a observação do cliente e os testes de acesso vão orientar a escolha da próxima melhoria. A [comparação no Excel](../00-CIAM-001/02-dados-e-desempenho/README.md#excel) vai localizar a variação das taxas. A [conferência em SQL](../00-CIAM-001/02-dados-e-desempenho/README.md#sql) vai identificar os pedidos que explicam os números. O [roteiro do PowerPoint](../00-CIAM-001/03-comunicacao-executiva/README.md) mostra qual decisão levar à liderança.

### Engenharia CIAM

**[12 cenários no Flask local · esperado e observado](../00-CIAM-001/recuperacao-pj/README.md#matriz-de-testes)** · Isolar as regras do servidor com sessões simuladas, sem login pelo Keycloak.

Escolha a regra para entender o efeito na jornada. Abra o registro para conferir a resposta e use o código para localizar a condição avaliada.

| Regra e impacto para o operador | Registro no Flask local | Código Python |
|---|---|---|
| [Isolamento entre empresas e perda de vínculo](../00-CIAM-001/04-engenharia-iam-ciam/autorizacao-por-empresa.md) | [Leitura por empresa · L01–L04](../00-CIAM-001/provas/vinculo.md) | [Consulta ao vínculo atual](../00-CIAM-001/recuperacao-pj/primeiro_teste.py#L25-L47) |
| [Alçada no momento da aprovação](../00-CIAM-001/04-engenharia-iam-ciam/alcada-na-confirmacao.md) | [Tentativas de aprovação · A01–A04](../00-CIAM-001/provas/alcada.md) | [Abertura e confirmação do pedido](../00-CIAM-001/recuperacao-pj/teste_aprovacao.py#L19-L51) |
| [Troca de celular e acesso no aparelho antigo](../00-CIAM-001/04-engenharia-iam-ciam/troca-de-aparelho.md) | [Leituras antes e depois · D01](../00-CIAM-001/provas/aparelhos.md) | [Comparação de duas sessões](../00-CIAM-001/recuperacao-pj/primeiro_teste.py#L128-L157) |
| [Retomada e uso único do pedido](../00-CIAM-001/04-engenharia-iam-ciam/recuperacao-e-uso-unico.md) | [Estados do pedido · V01–V03](../00-CIAM-001/provas/retomada.md) | [Primeira leitura](../00-CIAM-001/recuperacao-pj/teste_verificacao.py#L46-L59) · [Pedidos independentes](../00-CIAM-001/recuperacao-pj/teste_aprovacao_por_pedido.py#L42-L71) |

Para verificar a reprodução, [localize o código pelo ID](../00-CIAM-001/recuperacao-pj/README.md#codigo-completo), [execute os cenários escolhidos](../00-CIAM-001/recuperacao-pj/README.md#como-reproduzir) e [compare a saída com a rodada de referência](../00-CIAM-001/recuperacao-pj/rodada-02.txt).

**[Do protótipo ao teste com Keycloak](../00-CIAM-001/04-engenharia-iam-ciam/README.md#keycloak)** · Conferir a leitura entre empresas e após perda de vínculo. Ver também as simulações opcionais de troca de celular e aprovação pelo representante.

- [Fluxo OIDC e decisão de leitura](../00-CIAM-001/04-engenharia-iam-ciam/arquitetura-oidc.md) · Identificar as responsabilidades do navegador, do Flask e do Keycloak.
- [Acesso ao relatório após o login · L01 a L04](../00-CIAM-001/login-clientes/README.md#resultados-no-navegador) · Conferir a identidade da sessão e o conteúdo de cada resposta.
- [Reteste das rotas com sessão preparada](../00-CIAM-001/login-clientes/README.md#reteste-local) · Comparar a sessão e o relatório antes e depois da retirada do vínculo.

<a id="tickets-iam"></a>

## IAM corporativo

**[Investigar pelo sintoma](investigacao-iam.md)** · Localizar a falha no login, na autorização ou na retirada de acesso. A [fila dos 11 tickets](../00-operacao-itsm/05-fila-tickets.md) reúne decisões e procedimentos.

### Investigações IAM

| Prova individual | Objetivo |
|---|---|
| [Diagnóstico de login interrompido · IAM-006](sanitizadas/IAM-006/README.md) | Correlacionar os eventos da entrada e verificar a recuperação. [Documentação posterior no ServiceNow](sanitizadas/IAM-006/servicenow/README.md). |
| [Remoção de grupo com sessão SMB aberta · IAM-009](sanitizadas/IAM-009/README.md) | Comparar a mesma leitura na conexão aberta, após a reconexão e depois da restauração. |
| [Cadastro e uso de MFA · IAM-007](sanitizadas/IAM-007/README.md) | Distinguir o cadastro de um método, sua disponibilidade e o uso durante a autenticação. |

### Ciclo de vida (JML)

| Prova individual | Objetivo |
|---|---|
| [Criação de conta e inclusão em grupo no Entra · IAM-001](sanitizadas/IAM-001/README.md) | Conferir se a conta e o grupo atribuídos correspondem à matrícula e à função previstas. |
| [Admissão e ativação com MFA · IAM-011](sanitizadas/IAM-011/README.md) | Validar o acesso antes da admissão e após a ativação com autenticação multifator. |
| [Mudança de área e retirada do acesso anterior · IAM-002](sanitizadas/IAM-002/README.md) | Comparar o acesso ao recurso anterior com a leitura e a criação de arquivos na nova área. |
| [Desligamento e tentativa de nova entrada · IAM-003](sanitizadas/IAM-003/README.md) | Conferir o bloqueio, as associações a grupos e a tentativa de nova entrada após o desligamento. |

### Autenticação corporativa

No [teste corporativo com Entra ID e Flask](../00-CIAM-001/autenticacao-e-autorizacao/README.md), siga a [criação da sessão após o login](../00-CIAM-001/autenticacao-e-autorizacao/README.md#login-e-sessão) e depois [compare o que duas contas recebem na mesma rota](../00-CIAM-001/autenticacao-e-autorizacao/README.md#mesma-leitura-duas-decisões). A comparação separa a entrada no aplicativo da permissão para ler o relatório.

### Identidade híbrida

No [piloto de sincronização entre AD e Entra](sanitizadas/PILOTO-HIBRIDO-AD-ENTRA/README.md), confira [quem deveria entrar no escopo](sanitizadas/PILOTO-HIBRIDO-AD-ENTRA/README.md#escopo-e-validação) e [como verificar a atualização no destino após uma falha de rede](sanitizadas/PILOTO-HIBRIDO-AD-ENTRA/README.md#incidente-e-reteste).

### Governança e automação

| Prova individual | Objetivo |
|---|---|
| [Fim do acesso de um terceiro · IAM-004](sanitizadas/IAM-004/README.md) | Verificar no AD e no Entra se a data de encerramento do contrato foi respeitada. |
| [Conta de serviço e rotina financeira · IAM-005](sanitizadas/IAM-005/README.md) | Testar as permissões de execução da rotina e conferir a desativação da tarefa e da conta. |
| [Pedido de permissão individual · IAM-008](sanitizadas/IAM-008/README.md) | Investigar se a associação a grupos já atende à solicitação de leitura. |
| [Recertificação e conferência final no AD · IAM-010](sanitizadas/IAM-010/README.md) | Relacionar as decisões de revisão com a situação observada nos grupos do AD. |

Acompanhe [as decisões sobre 15 associações](sanitizadas/IAM-010/08-recertificacao-simulada.md) e [compare o resultado com os grupos coletados no AD](sanitizadas/IAM-010/conferencia-final-ad/README.md). No exercício de [segregação de funções](sanitizadas/IAM-010/14-sod-resultado.md), verifique se dois direitos juntos criam um conflito. A [seleção de scripts PowerShell](../05-automacao/readme.md) indica o que é possível reproduzir com os arquivos públicos.

<a id="casos-complementares"></a>

## Acessos de emergência e convidados

| Caso | Propósito | Evidências |
|---|---|---|
| PROC-BG-001 | Validar acesso administrativo pelas contas de emergência e registrar limites de independência | [Contas, autenticação e operações por horário, com limpeza ao final](sanitizadas/PROC-BG-001/README.md) |
| REQ-GUEST-001 | Acompanhar convidado do convite ao encerramento | [Solicitação, aceite, bloqueio/revogação e estado final](sanitizadas/REQ-GUEST-001/README.md) |

## Fundamentos e exercícios próprios

- [AGDLP financeiro](sanitizadas/agdlp-financeiro/README.md) · configuração de grupos/ACL e testes com Felipe e Bruno.
- [Delegação de reset por OU](sanitizadas/delegacao-reset-ou/README.md) · comparar o alcance da delegação em Suporte e Terceiros.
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

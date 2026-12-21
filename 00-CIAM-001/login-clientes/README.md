# Login de clientes · Keycloak e autorização por empresa no Flask

**Que parte do acesso foi realmente observada após o login?** Para decidir se o operador precisa entrar de novo ou revisar uma permissão com a empresa, acompanhe duas consultas. A primeira identifica quem está na sessão. A segunda pede o relatório de uma empresa específica. A tabela separa as observações no navegador dos testes com sessão preparada.

**O Operador A entrou pelo Keycloak e leu o relatório da Empresa A.** No relatório da Empresa B, B recebeu `200` e A recebeu `403`. Os registros de navegador dessas duas consultas ainda são parciais.

Compare [o que o navegador exibiu após o login](#resultados-no-navegador) com [o que as mesmas rotas fizeram em sessões preparadas](#reteste-local). O [roteiro de reteste](#próxima-verificação) identifica as lacunas que ainda impedem concluir a investigação integrada.

**Para Produto.** Se a sessão identifica o operador e a recusa aparece ao abrir o relatório, investigar a autorização daquele recurso antes de pedir um novo login. O indicador de entrada e o de recuperação medem etapas diferentes.

## Resultados no navegador

**16/12/2026 · Login OpenID Connect (OIDC) com contas fictícias.** O Keycloak autentica no realm `ciam-lab`. O Flask consulta permissões, vínculos e aparelhos em um cadastro simulado.

| Cenário e expectativa | O que foi observado no navegador e no servidor |
|---|---|
| Antes do login · `401` | **Parcial.** A página informou que a sessão estava ausente. Falta registrar o status HTTP de `/sessao`. |
| Login · sessão de A | **Comprovado.** A página exibiu `operador-a` e o emissor. O servidor registrou a criação da sessão e o `200`. |
| L01 · A pode ler A | **Comprovado.** A tela mostrou `Relatorio A - Empresa A`. O servidor registrou duas leituras com `200`. |
| L02 · B pode ler B | **Parcial.** Status `200` anotado. Falta preservar o conteúdo da resposta. |
| L03 · A não pode ler B | **Parcial.** Status `403` anotado. Faltam o corpo sanitizado e o motivo interno da recusa. |
| L04 · A perde o vínculo e a leitura, mantendo a sessão | **Pendente.** Repetir a retirada do vínculo após a entrada pelo Keycloak. |

As rotas de leitura são `/relatorios/relatorio-a` em L01 e L04 e `/relatorios/relatorio-b` em L02 e L03.

### Extrato sanitizado do login e de L01

Horário local de 16/12/2026. As duas últimas linhas registram o status. A identificação do relatório vem da observação no navegador.

```text
15:47:24.524  ID token validado. Sessão local criada.
15:47:24.539  GET /sessao: 200 com sessão autenticada.
15:48:38.826  Leitura com sessão OIDC: HTTP 200.
15:49:10.970  Leitura com sessão OIDC: HTTP 200.
```

## Onde o acesso é decidido

[Ver o fluxo OIDC e a decisão de leitura, com setas por etapa](../04-engenharia-iam-ciam/arquitetura-oidc.md)

**Para Engenharia.** Após a validação do ID token pela Authlib, o Flask guarda a identidade na sessão do servidor. A cada leitura, associa `iss` e `sub` a um operador interno. O nome exibido na tela serve para apresentação.

```python
# Trecho da rota de leitura da aplicação OIDC, com dados de configuração omitidos.
chave = (identidade.get("iss"), identidade.get("sub"))
operador = operadores_por_identidade.get(chave)
if operador is None:
    app.logger.info("Leitura negada: identidade OIDC sem associação.")
    return Response("Leitura negada.", status=403, mimetype="text/plain")
```

Uma identidade sem associação e um operador sem vínculo podem receber o mesmo `403`. O motivo fica no servidor. Para o operador associado, a regra consulta a empresa do recurso, a permissão de leitura, o vínculo atual e o aparelho.

[Conferir a regra de vínculo em Python na simulação local](../04-engenharia-iam-ciam/autorizacao-por-empresa.md#codigo) · [Comparar com o login corporativo pelo Entra](../autenticacao-e-autorizacao/README.md#mesma-leitura-duas-decisões)

## Reteste local

**20/12/2026 · Rotas do Flask com sessão preparada.** O cliente de testes inseriu identidades fictícias na sessão da aplicação que integra o Keycloak. Assim foi possível alterar apenas o vínculo e observar a decisão do Flask. Esta execução dispensou o login pelo provedor.

| Condição | Resultado verificado nas rotas locais |
|---|---|
| Sem identidade | `/sessao` e a leitura de A responderam `401`. |
| L01 e L02 | Cada operador recebeu `200` e o conteúdo da própria empresa. |
| L03 | A solicitou B. A resposta foi `403`, com o corpo exato `Leitura negada.` e registro interno de ausência de vínculo ativo com a empresa do recurso. |
| L04 antes | A sessão identificou A com `200`. O Relatório A retornou `200` e `Relatorio A - Empresa A`. |
| L04 depois | Apenas o vínculo de A com a Empresa A foi inativado na simulação. A leitura retornou `403` e `Leitura negada.`. O log indicou ausência de vínculo ativo. A consulta a `/sessao` continuou em `200` para A e o identificador da sessão permaneceu igual. |

**Limite da evidência.** A tabela resume o teste das rotas locais. O executor público da matriz de recuperação usa sessões simuladas e não reproduz a consulta a `/sessao`. O resultado acima não comprova revogação de tokens, encerramento de SSO ou bloqueio físico de aparelho.

## Próxima verificação

O objetivo é verificar se a decisão vista no Flask local se repete com a sessão criada pelo login. Isso ajuda o suporte a distinguir quando orientar nova entrada e quando pedir que a empresa confira o vínculo.

A primeira leitura autorizada (L01) serve de referência para o reteste. Três verificações prioritárias continuam abertas. [Ver como os demais casos se dividem entre prioridade e extensões](../04-engenharia-iam-ciam/README.md#keycloak).

- **Antes da entrada.** Registrar o status HTTP de `/sessao` sem uma sessão ativa.
- **Comparar dois operadores no mesmo Relatório B · L02 e L03.** Usar duas sessões distintas para pedir o mesmo Relatório B. Conferir o conteúdo de B na resposta permitida. Para A, conferir a ausência de conteúdo protegido e identificar a regra no log interno.
- **Retirar o vínculo durante a sessão · L04.** Confirmar A em `/sessao` e ler o Relatório A. Manter sessão, operador, aparelho, permissão e recurso. Inativar apenas o vínculo empresarial e repetir as duas consultas sem novo login. Se a sessão cair ou o motivo da recusa for outro, a comparação é inconclusiva. Restaurar o vínculo e confirmar a leitura ao final.
- **Evidência.** Registrar horário com fuso, método, rota sem parâmetros, status, corpo sanitizado e motivo. Não publicar credenciais, identificadores de sessão ou URLs de retorno completas.

[Conferir os 12 testes locais](../recuperacao-pj/README.md) · [Simulações ligadas às telas do protótipo](../04-engenharia-iam-ciam/README.md#keycloak) · [Voltar à jornada PJ](../README.md) · [Voltar ao portfólio](../../README.md#keycloak)

# O que o login pelo Keycloak já comprovou no navegador?

[Base técnica](../../../README.md#autenticacao) · **Autenticação** · `Planejado` L02, L03 e L04

**O operador A entrou e leu o relatório da própria empresa (L01).** No relatório da Empresa B, B recebeu `200` e A recebeu `403`, mas esses registros ainda são parciais (L02 e L03). A retirada do vínculo com a sessão aberta (L04) ainda falta.

**Para Produto,** se a sessão já identifica o operador e a recusa aparece só ao abrir o relatório, o caminho é investigar a permissão antes de pedir outro login.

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

Depois que a Authlib valida o ID token, o Flask guarda a identidade na sessão do servidor. A cada leitura, associa `iss` e `sub` a um operador interno. O nome exibido na tela é só apresentação. O caminho completo está nos [diagramas do login e da decisão](../arquitetura-oidc.md).

```python
# Trecho da rota de leitura da aplicação OIDC, com dados de configuração omitidos.
chave = (identidade.get("iss"), identidade.get("sub"))
operador = operadores_por_identidade.get(chave)
if operador is None:
    app.logger.info("Leitura negada: identidade OIDC sem associação.")
    return Response("Leitura negada.", status=403, mimetype="text/plain")
```

Uma identidade sem associação e um operador sem vínculo podem receber o mesmo `403`. O motivo fica no servidor. Para o operador associado, a regra consulta a [empresa do relatório, a permissão, o vínculo e o aparelho](../autorizacao-por-empresa.md).

## Reteste local

**20/12/2026 · As mesmas rotas do Flask, com sessão preparada.** O cliente de testes inseriu identidades fictícias na sessão, sem passar pelo login. Assim foi possível mudar só o vínculo e observar a decisão.

| Condição | Resultado verificado nas rotas locais |
|---|---|
| Sem identidade | `/sessao` e a leitura de A responderam `401`. |
| L01 e L02 | Cada operador recebeu `200` e o conteúdo da própria empresa. |
| L03 | A solicitou B. A resposta foi `403`, com o corpo exato `Leitura negada.` e registro interno de ausência de vínculo ativo com a empresa do recurso. |
| L04 antes | A sessão identificou A com `200`. O Relatório A retornou `200` e `Relatorio A - Empresa A`. |
| L04 depois | Apenas o vínculo de A com a Empresa A foi inativado na simulação. A leitura retornou `403` e `Leitura negada.`. O log indicou ausência de vínculo ativo. A consulta a `/sessao` continuou em `200` para A e o identificador da sessão permaneceu igual. |

**Limite da evidência.** A tabela resume o teste das rotas locais. O executor público da matriz de recuperação usa sessões simuladas e não reproduz a consulta a `/sessao`. O resultado acima não comprova revogação de tokens, encerramento de SSO ou bloqueio físico de aparelho.

## Próxima verificação

**A decisão vista no Flask local se repete com a sessão criada pelo login?** A resposta ajuda o suporte a distinguir quando orientar nova entrada e quando pedir que a empresa confira o vínculo. L01 serve de referência, e o [plano de testes](../README.md#keycloak) mostra as prioridades e as extensões.

- **Antes da entrada.** Registrar o status HTTP de `/sessao` sem uma sessão ativa.
- **Comparar dois operadores no mesmo Relatório B · L02 e L03.** Usar duas sessões distintas para pedir o mesmo Relatório B. Conferir o conteúdo de B na resposta permitida. Para A, conferir a ausência de conteúdo protegido e identificar a regra no log interno.
- **Retirar o vínculo durante a sessão · L04.** Confirmar A em `/sessao` e ler o Relatório A. Manter sessão, operador, aparelho, permissão e recurso. Inativar apenas o vínculo empresarial e repetir as duas consultas sem novo login. Se a sessão cair ou o motivo da recusa for outro, a comparação é inconclusiva. Restaurar o vínculo e confirmar a leitura ao final.
- **Evidência.** Registrar horário com fuso, método, rota sem parâmetros, status, corpo sanitizado e motivo. Não publicar credenciais, identificadores de sessão ou URLs de retorno completas.

**Continue:** [os 12 testes locais](../testes-de-acesso/README.md) · [o login corporativo pelo Entra](../../../iam-corporativo/autenticacao-e-autorizacao/README.md) · [voltar ao portfólio](../../../README.md#keycloak)

# CIAM-001 · Quem entrou pode ler o relatório desta empresa?

**O Keycloak autenticou o Operador A e o Flask entregou o Relatório A.** No mesmo recurso da Empresa B, o navegador mostrou `200` para B e `403` para A. A diferença está na leitura, depois do login. Para atribuir o bloqueio de A a uma regra específica no navegador, ainda falta conferir o corpo da resposta e o motivo interno.

[Resultados no navegador](#resultados-no-navegador) · [Reteste local](#reteste-local) · [Próxima verificação](#próxima-verificação) · [Jornada PJ](../README.md)

## Resultados no navegador

**16/12/2026.** Laboratório local com contas fictícias, cliente Flask e Keycloak no realm `ciam-lab`. As permissões, os vínculos empresariais e os aparelhos vêm de um cadastro simulado. O login OIDC ocorreu no navegador. A recuperação completa de um aparelho não foi executada nessa sessão.

| Teste | Esperado | Observado e alcance da evidência |
|---|---|---|
| Visita a `/sessao` antes do login | `401` sem identidade | O navegador exibiu “Sessão Flask ausente. Acesse / para entrar.” O status é o previsto no código. Não houve registro independente do número nessa visita. |
| Login e retorno a `/sessao` | `200` com a identidade de A | O navegador mostrou `operador-a` e o emissor do realm. O servidor registrou a criação da sessão e o `200`. |
| L01 · A lê `/relatorios/relatorio-a` | `200` e conteúdo de A | O navegador mostrou `Relatorio A - Empresa A`. O log registrou duas leituras com `200`. |
| L02 · B lê `/relatorios/relatorio-b` | `200` e conteúdo de B | Status `200` informado no teste. O corpo da resposta não foi preservado. |
| L03 · A lê `/relatorios/relatorio-b` | `403` sem conteúdo de B | Status `403` informado no teste. Faltam o corpo sanitizado e o motivo interno dessa execução. |
| L04 · A perde o vínculo com A na mesma sessão | Sessão reconhecida e leitura negada após a mudança | Pendente no navegador. O resultado automatizado aparece separadamente abaixo. |

### Extrato sanitizado do login e de L01

Horário local de 16/12/2026. As duas últimas linhas registram o status. A identificação do relatório vem da observação no navegador.

```text
15:47:24.524  ID token validado. Sessão local criada.
15:47:24.539  GET /sessao: 200 com sessão autenticada.
15:48:38.826  Leitura com sessão OIDC: HTTP 200.
15:49:10.970  Leitura com sessão OIDC: HTTP 200.
```

## Onde o acesso é decidido

```mermaid
sequenceDiagram
    participant N as Navegador
    participant F as Flask
    participant K as Keycloak
    participant C as Cadastro simulado
    N->>F: GET /login
    F-->>N: 302 para o provedor
    N->>K: Pedido OIDC com desafio PKCE
    K-->>N: Redirecionamento após autenticação
    N->>F: Callback com código e state
    F->>K: Troca do código com verificador PKCE
    K-->>F: Tokens
    F->>F: Valida o ID token e cria a sessão
    F-->>N: Redireciona para /sessao
    N->>F: GET do relatório com cookie de sessão
    F->>C: Consulta operador, empresa, permissão, vínculo e aparelho
    C-->>F: Condições atuais da leitura
    F-->>N: 200 com relatório ou 403 sem conteúdo protegido
```

O diagrama representa o fluxo configurado. A troca pelo endpoint de tokens ocorre entre servidores. O navegador recebe o identificador da sessão local. O cadastro é uma estrutura de dados no laboratório, representada à parte para mostrar a decisão.

O Flask associa o par `iss` e `sub` da identidade validada a um operador interno. A empresa vem do cadastro do relatório solicitado. A cada leitura, a aplicação confere o papel de leitor, o vínculo ativo com essa empresa e o aparelho autorizado. Uma identidade sem associação também pode gerar `403`. Por isso, o status sozinho não identifica a causa.

## Reteste local

**20/12/2026 · Sessões preparadas pelo cliente de testes do Flask.** Duas verificações distintas passaram.

1. A [matriz pública](../recuperacao-pj/README.md#como-reproduzir) passou nos 12 cenários. Para repetir apenas os quatro casos de leitura, use `python reproduzir.py L01 L02 L03 L04` no ambiente da matriz.
2. Nas rotas da aplicação local que integra o Keycloak, o teste preparou identidades fictícias diretamente na sessão. A tabela abaixo resume essa execução adicional. O executor público do item 1 não executa o login nem consulta `/sessao` dessa aplicação.

| Condição | Resultado verificado nas rotas locais |
|---|---|
| Sem identidade | `/sessao` e a leitura de A responderam `401`. |
| L01 e L02 | Cada operador recebeu `200` e o conteúdo da própria empresa. |
| L03 | A solicitou B. A resposta foi `403`, com o corpo exato `Leitura negada.` e registro interno de ausência de vínculo ativo com a empresa do recurso. |
| L04 antes | A sessão identificou A com `200`. O Relatório A retornou `200` e `Relatorio A - Empresa A`. |
| L04 depois | Apenas o vínculo de A com a Empresa A foi inativado na simulação. A leitura retornou `403` e `Leitura negada.`. O log indicou ausência de vínculo ativo. A consulta a `/sessao` continuou em `200` para A e o identificador da sessão permaneceu igual. |

O reteste das rotas confirmou a decisão do Flask com sessão preparada. Não houve nova autenticação no Keycloak. O resultado não comprova revogação de token, encerramento de SSO ou bloqueio físico de aparelho.

## Próxima verificação

- **L02 e L03.** Usar duas sessões distintas para pedir o mesmo Relatório B. Conferir o conteúdo de B na resposta permitida. Para A, conferir a ausência de conteúdo protegido e identificar a regra no log interno.
- **L04.** Confirmar A em `/sessao` e ler o Relatório A. Manter sessão, operador, aparelho, permissão e recurso. Inativar apenas o vínculo empresarial e repetir as duas consultas sem novo login. Se a sessão cair ou o motivo da recusa for outro, a comparação é inconclusiva.
- **Evidência.** Registrar horário com fuso, método, rota sem parâmetros, status, corpo sanitizado e motivo. Não publicar credenciais, identificadores de sessão ou URLs de retorno completas.

### O que muda na recuperação do aparelho?

L04 testa o direito de ler um recurso durante uma sessão aberta. Na [matriz de recuperação](../recuperacao-pj/README.md#matriz-de-testes), D01 muda a autorização do aparelho e A02 retira a alçada do representante entre a abertura e a confirmação. A perda do vínculo do **operador** entre a aprovação da troca e a retomada seria outro cenário.

**Impacto para Produto.** Uma leitura negada após o login deve ser classificada na etapa de autorização. Na recuperação, a aprovação do representante é uma etapa intermediária. A conclusão exige a retomada efetiva no aparelho novo segundo a regra da jornada.

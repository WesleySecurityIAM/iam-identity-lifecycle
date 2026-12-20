# Login de clientes · Keycloak e autorização por empresa no Flask

**O Operador A entrou pelo Keycloak e leu o relatório da Empresa A.** No relatório da Empresa B, B recebeu `200` e A recebeu `403`. Os registros de navegador dessas duas consultas ainda são parciais.

[Provas no navegador](#resultados-no-navegador) · [Arquitetura](#onde-o-acesso-é-decidido) · [Teste das rotas sem login](#reteste-local) · [Pendências](#próxima-verificação)

## Resultados no navegador

**16/12/2026 · Login OpenID Connect (OIDC) com contas fictícias.** O Keycloak autentica no realm `ciam-lab`. O Flask consulta permissões, vínculos e aparelhos em um cadastro simulado.

| Teste | Esperado | Evidência disponível | Situação |
|---|---|---|---|
| Antes do login · `/sessao` | `401` sem identidade | A página mostrou “Sessão Flask ausente. Acesse / para entrar.” O código prevê `401`. Falta o registro HTTP dessa visita. | Parcial |
| Login e retorno a `/sessao` | `200` e identidade de A | O navegador exibiu `operador-a` e o emissor do realm. O servidor registrou a criação da sessão e o `200`. | Comprovado |
| L01 · A lê `/relatorios/relatorio-a` | `200` com relatório A | A tela mostrou `Relatorio A - Empresa A`. O servidor registrou duas leituras com `200`. | Comprovado |
| L02 · B lê `/relatorios/relatorio-b` | `200` com relatório B | Status `200` anotado. Falta preservar o conteúdo da resposta. | Parcial |
| L03 · A pede o mesmo relatório B | `403` sem relatório | Status `403` anotado. Faltam o corpo sanitizado e o motivo interno da decisão. | Parcial |
| L04 · A perde o vínculo com a Empresa A | Sessão de A mantida, leitura negada | A retirada do vínculo ainda precisa ser testada na sessão criada pelo login OIDC. | Pendente |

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

- **Antes da entrada.** Registrar o status HTTP de `/sessao` sem uma sessão ativa.
- **L02 e L03.** Usar duas sessões distintas para pedir o mesmo Relatório B. Conferir o conteúdo de B na resposta permitida. Para A, conferir a ausência de conteúdo protegido e identificar a regra no log interno.
- **L04.** Confirmar A em `/sessao` e ler o Relatório A. Manter sessão, operador, aparelho, permissão e recurso. Inativar apenas o vínculo empresarial e repetir as duas consultas sem novo login. Se a sessão cair ou o motivo da recusa for outro, a comparação é inconclusiva.
- **Evidência.** Registrar horário com fuso, método, rota sem parâmetros, status, corpo sanitizado e motivo. Não publicar credenciais, identificadores de sessão ou URLs de retorno completas.

[Voltar ao portfólio](../../README.md#keycloak)

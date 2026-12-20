# CIAM-001 · Recuperação de acesso PJ após troca de aparelho

**Em andamento · 20/12/2026.** Um operador troca de celular. Quem precisa liberar a próxima etapa e como saber se o acesso voltou? No laboratório, o pedido só termina quando o operador consegue abrir o relatório no novo aparelho após a verificação.

| Assunto | O que já foi observado | Onde conferir |
|---|---|---|
| Recuperação e autorização | 12 de 12 cenários passaram no Flask local com sessões e dados simulados. | [Matriz e resultados](recuperacao-pj/README.md#matriz-de-testes) · [Reprodução](recuperacao-pj/README.md#como-reproduzir) |
| Login de clientes | O Keycloak autenticou A e o Flask entregou o relatório de A. L02 e L03 têm registros parciais. L04 aguarda o teste no navegador. | [Resultados por teste](login-clientes/README.md#resultados-no-navegador) · [Diagrama](login-clientes/README.md#onde-o-acesso-é-decidido) |
| Experiência do operador | A leitura guiada levou à separação entre consultar o andamento e continuar a recuperação. Falta testar com participante. | [Estados e ações da tela](recuperacao-pj/README.md#decisão-de-produto) |
| Indicadores | Regras de contagem definidas. Cálculos em Excel e SQL pendentes. | [Definições e plano de análise](#indicadores-da-jornada) |

## Problema e hipótese

Enquanto aguarda liberação, o operador pode interpretar “Continuar recuperação” como uma ação disponível. A hipótese é que mostrar **o estado do pedido, quem deve agir e a próxima ação** ajude a pessoa a saber quando voltar. A leitura guiada gerou uma proposta de texto. O efeito dessa mudança ainda precisa ser observado.

### Referências públicas e escolhas do laboratório

O Itaú Empresas descreve [perfis com permissões distintas](https://www.itau.com.br/atendimento-itau/para-empresas/acessos/quais-sao-os-tipos-de-clientes-que-possuem-acesso-aos-canais-digitais), a [liberação do iToken do operador pelo representante legal em computador habilitado](https://www.itau.com.br/atendimento-itau/para-empresas/itoken/quais-sao-os-tipos-de-itoken-e-como-faco-o-cadastro) e a [necessidade de alçada para liberar o iToken](https://www.itau.com.br/atendimento-itau/para-empresas/itoken/consigo-gerenciar-todos-os-aplicativos-e-itokens-nos-computadores-habilitados).

O laboratório usa alçada simples e contas fictícias. A verificação simulada após aprovação, a revogação do aparelho antigo, o uso único do pedido e a primeira leitura como medida de conclusão são escolhas deste exercício. O projeto não reproduz a arquitetura interna do banco.

## Critérios de aceite e provas

| Pergunta | Como o laboratório verifica | Evidência |
|---|---|---|
| A empresa do recurso está correta? | Dois leitores pedem o mesmo relatório. O Flask confere o vínculo com a empresa do recurso em cada leitura. | [L01 a L04 · leitura por empresa](recuperacao-pj/README.md#leitura-e-aparelhos) |
| Quem pode aprovar? | O representante usa a própria sessão. Se perder a alçada depois de abrir o pedido, a confirmação deve falhar e o pedido deve continuar pendente. | [A01 a A04 · decisão na confirmação](recuperacao-pj/README.md#aprovação-pelo-representante) |
| O aparelho antigo ainda funciona? | Repetir a leitura nos dois aparelhos antes e depois de mudar a autorização. | [D01 · estado dos aparelhos](recuperacao-pj/rodada-02.txt#L30-L39) |
| A aprovação basta para concluir? | A falha de verificação mantém o novo aparelho bloqueado. Após o sucesso, confirmar a primeira leitura, impedir o reúso e exigir aprovação própria para outro pedido. | [V01 a V03 · verificação e retomada](recuperacao-pj/README.md#verificação-retomada-e-uso-único) |

**Limite.** Os cenários acima começam com sessões preparadas. A [prova no navegador](login-clientes/README.md) cobre o login OIDC e parte das consultas de leitura. A recuperação completa com login integrado ainda não foi demonstrada.

## Próximos testes da jornada PJ

1. **Acesso por empresa.** Completar o conteúdo de L02, o conteúdo e o motivo de L03 e o [reteste de L04 na mesma sessão](login-clientes/README.md#próxima-verificação).
2. **Compreensão.** Mostrar a tela de pendência sem instruções e observar a primeira ação. Pedir que a pessoa indique o estado, o responsável e como voltar. Conferir legibilidade e contraste. Se a pessoa tentar continuar antes da aprovação, revisar a mensagem.
3. **Recuperação.** Conferir no protótipo se o representante identifica operador, empresa, aparelho, operação e efeito da aprovação. Testar o início sem o aparelho antigo, um pedido pendente e outro concluído. Expiração e cancelamento continuam fora da matriz executada.

## Indicadores da jornada

**Análise planejada com dados sintéticos.** Os testes da matriz verificam regras. Para medir conclusão, a unidade de análise será uma tentativa da jornada.

| Taxa | Numerador | Denominador |
|---|---|---|
| Conclusão do login | Tentativas com login concluído no prazo, mesmo que uma consulta posterior seja negada. | Logins iniciados com janela de observação completa. |
| Conclusão da recuperação | Tentativas com verificação e primeira leitura permitida no novo aparelho dentro do prazo. | Recuperações iniciadas com janela de observação completa. |

<details>
<summary>Como evitar dupla contagem e comparar os períodos</summary>

Preparar 20 a 30 tentativas sintéticas em CSV com `event_id`, `attempt_id`, horário UTC, jornada, aparelho no início, etapa, resultado e motivo. Registrar o início antes do login. Se houver vários desafios na mesma tentativa, usar `challenge_id`. Remover eventos duplicados por `event_id` e contar cada `attempt_id` uma vez na jornada.

Comparar dois períodos com a mesma janela, elegibilidade e definição de conclusão. Informar a data de corte, as contagens e a composição por aparelho novo ou conhecido. Se o denominador for zero, indicar taxa indisponível. Separar pendência de aprovação, aprovação sem retomada, falha, abandono registrado, janela aberta e ausência de desfecho. Medir MFA apenas com eventos de início e conclusão disponíveis.

</details>

## Roteiro das provas

Validar uma amostra à mão e reproduzir as duas taxas no Excel e no SQLite. Para investigar uma diferença, seguir uma tentativa pelos eventos e distinguir erro de medição, falha de login, recusa de acesso e dúvida na tela. Registrar a hipótese, o dado que poderia refutá-la e um critério de aceite que preserve a verificação. Revisar a sugestão de texto da IA e justificar a decisão. Apresentar jornada, achado e próximo teste em três slides.

[Voltar ao portfólio](../README.md#recuperacao-pj)

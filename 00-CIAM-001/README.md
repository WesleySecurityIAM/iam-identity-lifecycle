# CIAM-001 · Recuperação de acesso PJ

**“Troquei de celular. O representante já aprovou, mas continuo sem acesso.”** Este relato fictício orienta o laboratório. O objetivo é localizar onde o operador parou, indicar o próximo passo e impedir a leitura de dados de outra empresa.

**Se a empresa já aprovou**, [siga uma tentativa até o último registro](02-dados-e-desempenho/aprovacoes-sem-retomada.md). **Se o operador ainda espera**, [compare o que as duas telas pedem que ele faça](01-produto-e-experiencia/prototipo/README.md#espera).

**[Ver os três desfechos no celular](01-produto-e-experiencia/prototipo/README.md#desfechos)** · [Baixar o protótipo (ZIP)](https://github.com/WesleySecurityIAM/iam-identity-lifecycle/raw/refs/heads/main/00-CIAM-001/01-produto-e-experiencia/prototipo/CIAM-001.zip) · [Ir à engenharia](#critérios-de-aceite-e-provas)

<a id="problema-e-hipótese"></a>

## 01 · Produto e experiência

| Entrega | Pergunta que orienta a decisão |
|---|---|
| [Problema e jornada do operador](01-produto-e-experiencia/README.md) | O que o operador pode fazer no celular e o que depende da empresa? |
| [Protótipo e teste de compreensão](01-produto-e-experiencia/prototipo/README.md) | Quem deve agir durante a espera? Duas versões disponíveis. Teste com participante pendente. |
| [Hipótese e reteste da mensagem de espera](01-produto-e-experiencia/hipotese-e-reteste.md) | Quando mudar a orientação e quando investigar a verificação ou a leitura? |
| [Avaliação do texto sugerido pela IA](01-produto-e-experiencia/avaliacao-da-ia.md) | O botão descreve o que o sistema permite? Revisão humana pendente. |

<a id="indicadores-da-jornada"></a>

## 02 · Dados e desempenho

[Indicadores de login e recuperação · regras de cálculo](02-dados-e-desempenho/README.md) · [Aprovações sem retomada · quatro tentativas](02-dados-e-desempenho/aprovacoes-sem-retomada.md)

O objetivo é distinguir dificuldades no login de problemas durante a recuperação. Na próxima etapa, a [comparação de dois períodos no Excel](02-dados-e-desempenho/README.md#excel) e a [reconciliação em SQL](02-dados-e-desempenho/README.md#sql) vão conferir se as mesmas tentativas entram no cálculo das duas ferramentas.

## 03 · Comunicação executiva

[Plano da apresentação de três slides](03-comunicacao-executiva/README.md) · Dar à liderança elementos para escolher o próximo teste da jornada. A preparação do PowerPoint depende da análise dos períodos e da avaliação da hipótese.

<a id="dispositivos-pj"></a>
<a id="critérios-de-aceite-e-provas"></a>

## 04 · [Engenharia IAM/CIAM](04-engenharia-iam-ciam/README.md)

**[Matriz de 12 cenários no Flask local](recuperacao-pj/README.md)** · Isolar as regras de acesso com sessões e aparelhos simulados, sem login no provedor. [Comandos para repetir a execução](recuperacao-pj/README.md#como-reproduzir).

| Tarefa | Objetivo |
|---|---|
| [Vínculo empresarial · L01–L04](04-engenharia-iam-ciam/autorizacao-por-empresa.md) | Comparar o acesso de duas empresas e investigar mudanças de vínculo com a sessão aberta. |
| [Alçada do representante · A01–A04](04-engenharia-iam-ciam/alcada-na-confirmacao.md) | Verificar quem pode confirmar uma solicitação em nome da empresa. |
| [Gestão de dispositivos · D01](04-engenharia-iam-ciam/troca-de-aparelho.md) | Verificar os direitos de leitura de cada celular durante a troca. |
| [Recuperação e uso único · V01–V03](04-engenharia-iam-ciam/recuperacao-e-uso-unico.md) | Testar a conclusão, a repetição e a independência dos pedidos. |
| [Arquitetura e fluxo OIDC](04-engenharia-iam-ciam/arquitetura-oidc.md) | Localizar onde o sistema identifica o operador e onde verifica a permissão sobre o relatório. |
| [Login com Keycloak e Flask](login-clientes/README.md) | Conferir no navegador se a identidade da sessão está associada ao operador e à empresa corretos. |

**[Do botão “Abrir Relatório A” aos testes com Keycloak](04-engenharia-iam-ciam/README.md#keycloak)** · Primeiro, comparar a leitura entre empresas e repetir a consulta após perder o vínculo (L01 a L04). Depois das entregas de Produto, Dados e apresentação, ficam como opcionais a troca de celular (D01) e a confirmação com e sem alçada (A01 e A02).

<a id="referências-públicas-e-escolhas-do-laboratório"></a>
<a id="próximos-testes-da-jornada-pj"></a>
<a id="roteiro-das-provas"></a>

**Escopo.** O [contexto público e as escolhas do laboratório](01-produto-e-experiencia/README.md#referencias) delimitam a simulação. O protótipo, o CSV, o login OIDC e a matriz local são provas independentes. A recuperação completa com login integrado continua em aberto.

<details>
<summary>Próximas verificações e limites</summary>

- Testar o início sem o celular antigo, a legibilidade da espera e a compreensão do operador. Conferir se o representante identifica o pedido, o aparelho e o efeito de aprovar. A tela completa do representante, a expiração e o cancelamento ficam fora da demonstração atual.
- Reconciliar as duas taxas por período e aparelho, registrar a decisão humana sobre o texto e preparar a apresentação.
- Concluir o [reteste de navegador](login-clientes/README.md#próxima-verificação) e reproduzir uma decisão de acesso sem assistência de IA.

</details>

[Portfólio](../README.md) · [Índice de evidências](../evidencias/README.md)

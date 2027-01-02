# Quando e em que ambiente cada prova foi coletada?

As datas mostram qual versão da regra, quais sistemas e quais limites valem para cada conclusão. O mais recente vem primeiro.

## Janeiro de 2027

| Data | Entrega e ambiente |
|---|---|
| 01/01 | Páginas mais curtas, com menos links e menos partes recolhidas. O [README](README.md#engenharia-ciam) mostra as três perguntas do servidor junto da regra em Python, e explica os [30 percursos](00-CIAM-001/01-produto-e-experiencia/prototipo/README.md#validacao-tecnica) e os [12 cenários](00-CIAM-001/04-engenharia-iam-ciam/testes-de-acesso/README.md). Em cada prova, o detalhe técnico fica em uma parte recolhida só. No [login](00-CIAM-001/04-engenharia-iam-ciam/login-keycloak/README.md), há também uma para cada teste. As quatro páginas principais do [IAM corporativo](iam-corporativo/README.md) seguem o mesmo formato, e as [provas da revisão de permissões](iam-corporativo/evidencias/sanitizadas/IAM-010/provas-por-etapa.md) ganharam uma página própria. As regras, os fatos e os resultados são os mesmos.<br>**Ambiente:** Repositório. |
| 01/01 | O [README](README.md) conta a história em quatro partes, e cada uma diz o propósito antes do link. O código saiu da página principal e ganhou [página própria](00-CIAM-001/04-engenharia-iam-ciam/regra-de-leitura.md). As provas ficaram mais curtas e com imagens novas, cada uma com uma pergunta só. As cenas principais do caso apontam as [páginas públicas](00-CIAM-001/01-produto-e-experiencia/README.md#referencias) de onde vieram. Entrou uma proposta de tela, a da [análise no banco](00-CIAM-001/01-produto-e-experiencia/prototipo/README.md#banco), para quem não consegue confirmar a identidade. A pasta `registros-dos-testes` saiu, porque repetia a [saída dos testes](00-CIAM-001/04-engenharia-iam-ciam/testes-de-acesso/rodada-03.txt). As regras e os resultados são os mesmos.<br>**Ambiente:** Repositório. |
| 01/01 | [A regra de leitura](00-CIAM-001/04-engenharia-iam-ciam/regra-de-leitura.md) aparece em três partes, cada uma junto da pergunta que responde, com o propósito e a explicação de cada linha. As regras e os resultados dos testes não mudaram.<br>**Ambiente:** Repositório. |
| 01/01 | [Protótipo](00-CIAM-001/01-produto-e-experiencia/prototipo/README.md#validacao-tecnica) e páginas mais fáceis de usar no celular. Os botões respondem melhor ao toque, as tabelas cabem na tela e as imagens têm letras maiores. O teste automático confere os botões a cada mudança.<br>**Ambiente:** Repositório e GitHub Pages, com celular simulado no Edge. |

## Dezembro de 2026

| Data | Entrega e ambiente |
|---|---|
| 31/12 | [Telas do protótipo](00-CIAM-001/01-produto-e-experiencia/prototipo/README.md#desfechos) com layout novo e as quatro etapas com nome: pedido, aprovação, verificação e acesso. A tela final mostra os números do relatório, e a leitura negada diz com quem falar primeiro e quem procurar depois. O teste também mede o contraste das letras. As imagens do CIAM-001 usam as mesmas cores, com versão para celular na abertura e nos [desenhos do login](00-CIAM-001/04-engenharia-iam-ciam/arquitetura-oidc.md). O README ficou mais curto, e as provas abrem com a resposta antes da imagem. As regras e os resultados dos testes são os mesmos.<br>**Ambiente:** Repositório e GitHub Pages. |
| 31/12 | [Login pelo Keycloak em sete testes](00-CIAM-001/04-engenharia-iam-ciam/login-keycloak/README.md#resultados-no-navegador), cada um com a tela, o registro e a explicação. A recusa passou a dizer [o próximo passo e uma referência](00-CIAM-001/04-engenharia-iam-ciam/login-keycloak/README.md#duas-melhorias). Os [12 testes locais](00-CIAM-001/04-engenharia-iam-ciam/testes-de-acesso/README.md) trocaram os códigos por nomes, com uma [rodada nova](00-CIAM-001/04-engenharia-iam-ciam/testes-de-acesso/rodada-03.txt) em 30/12. O capítulo 4 do README mostra três telas, antes e depois, e separa o que já mudou do que ainda é proposta.<br>**Ambiente:** Keycloak, Flask e navegador. |
| 30/12 | O README principal conta a história em quatro perguntas, com a prova de cada uma, e marca como `Planejado` o que falta entregar. As páginas principais do [CIAM-001](00-CIAM-001/README.md) dizem em que parte da história estão. O login, os 12 testes e os registros passaram para a pasta de [engenharia](00-CIAM-001/04-engenharia-iam-ciam/README.md), com os mesmos arquivos. Links antigos para `login-clientes`, `recuperacao-pj` e `provas`, dentro do CIAM-001, não abrem mais.<br>**Ambiente:** Repositório. |
| 28/12 | Os quatro capítulos do CIAM-001 no README ficaram mais diretos, e o capítulo 2 diz por qual pedido eu começaria. A [imagem dos quatro pedidos](00-CIAM-001/02-dados-e-desempenho/aprovacoes-sem-retomada.md) mostra em que etapa cada um parou, com versão para celular. A medida de sucesso agora se chama acesso recuperado, porque abrir o relatório não prova que a pessoa voltou a trabalhar.<br>**Ambiente:** Repositório. |
| 27/12 | Casos de funcionários reunidos em [iam-corporativo](iam-corporativo/README.md). As provas são as mesmas e só o endereço mudou, então links antigos para `00-operacao-itsm`, `05-automacao`, `06-troubleshooting` e `evidencias` não abrem mais. A [lista de hashes da segregação de funções](iam-corporativo/evidencias/sanitizadas/IAM-010/sod-demonstracao/manifesto.json) recebeu o valor do script corrigido em 11/11.<br>**Ambiente:** Repositório. |
| 22/12 | Páginas reorganizadas, com a resposta primeiro. [Linha do tempo dos quatro pedidos](00-CIAM-001/02-dados-e-desempenho/aprovacoes-sem-retomada.md) desenhada a partir do CSV. No [protótipo](00-CIAM-001/01-produto-e-experiencia/prototipo/README.md#validacao-tecnica), cada escolha do painel passou a mudar a tela na hora.<br>**Ambiente:** Repositório e GitHub Pages. |
| 21/12 | [Protótipo no navegador](https://wesleysecurityiam.github.io/iam-identity-lifecycle/), com a [tela de aprovação corrigida](00-CIAM-001/01-produto-e-experiencia/prototipo/README.md#aprovado). Os 12 cenários e os 30 percursos passaram a rodar no GitHub Actions.<br>**Ambiente:** GitHub Pages e Actions. |
| 20/12 | [Reteste dos 12 cenários](00-CIAM-001/04-engenharia-iam-ciam/testes-de-acesso/rodada-02.txt) e das [rotas do Flask com sessão preparada](00-CIAM-001/04-engenharia-iam-ciam/login-keycloak/README.md#reteste-local).<br>**Ambiente:** Flask local. |
| 16/12 | [Login pelo Keycloak](00-CIAM-001/04-engenharia-iam-ciam/login-keycloak/README.md#extrato-sanitizado-do-login-e-de-l01) e leitura do operador A na própria empresa. As leituras entre empresas ficaram incompletas.<br>**Ambiente:** Keycloak, Flask e navegador. |
| 15/12 | [Primeira rodada dos 12 cenários](00-CIAM-001/04-engenharia-iam-ciam/testes-de-acesso/rodada-01.txt).<br>**Ambiente:** Flask local. |
| 14/12 | [Login corporativo e permissão de leitura](iam-corporativo/autenticacao-e-autorizacao/README.md), com Isabela e Ana.<br>**Ambiente:** Entra ID e Flask local. |
| 04/12 | [Piloto de sincronização](iam-corporativo/evidencias/sanitizadas/PILOTO-HIBRIDO-AD-ENTRA/README.md) de uma conta e um grupo do AD para o Entra.<br>**Ambiente:** AD, Cloud Sync e Entra ID. |

## v0.5 — 2026-09-29

Ciclo de vida da identidade e governança de acesso, com decisões simuladas. Os 11 cenários IAM têm resultado documentado.

| Entrega | Resultado verificável |
|---|---|
| [Entrada, mudança de área e desligamento](README.md#lifecyclejml--joiner--mover--leaver) | Entrada controlada, retirada do acesso antigo na transferência e encerramento comprovados nos respectivos casos. |
| [Terceiro — IAM-004](iam-corporativo/evidencias/sanitizadas/IAM-004/README.md) | Prazo no AD aplicado e autenticação recusada por expiração. Bloqueio e revogação no Entra, contadores de concessões zerados no portal e comparação final. |
| [Revisão de acessos — IAM-010](iam-corporativo/evidencias/sanitizadas/IAM-010/README.md) | Inventário comparado à regra, decisões justificadas, acesso de Bruno tratado e três vínculos da conta de serviço removidos. |
| [Cobertura de TI](iam-corporativo/evidencias/sanitizadas/IAM-010/ti-isabela/README.md) | Isabela no AD, com leitura permitida e criação negada na conexão identificada. |
| [Segregação de funções](iam-corporativo/evidencias/sanitizadas/IAM-010/14-sod-resultado.md) | Cinco cenários fictícios. No caso conflitante, um conflito antes e zero depois de retirar a manutenção de fornecedores e preservar a aprovação de orçamento. |
| [Conferência final AD](iam-corporativo/evidencias/sanitizadas/IAM-010/17-conferencia-final-ad.md) | Coleta de 29/09, das 17:24:44 às 17:24:48: 10 contas, 9 grupos e 8 associações diretas. Nenhuma faltando ou sobrando no recorte. |

**Automação:** coletor de consulta do AD, comparações de inventários e demonstração local de segregação de funções. [Onde está o código](iam-corporativo/automacao/README.md). As fontes integrais são privadas.

**Limites desta versão.** AD e Entra ainda eram independentes, e a sincronização veio no piloto de 04/12. A conferência final não é nova coleta do Entra nem auditoria de toda permissão. As aprovações são simuladas. O acesso de emergência mantém as limitações de independência e custódia descritas no procedimento.

[Voltar ao portfólio](README.md)

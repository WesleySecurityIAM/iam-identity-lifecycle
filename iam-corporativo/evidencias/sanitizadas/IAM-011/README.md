# A conta de Ana respeita a data de início?

**Sim. Na véspera a entrada foi negada, e no dia da admissão Ana entrou com MFA.** Ela começaria no Financeiro em 15/09/2026. A conta foi criada antes, desabilitada e sem o grupo financeiro, e só foi liberada depois da confirmação simulada.

<a id="ativacao-e-testes"></a>
<a id="2-preparação-e-teste-negativo--1409"></a>
<a id="3-ativação-e-testes--1509-por-horário"></a>

| Quando<br>(UTC−3) | O que foi feito ou testado | Resultado, com a prova |
|---|---|---|
| 14/09 | Conta criada desabilitada, com cadastro e admissão corretos | Pronta, sem acesso<br>[Criação](EV-IAM-011-02-auditoria-criacao.md) e [estado](EV-IAM-011-01-estado-pre-admissao.md) |
| 14/09 | Consulta ao grupo `GG_FIN_READ` | Ana ausente<br>[Membros do grupo](EV-IAM-011-03-grupo-sem-ana.md) |
| 14/09, 16:18:05 | Tentativa de entrada | **Negada**, `50057`: conta desabilitada<br>[Entrada bloqueada](EV-IAM-011-04-entrada-bloqueada.md) |
| 15/09, 11:30:41 e 11:33:44 | Conta habilitada e grupo concedido | Registrado na auditoria<br>[Habilitação e grupo](EV-IAM-011-05-ativacao-grupo-autenticacao.md#habilitacao-e-grupo) |
| 15/09, 11:37:59 | Tentativa de entrada | **Interrompida**, `50055`: troca de senha exigida<br>[Tentativa intermediária](EV-IAM-011-06-entrada-positiva.md#tentativa-intermediaria) |
| 15/09, 11:38:51 a 11:40:18 | Troca de senha e cadastro do Authenticator | Exigências cumpridas<br>[Senha e cadastro](EV-IAM-011-05-ativacao-grupo-autenticacao.md#senha-e-cadastro) |
| 15/09, 11:40:18 | Entrada no Azure Portal | **Permitida**, com MFA concluído<br>[Entrada positiva](EV-IAM-011-06-entrada-positiva.md#entrada-positiva) |

**O que levo para o próximo onboarding.** Habilitar a conta às 11:30 não bastou para Ana trabalhar. Fechar o chamado pela auditoria da conta deixaria alguém sem acesso no primeiro dia. O critério de fechamento é a pessoa conseguir entrar.

<a id="1-fundamento--pessoa-data-e-acesso-esperado"></a>
<a id="4-complemento-documental-do-rh--1809"></a>
<a id="limites-do-fechamento"></a>

<details>
<summary>De onde veio o acesso esperado</summary>

| Campo de Ana | Esperado no cenário |
|---|---|
| Matrícula | EMP0001, usada para ligar a pessoa à conta |
| Área e cargo | Financeiro / Analista Financeiro |
| Gestor | Carlos Lima |
| Admissão | 15/09/2026 |
| Estado anterior no RH | PRE_ADMISSAO, na fonte fictícia de 29/08 |
| Acesso previsto no Entra | Grupo `GG_FIN_READ`, depois da admissão e da aprovação simuladas |

Fontes: [RH completo de 29/08](../fontes-rh/rh-2026-08-29.csv) e [regra do cargo Analista Financeiro](../IAM-001/EV-IAM-001-02-regra-matriz.csv). O [ticket](../../../operacao-itsm/fila-de-tickets.md#iam-011) registra a decisão simulada de preparar a conta em 14/09 e ativá-la em 15/09, às 11:24. Os logs não comprovam aprovação real do RH ou do gestor.

</details>

<details>
<summary>Atualização do RH em 18/09 e limites</summary>

- A [comparação das versões do RH](EV-IAM-011-09-atualizacao-rh.md) mostra EMP0001 passando de PRE_ADMISSAO para ATIVO, com a mesma data de admissão. A atualização do CSV foi manual, em 18/09, e não prova que o RH mudou em 15/09.
- No teste do grupo, Felipe aparece porque já era membro. A ausência anterior da conta de Ana foi relatada pelo operador.
- O evento positivo comprova o MFA concluído, mas o método está `null`. Não dá para afirmar qual aparelho aprovou.
- O estado após a ativação vem das alterações auditadas e da entrada. Não há nova exportação cadastral depois dos eventos.
- Grupo no Entra e login no Azure Portal não comprovam acesso ao relatório financeiro no AD nem privilégios no Azure. Os ambientes eram independentes.

</details>

**Continue:** [a mudança de área de Gabriela](../IAM-002/README.md) · [o desligamento de Carla](../IAM-003/README.md) · [voltar ao portfólio](../../../../README.md#iam-corporativo)

# Quem ainda precisa de cada permissão?

**Das 15 permissões revisadas, 12 foram mantidas e 3, retiradas.** As três eram de uma conta de serviço cuja rotina já tinha terminado. A conferência final no Active Directory encontrou oito permissões certas, nenhuma faltando e nenhuma sobrando. O caso foi fechado em 29/09/2026.

Aqui, “permissão” é a ligação entre uma conta e um grupo, ou entre dois grupos.

| Etapa e o que foi feito | O que apareceu |
|---|---|
| **1. Listar**<br>Comparar o RH (9 pessoas) com as contas do AD (9) e do Entra (12). | Estar na lista não prova que a pessoa precisa do acesso. |
| **2. Definir o esperado**<br>Escrever a regra por cargo e por sistema. | Bruno estava sem o acesso de Suporte. Gabriela ainda estava na unidade antiga. |
| **3. Corrigir e testar**<br>Ajustar os dois e coletar o AD outra vez. | Bruno lê os chamados e não cria arquivos. |
| **4. Decidir**<br>Revisar as 15 permissões, com responsável e justificativa. | 12 para manter e 3 para investigar. |
| **5. Retirar**<br>Conferir o que ainda usava a conta de serviço antes de tirar as três. | A rotina estava desligada, e nada mais usava a conta naquele servidor. |
| **6. Completar**<br>Criar a regra de TI, que faltava. | Isabela lê os procedimentos e não cria arquivos. |
| **7. Conferir de novo**<br>Coletar o AD e comparar com o RH e a regra. | 8 certas, 0 faltando, 0 sobrando. |

**Por que não aprovar tudo de uma vez.** Uma conta desabilitada parece inofensiva, mas as três permissões voltariam a valer se alguém a reativasse. Por isso elas ficaram como “investigar” até a dependência ser conferida.

**Relação com ferramentas de governança.** Produtos como o SailPoint organizam esse ciclo em campanhas: listam os acessos, cobram a decisão de cada responsável e acompanham a retirada. Aqui ele foi feito à mão, com CSV e PowerShell. Não usei a ferramenta.

**Para repetir.** Os [arquivos públicos e o comando em PowerShell](conferencia-final-ad/README.md) refazem a conferência final dos grupos.

**Limites.** As decisões e os responsáveis são simulados. O fechamento cobre as ligações diretas dos grupos do laboratório no AD. Não houve nova coleta do Entra nem revalidação de todas as pastas, sessões ou privilégios.

## Trilha completa das provas

Horários em Brasília (UTC−03:00). Os números dos arquivos identificam as provas.

<a id="inventario-e-regra"></a>

<details>
<summary>1. Inventário e regra · 28/09</summary>

| Abrir | Por que foi necessário |
|---|---|
| [01 — Fontes, população e achados](01-inventario-conferencia-inicial.md) | Levantar o observado: nove pessoas no RH, nove contas AD, doze no Entra e 34 verificações cadastrais. Não demonstra necessidade de acesso. |
| [Decisão de escopo de 28/09](../../../operacao-itsm/REV-2026-09-28-escopo-reconciliacao.md) | Definir acesso de Suporte para Bruno, alinhamento de OU de Gabriela e ausências intencionais por sistema. A regra foi estabelecida nesta revisão. |

</details>

<a id="tratamentos-2809"></a>

<details>
<summary>2. Correções e testes · 28/09</summary>

| Ordem dos tratamentos | Abrir somente o assunto |
|---|---|
| Gabriela — 16:20–16:35 | [Complemento de OU no IAM-002](../IAM-002/README.md#complemento-ou)<br>**Provas e propósito:** 24–28: OU antes/depois, identidade preservada e retestes. O link abre essa etapa do Mover, sem repetir as capturas aqui. |
| Bruno — 16:41–16:57 | [06 — Concessão e testes de Suporte](06-tratamento-validacao-ad.md)<br>**Provas e propósito:** 02–05: ausência do grupo → inclusão → conexão/leitura → criação negada. A página contém somente as provas de Bruno. |
| Nova coleta — 16:59:31 | [06b — Comparação coletiva AD](06b-comparacao-coletiva-ad.md)<br>**Provas e propósito:** Confirma as duas mudanças entre coletas: associação de Bruno e OU de Gabriela. Por ser comparação de população, reúne os dois resultados. |

</details>

<a id="comparacao-e-decisoes-2809"></a>

<details>
<summary>3. Comparação e decisões · 28/09</summary>

| Abrir na ordem | Resultado e alcance |
|---|---|
| [07 — População e grupos versus matriz](07-comparacao-populacao-grupos.md) | Usa a coleta posterior aos tratamentos: nove associações departamentais conformes em AD + Entra; seis ausências de contas previstas. TI ainda não fazia parte desse recorte. |
| [08 — Decisões iniciais por associação](08-recertificacao-simulada.md#decisoes-2809) | Quinze associações: doze manter e três investigar, estas da rotina encerrada. Não é uma lista de quinze pessoas. |

</details>

<a id="encerramentos-2909"></a>
<a id="4-concluir-os-encaminhamentos-de-encerramento--2909-manhã"></a>

<details>
<summary>4. Encerramento de Diego e da rotina de serviço · 29/09</summary>

| Assunto e horário | Abrir |
|---|---|
| Diego — 11:08–11:58 | [IAM-004 — efeito da expiração e encerramento](../IAM-004/README.md#validacao-ad)<br>**O que procurar:** Encerramento pelo prazo do terceiro: autenticação AD recusada, bloqueio/revogação Entra e contadores finais. Não foi encerrado por faltar TI na matriz. |
| Serviço — 12:08–12:14; decisão registrada às 12:23:24 | [10 — Dependências, retirada e registro da decisão](10-servico-remocao-concessoes.md)<br>**O que procurar:** 11–13: vínculos presentes → dependências locais → três vínculos ausentes. Conta desabilitada e GG_FIN_READ preservado. O registro posterior explica o motivo e os responsáveis simulados; não comprova aprovação anterior à execução. |

</details>

<a id="cobertura-ti"></a>

<details>
<summary>5. Regra de TI e acesso de Isabela · 29/09</summary>

| Abrir na ordem | Motivo e resultado |
|---|---|
| [RH de TI × matriz anterior: origem da lacuna](00-fontes-rh-e-lacuna-ti.md) | Isabela e Diego já constavam em TI no RH; faltava o perfil de recursos na matriz. Explica por que o escopo foi ampliado. |
| [Perfil de TI na matriz de 29/09](../../../operacao-itsm/MAT-2026-09-29-acessos-por-sistema.md#catalogo-acessos) | A linha TI / Analista de Sistemas define leitura de ProcedimentosTI no AD. No Entra, o provisionamento de Isabela ficou para o piloto híbrido. |
| [TI/Isabela — cadastro, grupos, recurso e testes](ti-isabela/README.md) | 01–06, entre 16:28 e 16:54: identidade → GG/DL → ACL/SMB → leitura → criação negada → identificação complementar da conexão. Somente AD. |
| [Decisão complementar de TI](08-recertificacao-simulada.md#cobertura-ti-2909) | Manter as duas novas associações, separadas das quinze relações históricas. A sincronização com o Entra foi testada depois, no [piloto de 04/12](../PILOTO-HIBRIDO-AD-ENTRA/README.md), com outra conta. |

A matriz é uma revisão documental de 29/09 sem horário intradiário comprovado neste índice. Os horários acima descrevem a implementação, sem inventar um instante para a aprovação.

</details>

<a id="sod"></a>

<details>
<summary>6. Segregação de funções, em um exercício separado</summary>

[14 — Regra, decisão e antes/depois](14-sod-resultado.md): somente o caso de Gabriela, com duas imagens explicadas: regra → direitos conflitantes → decisão → aprovação preservada. A data de 29/09 é fictícia na demonstração refeita; o [roteiro 09](09-roteiro-sod.md) descreve o método.

Os direitos são fictícios; não representam permissões reais de Gabriela numa aplicação nem concessões feitas por GG_FIN_READ.

</details>

<a id="fechamento"></a>

<details>
<summary>7. Coleta final e fechamento · 29/09</summary>

1. [18 — Resumo da coleta final AD](18-resumo-coleta-final-ad.png), 17:24:44–17:24:48: dez contas, nove grupos, oito associações e tarefa desabilitada. A captura informa que a comparação seria feita depois.
2. [17 — Comparação dos arquivos com RH e matriz](17-conferencia-final-ad.md): oito associações conformes, zero ausentes/excedentes, TI presente e vínculos retirados do serviço ausentes.

Para conferir a parte de grupos sem acessar o cofre: [recorte sanitizado, regra e comando de reprodução](conferencia-final-ad/README.md), preparados em 11/11 a partir dos originais de 29/09. O resultado público preserva oito associações conformes e zero ausentes/excedentes.

A coleta vem antes da comparação, mesmo com os identificadores 18 e 17. Não houve nova coleta Entra neste fechamento. O resultado é limitado aos campos e associações exportados; não revalida todas as ACLs, sessões ou privilégios.

RH fictício completo disponível nas versões de [28/09 — coleta inicial](../fontes-rh/rh-2026-09-28-mover.csv) e [29/09 — fechamento](../fontes-rh/rh-2026-09-29.csv). Inventários brutos AD/Entra e manifestos permanecem privados. Neste fechamento, AD e Entra ainda eram independentes.

</details>

**Continue:** [ticket IAM-010](../../../operacao-itsm/fila-de-tickets.md#iam-010) · [a conta de serviço desta revisão](../IAM-005/README.md) · [a sincronização com o Entra](../PILOTO-HIBRIDO-AD-ENTRA/README.md) · [voltar ao portfólio](../../../../README.md#iam-corporativo)

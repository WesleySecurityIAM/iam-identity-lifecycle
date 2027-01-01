# Prova 23 — Conferência final do Mover — 28/09/2026

A transferência deixou algum acesso da área antiga? Compare o cadastro e os dois grupos de Gabriela com a função prevista no RH.

**Gabriela (EMP0007) após o Mover de 28/09:** as seis verificações do Entra ficaram conformes. A mesma conta passou a ter o cadastro de Financeiro e a associação prevista. Para conferir, use a tabela de [esperado e observado](#resultado).

Esta comparação usa um CSV do RH e três exportações do Entra (usuários, membros de Financeiro e membros de Suporte). Já a conferência cadastral em PowerShell usa três CSVs ao todo, um de cada sistema de origem (RH, AD e Entra). [Conferências em PowerShell](#powershell).

## Como e por que foi comparado

1. Ler o [RH vigente de Gabriela — recorte e fonte completa](12-fonte-rh-mover-2026-09-28.md) e o CSV de usuários exportado **depois** das alterações. Exigir uma correspondência de EMP0007 em cada fonte.
2. Traduzir o status **ATIVO** do RH em habilitação esperada **True** e comparar com `accountEnabled`; comparar também `area` com `department` e `cargo` com `jobTitle`. Conferir o Object ID observado contra o registrado antes da mudança.
3. Procurar esse Object ID nos dois CSVs de membros. A [regra do Mover](../../../operacao-itsm/fila-de-tickets.md#iam-002-regra-acesso) exige ausência em Suporte e presença em Financeiro; essas regras de acesso não vêm apenas do RH.

## Resultado

| Regra | Esperado e observado |
|---|---|
| Object ID preservado | **Esperado:** 2d5bee1a-e26c-47ef-bea2-a55a2fd8614d<br>**Observado:** 2d5bee1a-e26c-47ef-bea2-a55a2fd8614d<br>**Resultado:** CONFORME |
| Conta habilitada conforme RH | **Esperado:** True<br>**Observado:** True<br>**Resultado:** CONFORME |
| Departamento | **Esperado:** Financeiro<br>**Observado:** Financeiro<br>**Resultado:** CONFORME |
| Cargo | **Esperado:** Analista Financeiro<br>**Observado:** Analista Financeiro<br>**Resultado:** CONFORME |
| GG_SUP_TICKET: associação direta | **Esperado:** False<br>**Observado:** False<br>**Resultado:** CONFORME |
| GG_FIN_READ: associação direta | **Esperado:** True<br>**Observado:** True<br>**Resultado:** CONFORME |

As seis linhas retratam as exportações de 28/09. A OU foi conferida à tarde, nos inventários do AD. [Mudança de OU e retestes](README.md#complemento-ou).

<a id="powershell"></a>

## Reconciliações PowerShell de 28/09 relacionadas ao fechamento

- **Etapa / script:** Cadastro — `conferir-coleta-2809.ps1`; [recorte de consulta](../../../automacao/IAM-002/Compare-MoverCadastro.ps1)<br>**Como compara e por quê:** `Import-Csv` carrega RH/AD/Entra; `Where-Object` encontra EMP0007; igualdade por regra compara habilitação, departamento e cargo. Objetivo: conferir o cadastro frente ao RH vigente.<br>**Resultado de Gabriela:** As três regras conformes em cada sistema. Resultado preservado em `comparacao-cadastro.json`.
- **Etapa / script:** Grupos — [Compare-DepartmentMembership.ps1](../../../automacao/Compare-DepartmentMembership.ps1)<br>**Como compara e por quê:** Resolve membros por ObjectGUID no AD e id no Entra; relaciona a matrícula à matriz e compara os pares matrícula/grupo. Objetivo: detectar associação ausente ou excedente.<br>**Resultado de Gabriela:** GG_FIN_READ conforme nos dois sistemas; nenhuma associação departamental excedente de EMP0007 no recorte.

As três regras cadastrais por sistema são diferentes das seis verificações **somente do Entra** da tabela consolidada. O comparador de grupos pertence à rodada do IAM-010, posterior ao tratamento da OU; [fontes e método da rodada coletiva](../IAM-010/07-comparacao-populacao-grupos.md). Aqui consta somente o resultado de Gabriela.

[Scripts, entradas e execução](../../../automacao/IAM-002/README.md). A prática anterior de 23/09, também em PowerShell, está nas [provas 10–11](09-11-referencias-antes-mover.md) e usava outras fontes/regras.

## Fontes e integridade

Fonte privada e SHA-256:

- exportUsers_2026-9-28.csv<br>`532adcb5571bcf7437e678eba20021a9b73c6c115b538dc3046214f8a00eede6`
- exportGroupMembers_2026-9-28-GG_FIN_READ.csv<br>`5384d97603e7e5d9689cd175d9a609944f499244d3e9457aa5b97854fb7740be`
- exportGroupMembers_2026-9-28-GG_SUP_TICKET.csv<br>`6aa5749f6bf969cf50de07475a9f66d0f1a2d9096dd826b9c1c17367b8227331`

<details>
<summary>Proveniência da tabela consolidada</summary>

A rotina auxiliar local `fechar-mover-2809.py` processou os CSVs e escreveu o relatório de seis verificações durante a organização das evidências. Ela não é a execução PowerShell do operador. O [código auxiliar](../../../automacao/IAM-002/Compare-MoverEntra.py) permite conferir o cálculo; as rotinas PowerShell relacionadas estão identificadas na seção anterior. O relatório não equivale a uma captura de execução de um único script PowerShell com essas seis regras.

</details>

## Limites

Não compara Manager, OU, papéis, outras concessões, grupos aninhados ou sessões, nem executa correções. Carlos Lima consta do RH, sem validação do atributo Manager. Associação aos grupos não comprova acesso ao recurso.

[Voltar à etapa 5 — Entra](README.md#execucao-entra) · [Próxima etapa — OU no AD](README.md#complemento-ou) · [Ticket IAM-002](../../../operacao-itsm/fila-de-tickets.md#iam-002).

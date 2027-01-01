# Dois direitos juntos criam um conflito?

**Sim, quando a mesma pessoa passa a conferir o próprio trabalho.** No modelo, Gabriela podia manter fornecedores e aprovar orçamento. O script apontou o conflito. Depois da decisão, ela ficou só com a aprovação, e os conflitos passaram de um para zero.

SoD-001 · dados fictícios, com data do cenário de **29/09/2026** · as duas imagens são relatórios de uma **demonstração refeita**

**Prefere começar pela técnica?** O código está em [Como o script acha o conflito?](#4-como-o-script-compara-e-quais-são-os-limites)

<a id="regra"></a>

## 1. Regra e motivo da separação

**SoD significa segregação de funções. Regra SoD-001:** a mesma pessoa não pode acumular os direitos A e B no mesmo escopo de Compras-LAB.

| Direito fictício | Significado no processo |
|---|---|
| A — `FORNECEDOR_MANTER` | Manter o cadastro de fornecedores. |
| B — `ORCAMENTO_APROVAR` | Aprovar orçamento. |

**Por que existe conflito:** Gabriela poderia alterar o cadastro de fornecedores e também aprovar orçamento no mesmo processo. Essa concentração reduz a revisão independente e cria risco de favorecimento de um fornecedor ou de um erro passar sem conferência. A regra separa essas responsabilidades.

O achado é um **conflito de funções/permissões**, não prova de que Gabriela tenha interesse pessoal, cometeu fraude ou realizou pagamento. Os dois direitos, sozinhos, não demonstram capacidade de pagar fornecedores. A incompatibilidade foi definida para este cenário.

**Tratamento:** Gabriela (EMP0007) mantém a aprovação de orçamento e perde a manutenção de fornecedores no modelo. A manutenção deve ficar com outra pessoa; essa atribuição a outra identidade não foi implementada neste exercício.

<a id="antes"></a>

## 2. Antes — detectar o conflito

O script lê os direitos de Gabriela no CSV fictício: manter fornecedores **e** aprovar orçamento no mesmo escopo. Resultado: **CONFLITO** pela SoD-001.

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="sod-demonstracao/antes-celular.png">
    <img src="sod-demonstracao/antes.png" alt="Demonstração refeita: regra, dois direitos presentes e conflito de Gabriela">
  </picture>
</p>

[Relatório estruturado — antes](sod-demonstracao/antes.json).

<a id="depois"></a>

## 3. Decisão e resultado após o tratamento

**Decisão simulada atribuída a Carlos Lima:** manter B e retirar A, pois Gabriela aprova orçamentos no cenário e a manutenção de fornecedores cabe a outra pessoa. A atribuição dessa função a outra pessoa não foi implementada. A etapa Depois aplica a decisão somente aos dados em memória e avalia novamente:

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="sod-demonstracao/depois-celular.png">
    <img src="sod-demonstracao/depois.png" alt="Demonstração refeita: manutenção de fornecedores retirada no modelo, aprovação preservada e sem conflito">
  </picture>
</p>

**Validação:** somente B permanece; a contagem passa de um para zero conflitos. [Relatório estruturado — depois](sod-demonstracao/depois.json).

## 4. Como o script compara e quais são os limites

O [script PowerShell](../../../automacao/SoD-001/Invoke-SoDCase.ps1) lê **regra.json** (esperado), **acessos.csv** (observado fictício) e **decisao.json** (tratamento simulado). Confere pessoa, escopo, campos e duplicidades. A presença de A e B gera conflito. Na segunda execução, o script retira A em memória, preserva B e compara novamente. Cada etapa exporta JSON e HTML; as imagens desta página são capturas desses HTMLs. [Entradas e reprodução](../../../automacao/SoD-001/README.md) · [arquivos da demonstração](sod-demonstracao/README.md).

<details>
<summary>Código da simulação · verificar o conflito, aplicar a decisão e testar novamente</summary>

[Ver no script completo](../../../automacao/SoD-001/Invoke-SoDCase.ps1#L55-L64)

```powershell
$before = @($rows.direito | Sort-Object -Unique)
$after = @($before)
$wasConflict = ($before -contains $rule.direito_a) -and ($before -contains $rule.direito_b)
if ($Etapa -eq 'Depois') {
    if (-not $wasConflict) { throw 'Nao ha conflito A+B para tratar neste microcaso.' }
    $after = @($before | Where-Object { $_ -ne $decision.retirar })
    if ($after -notcontains $decision.manter) { throw 'O direito aprovado nao foi preservado.' }
}
$conflict = ($after -contains $rule.direito_a) -and ($after -contains $rule.direito_b)
$result = if ($conflict) { 'CONFLITO' } else { 'SEM_CONFLITO' }
```

</details>

Cada execução recria os dados. As provas demonstram detecção e tratamento no modelo local, sem revogação em aplicação real. SoD estática: sem ERP, transações financeiras, API de concessão, prevenção implantada ou avaliação de conluio. A decisão é simulada, sem aprovação corporativa externa. `GG_FIN_READ` não concede esses direitos, e **zero conflitos não comprova necessidade de cada acesso**.

**Continue:** [Quem ainda precisa de cada permissão?](README.md) · [outros casos de governança](../../../README.md#governança-e-automação) · [voltar ao portfólio](../../../../README.md#iam-corporativo)

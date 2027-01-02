# IAM-010 — conferir os grupos da coleta final

A decisão de recertificação já se refletiu nos grupos do AD? Reproduza a comparação entre a lista esperada e a coleta final para procurar associações ausentes ou excedentes.

**Resultado reproduzido: oito associações conformes, zero ausentes e zero excedentes.** Os dados observados vêm da coleta AD de **29/09/2026, 17:24:44–17:24:48 UTC−03:00**. O recorte foi preparado e reprocessado em **11/11/2026**; não representa uma nova coleta do diretório.

Em **30/11/2026**, uma nova execução local sobre os mesmos CSVs sanitizados confirmou esse resultado e as **35 verificações** previstas. Esta conferência é uma reprodução offline do recorte de setembro.

| Arquivo | Papel na conferência |
|---|---|
| [grupos-esperados.csv](grupos-esperados.csv) | Regra: nove grupos, escopo/categoria e membros aprovados. Campo de membros vazio significa grupo que deve permanecer vazio. |
| [usuarios-ad.csv](usuarios-ad.csv) | Observado: catálogo de dez contas, identificadas por matrícula ou alias. Não contém atributos de habilitação ou cargo. |
| [grupos-ad.csv](grupos-ad.csv) | Observado: nove grupos, escopos, categorias e contagens exportadas. |
| [associacoes-ad.csv](associacoes-ad.csv) | Observado: oito vínculos diretos, incluindo GG → DL. |

A regra foi transcrita da [matriz vigente](../../../../operacao-itsm/MAT-2026-09-29-acessos-por-sistema.md#catalogo-acessos) e das [decisões de recertificação e encerramento do serviço](../08-recertificacao-simulada.md). Ela fica separada das exportações observadas. `ADMIN-AD-001` identifica a administração delegada; `SERVICO-001`, a rotina do IAM-005. As contas internas possuem aliases `INTERNA-*`.

Na raiz do repositório, execute:

```powershell
$destino = Join-Path $env:TEMP 'IAM-010-conferencia-final-ad'
powershell.exe -NoProfile -ExecutionPolicy Bypass -File '.\iam-corporativo\automacao\Compare-FinalAdGroups.ps1' -PastaSaida $destino
```

O [script](../../../../automacao/Compare-FinalAdGroups.ps1) valida chaves, referências e contagens; depois compara esperado e observado nos dois sentidos. Gera `comparacao.csv` com 35 verificações e `resumo.json`. As 35 linhas são oito associações e três verificações por grupo: presença, escopo e categoria. [Resultado conferido](comparacao.csv) · [Resumo](resumo.json).

<details>
<summary>Código da conferência · como distinguir um membro ausente de um excedente</summary>

[Ver no script completo](../../../../automacao/Compare-FinalAdGroups.ps1#L101-L106)

```powershell
$associations = @(foreach ($key in @(@($expected.Keys) + @($observed.Keys) | Sort-Object -Unique)) {
    $state = if (-not $observed.ContainsKey($key)) { 'AUSENTE' } elseif (-not $expected.ContainsKey($key)) { 'EXCEDENTE' } else { 'CONFORME' }
    Result-Row 'Associacao direta' $key ($expected.ContainsKey($key)) ($observed.ContainsKey($key)) $state
})
$results += $associations
$exceptions = @($results | Where-Object Resultado -ne 'CONFORME')
```

</details>

**Origem e limites** · os quatro hashes das fontes originais foram conferidos contra o manifesto privado antes da extração. Membros foram relacionados por GUID e substituídos por matrícula/alias; grupos, tipos e contagens foram preservados. Logins, UPNs, GUIDs e DNs não integram este recorte. [Datas, método e hashes](origem.json). Os hashes permitem conferir integridade; não certificam externamente a origem dos logs.

A reprodução pública cobre grupos e membros diretos. Cadastro, OU, expiração, tarefa de serviço e preservação histórica dos GUIDs continuam descritos na [conferência completa](../17-conferencia-final-ad.md). Não há consulta ao AD/Entra nem validação de ACLs ou sessões. Diferenças retornam código 1; erro de entrada interrompe a análise sem gerar novo resultado.

[Decisões de recertificação](../08-recertificacao-simulada.md) · [Provas do IAM-010](../provas-por-etapa.md#fechamento) · [Investigações](../../../../investigacao-iam.md#controles)

# Reavalia o recorte publico de grupos do IAM-010, coletado em 29/09/2026.
# Somente arquivos locais; nao consulta nem altera AD, Entra ou permissoes.
[CmdletBinding()]
param(
    [string]$PastaEntrada,
    [Parameter(Mandatory = $true)][string]$PastaSaida
)
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
if ([string]::IsNullOrWhiteSpace($PastaEntrada)) {
    $PastaEntrada = Join-Path $PSScriptRoot '..\evidencias\sanitizadas\IAM-010\conferencia-final-ad'
}

function Read-CsvChecked([string]$Name, [string[]]$Columns, [string]$Key, [switch]$AllowEmpty) {
    $path = Join-Path $PastaEntrada $Name
    if (-not (Test-Path -LiteralPath $path -PathType Leaf)) { throw "Fonte ausente: $Name" }
    # The fixed schema uses simple column names, without commas or embedded quotes.
    $header = Get-Content -LiteralPath $path -Encoding UTF8 -TotalCount 1
    if ([string]::IsNullOrWhiteSpace($header)) { throw "CSV sem cabecalho: $Name" }
    $names = @($header -split ',' | ForEach-Object { $_.Trim().Trim('"') })
    if ($names.Count -ne $Columns.Count -or @($names | Select-Object -Unique).Count -ne $names.Count -or
        @($Columns | Where-Object { $_ -notin $names }).Count) { throw "Colunas invalidas: $Name" }
    $rows = @(Import-Csv -LiteralPath $path -Encoding UTF8)
    if (-not $AllowEmpty -and $rows.Count -eq 0) { throw "Fonte vazia: $Name" }
    $keys = @{}
    foreach ($row in $rows) {
        if ($Key) {
            $value = [string]$row.$Key
            if ([string]::IsNullOrWhiteSpace($value) -or $keys.ContainsKey($value)) {
                throw "Chave vazia ou duplicada em $Name"
            }
            $keys[$value] = $true
        }
    }
    return $rows
}
function Result-Row($Control, $Key, $Expected, $Observed, $Result) {
    [pscustomobject][ordered]@{
        Controle=$Control; Chave=$Key; Esperado=$Expected; Observado=$Observed; Resultado=$Result
    }
}

$users = @(Read-CsvChecked 'usuarios-ad.csv' @('Conta','Matricula') 'Conta')
$groups = @(Read-CsvChecked 'grupos-ad.csv' @('Grupo','Escopo','Categoria','MembrosDiretos') 'Grupo')
$members = @(Read-CsvChecked 'associacoes-ad.csv' @('Grupo','Membro','TipoMembro') '' -AllowEmpty)
$rules = @(Read-CsvChecked 'grupos-esperados.csv' @('Grupo','Escopo','Categoria','MembrosEsperados') 'Grupo')
if (@($users | Where-Object Matricula | Group-Object Matricula | Where-Object Count -gt 1).Count) {
    throw 'Matricula duplicada: correlacao inconclusiva.'
}
$observed = @{}
foreach ($link in $members) {
    if ($link.Grupo -notin $groups.Grupo -or [string]::IsNullOrWhiteSpace($link.Membro)) {
        throw 'Associacao sem grupo conhecido ou sem membro.'
    }
    if ($link.TipoMembro -eq 'user') {
        if ($link.Membro -notin $users.Conta) { throw 'Membro usuario sem correspondencia no inventario.' }
    } elseif ($link.TipoMembro -eq 'group') {
        if ($link.Membro -notin $groups.Grupo) { throw 'Membro grupo sem correspondencia no inventario.' }
    } else { throw 'Tipo de membro fora do recorte user/group.' }
    $key = '{0}::{1}' -f $link.Grupo, $link.Membro
    if ($observed.ContainsKey($key)) { throw 'Associacao duplicada no observado.' }
    $observed[$key] = $true
}
foreach ($group in $groups) {
    $count = 0
    if (-not [int]::TryParse($group.MembrosDiretos, [ref]$count) -or $count -lt 0 -or
        $count -ne @($members | Where-Object Grupo -eq $group.Grupo).Count) {
        throw "Contagem de membros inconsistente: $($group.Grupo)"
    }
    if ($group.Escopo -notin @('Global','DomainLocal','Universal') -or
        $group.Categoria -notin @('Security','Distribution')) { throw 'Grupo com escopo/categoria invalido.' }
}
$expected = @{}
foreach ($rule in $rules) {
    if ($rule.Escopo -notin @('Global','DomainLocal','Universal') -or
        $rule.Categoria -notin @('Security','Distribution')) { throw 'Regra com escopo/categoria invalido.' }
    # Empty is explicit: these approved groups must remain with no direct members.
    if ([string]::IsNullOrWhiteSpace($rule.MembrosEsperados)) { continue }
    foreach ($member in $rule.MembrosEsperados -split '\|') {
        if ([string]::IsNullOrWhiteSpace($member) -or $member -ne $member.Trim()) {
            throw 'Membro esperado vazio ou com espaco nas bordas.'
        }
        $key = '{0}::{1}' -f $rule.Grupo, $member
        if ($expected.ContainsKey($key)) { throw 'Associacao duplicada no esperado.' }
        $expected[$key] = $true
    }
}

$results = @(foreach ($name in @(@($rules.Grupo) + @($groups.Grupo) | Sort-Object -Unique)) {
    $wanted = @($rules | Where-Object Grupo -eq $name)
    $actual = @($groups | Where-Object Grupo -eq $name)
    $state = if (-not $actual.Count) { 'AUSENTE' } elseif (-not $wanted.Count) { 'EXCEDENTE' } else { 'CONFORME' }
    Result-Row 'Grupo presente' $name ([bool]$wanted.Count) ([bool]$actual.Count) $state
    if ($wanted.Count -and $actual.Count) {
        foreach ($field in @('Escopo','Categoria')) {
            $state = if ($wanted[0].$field -eq $actual[0].$field) { 'CONFORME' } else { 'DIVERGENTE' }
            Result-Row $field $name $wanted[0].$field $actual[0].$field $state
        }
    }
})
$associations = @(foreach ($key in @(@($expected.Keys) + @($observed.Keys) | Sort-Object -Unique)) {
    $state = if (-not $observed.ContainsKey($key)) { 'AUSENTE' } elseif (-not $expected.ContainsKey($key)) { 'EXCEDENTE' } else { 'CONFORME' }
    Result-Row 'Associacao direta' $key ($expected.ContainsKey($key)) ($observed.ContainsKey($key)) $state
})
$results += $associations
$exceptions = @($results | Where-Object Resultado -ne 'CONFORME')
$summary = [pscustomobject][ordered]@{
    Escopo = 'Reprocessamento do recorte publico AD de 29/09/2026; nao e nova coleta'
    ContasNoCatalogo = $users.Count
    GruposObservados = $groups.Count
    AssociacoesObservadas = $members.Count
    AssociacoesConformes = @($associations | Where-Object Resultado -eq 'CONFORME').Count
    AssociacoesAusentes = @($associations | Where-Object Resultado -eq 'AUSENTE').Count
    AssociacoesExcedentes = @($associations | Where-Object Resultado -eq 'EXCEDENTE').Count
    Verificacoes = $results.Count
    Divergencias = $exceptions.Count
    Limite = 'Grupos e membros diretos. Nao revalida cadastro, OU, expiracao, tarefa, preservacao de GUIDs, ACLs ou sessoes.'
}
[void][IO.Directory]::CreateDirectory([IO.Path]::GetFullPath($PastaSaida))
$results | Export-Csv -LiteralPath (Join-Path $PastaSaida 'comparacao.csv') -NoTypeInformation -Encoding UTF8
$summary | ConvertTo-Json | Set-Content -LiteralPath (Join-Path $PastaSaida 'resumo.json') -Encoding UTF8
$summary | Format-List
if ($exceptions.Count) { exit 1 }

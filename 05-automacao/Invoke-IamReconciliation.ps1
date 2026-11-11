<#
Ler um CSV sintético com contas e grupos.
Compara o estado atual com uma regra esperada.
Produz excecoes.csv para revisao.
Nunca adiciona ou remove acessos.
#>

[CmdletBinding()]
param([string]$Entrada, [string]$Saida)
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
if ([string]::IsNullOrWhiteSpace($Entrada)) { $Entrada = Join-Path $PSScriptRoot 'estado-final.csv' }
if ([string]::IsNullOrWhiteSpace($Saida)) { $Saida = Join-Path $PSScriptRoot 'excecoes.csv' }

$esperado = @(
    'usr_ana.silva::GG_FIN_READ'
    'usr_ana.silva::GG_VPN_USERS'
    'svc_iam_report::GG_FIN_READ'
)

try {
    if ([IO.Path]::GetFullPath($Entrada) -eq [IO.Path]::GetFullPath($Saida)) {
        throw 'Entrada e saida devem ser arquivos diferentes.'
    }
    $linhas = @(Import-Csv -LiteralPath $Entrada -Encoding UTF8)
    if ($linhas.Count -eq 0) { throw 'CSV vazio: ausencia de dados nao comprova ausencia de acessos.' }
    foreach ($coluna in @('conta', 'grupos')) {
        if ($coluna -notin $linhas[0].PSObject.Properties.Name) { throw "Coluna obrigatoria ausente: $coluna" }
    }
    $contas = @{}
    $associacoes = @{}
    $atual = @(foreach ($linha in $linhas) {
        $conta = ([string]$linha.conta).Trim()
        if ([string]::IsNullOrWhiteSpace($conta) -or $conta.Contains('::')) {
            throw 'Conta vazia ou com separador reservado ::.'
        }
        if ($contas.ContainsKey($conta)) { throw "Conta duplicada: $conta" }
        $contas[$conta] = $true
        # This introductory input uses one row per account and at least one group.
        foreach ($item in ([string]$linha.grupos -split '\|')) {
            $grupo = $item.Trim()
            if ([string]::IsNullOrWhiteSpace($grupo) -or $grupo.Contains('::')) {
                throw "Grupo vazio ou invalido para a conta $conta"
            }
            $chave = "${conta}::${grupo}"
            if ($associacoes.ContainsKey($chave)) { throw "Associacao duplicada: $chave" }
            $associacoes[$chave] = $true
            $chave
        }
    })

    $diferencas = Compare-Object `
        -ReferenceObject $esperado `
        -DifferenceObject $atual `
        -IncludeEqual

    $acoes = $diferencas | ForEach-Object {
        $acao = switch ($_.SideIndicator) {
            '==' { 'MANTER' }
            '=>' { 'REVISAR POSSIVEL REMOCAO' }
            '<=' { 'REVISAR POSSIVEL CONCESSAO' }
        }

        [pscustomobject]@{
            Associacao = $_.InputObject
            Acao       = $acao
        }
    }

    $excecoes = @($acoes | Where-Object { $_.Acao -ne 'MANTER' })

    if ($excecoes.Count -gt 0) {
        $excecoes | Export-Csv -LiteralPath $Saida -NoTypeInformation -Encoding UTF8
    } else {
        '"Associacao","Acao"' | Set-Content -LiteralPath $Saida -Encoding UTF8
    }

    Write-Host "Relatorio criado: $saida"
    Write-Host "Nenhum acesso foi alterado."

    $excecoes
}
catch {
    throw "Reconciliacao inconclusiva: $($_.Exception.Message) Nenhum acesso foi alterado."
}

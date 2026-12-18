<#
.SYNOPSIS
  Instala packs de agentes, skills, comandos e regras deste repositório num projeto ou no seu perfil global do Claude Code.

.EXAMPLE
  .\instalar.ps1 -Listar
  .\instalar.ps1 -Packs ecc-core,ecc-python,anthropic -Destino C:\Projetos\meu-app
  .\instalar.ps1 -Itens code-reviewer,head-of-content -Destino C:\Projetos\meu-app
  .\instalar.ps1 -Packs conteudo -Global
  .\instalar.ps1 -Remover ecc-python -Destino C:\Projetos\meu-app
  .\instalar.ps1 -Packs ecc-core -Destino C:\Projetos\meu-app -Simular
#>
[CmdletBinding()]
param(
    [string[]]$Packs,
    [string[]]$Itens,
    [string]$Destino = (Get-Location).Path,
    [switch]$Global,
    [switch]$Listar,
    [switch]$Sobrescrever,
    [string[]]$Remover,
    [switch]$Simular
)

$ErrorActionPreference = 'Stop'

# Aceita tanto -Packs a,b quanto -Packs "a,b" (ex.: quando chamado via powershell -File)
function Split-Lista($lista) { @($lista | ForEach-Object { $_ -split ',' } | ForEach-Object { $_.Trim() } | Where-Object { $_ }) }
$Packs = Split-Lista $Packs
$Itens = Split-Lista $Itens
$Remover = Split-Lista $Remover
$Raiz = $PSScriptRoot
$PacksDir = Join-Path $Raiz 'packs'
$Meta = Get-Content (Join-Path $Raiz 'packs.json') -Raw -Encoding UTF8 | ConvertFrom-Json
$NomesPacks = @($Meta.PSObject.Properties.Name)

if ($Listar) {
    $Meta.PSObject.Properties | ForEach-Object {
        [pscustomobject]@{
            Pack      = $_.Name
            Agentes   = $_.Value.agents
            Skills    = $_.Value.skills
            Comandos  = $_.Value.commands
            Regras    = $_.Value.rules
            Descricao = $_.Value.descricao
        }
    } | Format-Table -AutoSize -Wrap
    return
}

if ($Global) { $ClaudeDir = Join-Path $HOME '.claude' } else { $ClaudeDir = Join-Path $Destino '.claude' }
$ManifestPath = Join-Path $ClaudeDir '.agentes-e-skills.json'

function Read-Manifest {
    if (Test-Path $ManifestPath) {
        $m = Get-Content $ManifestPath -Raw -Encoding UTF8 | ConvertFrom-Json
        $h = @{}
        foreach ($p in $m.PSObject.Properties) { $h[$p.Name] = @($p.Value) }
        return $h
    }
    return @{}
}

function Save-Manifest($h) {
    if ($Simular) { return }
    New-Item -ItemType Directory -Force $ClaudeDir | Out-Null
    ($h | ConvertTo-Json -Depth 5) | Out-File -FilePath $ManifestPath -Encoding utf8
}

# Lista (origem, destino relativo a .claude) de tudo que um pack contém
function Get-PackEntries([string]$Pack) {
    $root = Join-Path $PacksDir $Pack
    $entries = @()
    $a = Join-Path $root 'agents'
    if (Test-Path $a) { Get-ChildItem $a -File -Filter *.md | ForEach-Object { $entries += [pscustomobject]@{ Origem = $_.FullName; Rel = "agents\$($_.Name)"; Nome = $_.BaseName; Tipo = 'agente' } } }
    $s = Join-Path $root 'skills'
    if (Test-Path $s) { Get-ChildItem $s -Directory | ForEach-Object { $entries += [pscustomobject]@{ Origem = $_.FullName; Rel = "skills\$($_.Name)"; Nome = $_.Name; Tipo = 'skill' } } }
    $c = Join-Path $root 'commands'
    if (Test-Path $c) { Get-ChildItem $c -File -Filter *.md | ForEach-Object { $entries += [pscustomobject]@{ Origem = $_.FullName; Rel = "commands\$($_.Name)"; Nome = $_.BaseName; Tipo = 'comando' } } }
    $r = Join-Path $root 'rules'
    if (Test-Path $r) { Get-ChildItem $r -Directory | ForEach-Object { $entries += [pscustomobject]@{ Origem = $_.FullName; Rel = "rules\$($_.Name)"; Nome = "rules/$($_.Name)"; Tipo = 'regras' } } }
    return $entries
}

function Install-Entry($e) {
    $alvo = Join-Path $ClaudeDir $e.Rel
    if ((Test-Path $alvo) -and -not $Sobrescrever) {
        Write-Host "  = já existe, mantido: $($e.Rel)" -ForegroundColor DarkYellow
        return $false
    }
    if ($Simular) { Write-Host "  + (simulação) $($e.Rel)"; return $true }
    New-Item -ItemType Directory -Force (Split-Path $alvo -Parent) | Out-Null
    if (Test-Path $alvo) { Remove-Item $alvo -Recurse -Force -Confirm:$false }
    Copy-Item $e.Origem $alvo -Recurse -Force
    Write-Host "  + $($e.Rel)" -ForegroundColor Green
    return $true
}

$manifest = Read-Manifest

# ---- Remoção
if ($Remover) {
    foreach ($p in $Remover) {
        if (-not $manifest.ContainsKey($p)) { Write-Warning "Pack '$p' não consta como instalado em $ClaudeDir"; continue }
        Write-Host "Removendo pack $p de $ClaudeDir"
        foreach ($rel in $manifest[$p]) {
            $alvo = Join-Path $ClaudeDir $rel
            if (Test-Path $alvo) {
                if ($Simular) { Write-Host "  - (simulação) $rel" } else { Remove-Item $alvo -Recurse -Force -Confirm:$false; Write-Host "  - $rel" -ForegroundColor Red }
            }
        }
        $manifest.Remove($p)
    }
    Save-Manifest $manifest
    return
}

if (-not $Packs -and -not $Itens) {
    Write-Host "Nada a fazer. Use -Listar para ver os packs, -Packs <nomes> ou -Itens <nomes> para instalar."
    return
}

$alvoDesc = $ClaudeDir
Write-Host "Destino: $alvoDesc" -ForegroundColor Cyan

# ---- Instalação de packs inteiros
foreach ($p in $Packs) {
    if ($NomesPacks -notcontains $p) { Write-Warning "Pack desconhecido: '$p'. Use -Listar."; continue }
    Write-Host "Pack $p"
    $instalados = @()
    foreach ($e in Get-PackEntries $p) {
        if (Install-Entry $e) { $instalados += $e.Rel }
    }
    $prev = @()
    if ($manifest.ContainsKey($p)) { $prev = $manifest[$p] }
    $manifest[$p] = @($prev + $instalados | Select-Object -Unique)
}

# ---- Instalação de itens avulsos (por nome de agente, skill ou comando)
if ($Itens) {
    $todos = foreach ($p in $NomesPacks) { Get-PackEntries $p | ForEach-Object { $_ | Add-Member -NotePropertyName Pack -NotePropertyValue $p -PassThru } }
    foreach ($nome in $Itens) {
        $achados = @($todos | Where-Object { $_.Nome -eq $nome })
        if ($achados.Count -eq 0) { Write-Warning "Item não encontrado: '$nome'. Veja CATALOGO.md."; continue }
        foreach ($e in $achados) {
            Write-Host "Item $nome ($($e.Tipo), pack $($e.Pack))"
            if (Install-Entry $e) {
                $prev = @()
                if ($manifest.ContainsKey($e.Pack)) { $prev = $manifest[$e.Pack] }
                $manifest[$e.Pack] = @($prev + $e.Rel | Select-Object -Unique)
            }
        }
    }
}

Save-Manifest $manifest
Write-Host "Concluído. Abra uma nova sessão do Claude Code para carregar os itens." -ForegroundColor Cyan

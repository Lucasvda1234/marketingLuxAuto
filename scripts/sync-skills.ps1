<#
.SYNOPSIS
  Sincroniza as skills da Lux Auto a partir do repositorio marketingLuxAuto.

.DESCRIPTION
  1. Faz `git pull` no clone local (este repositorio) e detecta se houve mudanca.
  2. Copia skills/lux-auto-* para o diretorio de skills ativo do Cowork
     (AppData\Roaming\Claude\...\skills-plugin\<a>\<b>\skills).

  Fonte da verdade = este repositorio. O diretorio do Cowork e apenas um espelho.
  Rode antes de usar as skills para garantir que o que executa e a ultima versao.

.PARAMETER Quiet
  Reduz a saida (util para hooks). Ainda imprime uma linha de status.

.EXAMPLE
  powershell -ExecutionPolicy Bypass -File scripts\sync-skills.ps1
#>
param([switch]$Quiet)

$ErrorActionPreference = 'Stop'
$repo = Split-Path -Parent $PSScriptRoot   # raiz do repo (pai de scripts/)

function Log($msg) { if (-not $Quiet) { Write-Host $msg } }

# --- 1. git pull (confirma se houve alteracao no remoto) ---
Push-Location $repo
try {
    $before = (git rev-parse HEAD).Trim()
    git fetch origin --quiet
    $remote = (git rev-parse '@{u}' 2>$null)
    if ($LASTEXITCODE -ne 0) { $remote = (git rev-parse origin/main).Trim() }
    else { $remote = $remote.Trim() }

    if ($before -ne $remote) {
        Log "Alteracao detectada no repositorio -> atualizando (git pull)."
        git pull --ff-only --quiet
    } else {
        Log "Sem alteracoes no repositorio (ja na ultima versao)."
    }
    $after = (git rev-parse HEAD).Trim()
} finally {
    Pop-Location
}

# --- 2. localizar o(s) diretorio(s) de skills ativo(s) do Cowork ---
$pluginRoot = Join-Path $env:APPDATA 'Claude\local-agent-mode-sessions\skills-plugin'
if (-not (Test-Path $pluginRoot)) {
    Log "Diretorio de plugins do Cowork nao encontrado ($pluginRoot). Nada a espelhar."
    exit 0
}

# alvos = pastas .../skills que ja contem uma skill lux-auto (instalacoes existentes)
$targets = Get-ChildItem -Path $pluginRoot -Recurse -Directory -Filter 'skills' -ErrorAction SilentlyContinue |
    Where-Object { Test-Path (Join-Path $_.FullName 'lux-auto-posts') }

if (-not $targets) {
    Log "Nenhum diretorio de skills do Cowork com lux-auto-* encontrado. Nada a espelhar."
    exit 0
}

$srcSkills = Get-ChildItem -Path (Join-Path $repo 'skills') -Directory -Filter 'lux-auto-*'
foreach ($t in $targets) {
    foreach ($skill in $srcSkills) {
        $dst = Join-Path $t.FullName $skill.Name
        if (Test-Path $dst) { Remove-Item $dst -Recurse -Force }
        Copy-Item $skill.FullName $dst -Recurse -Force
    }
    Log ("Espelhado em: {0}" -f $t.FullName)
}

Log ("Sync concluido. HEAD={0}" -f $after.Substring(0,7))

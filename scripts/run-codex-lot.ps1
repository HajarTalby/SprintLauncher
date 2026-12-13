# Lance UN acteur codex (exec) sur un lot, dans son worktree, en mode detache.
# Reutilise le mecanisme du SL (BinaryLocator/ActorRunner) : codex.exe exec, prompt sur
# stdin en UTF-8 sans BOM, clefs API retirees (mode abonnement), sandbox bypass pour dev.
# Demande de Hajar (2026-07-18) : deleguer les lots a codex, hors quota Claude, survivant.
# NB : script strictement ASCII (PS 5.1 lit les .ps1 en Windows-1252).
# Effort de raisonnement : le config.toml global est en "low" (rapide/economique). Defaut
# "high" (Hajar, 2026-07-22 : high partout pour economiser le quota, sol comme terra),
# surchargeable par lot. Modele : sol (gpt-5.6-sol) pour analyse/pilotage/arbitrage/revue,
# terra (gpt-5.6-terra) pour dev/QA -> passer -Model en consequence selon le lot.
param(
    [Parameter(Mandatory=$true)][string]$Worktree,
    [Parameter(Mandatory=$true)][string]$BriefFile,
    [ValidateSet('low','medium','high','xhigh')][string]$Effort = 'high',
    [string]$Model
)
$ErrorActionPreference = "Continue"
$log = Join-Path $Worktree "codex-run.log"
# TOUT le log en UTF-8 (une seule encodage) : evite le melange ANSI/UTF-16 de `*>>`.
function Log($m) { Add-Content -Path $log -Value ("[{0}] {1}" -f (Get-Date -Format 'HH:mm:ss'), $m) -Encoding UTF8 }

if (-not (Test-Path $Worktree)) { "worktree absent: $Worktree" | Add-Content $log; exit 1 }
if (-not (Test-Path $BriefFile)) { Log "brief absent: $BriefFile"; exit 1 }

# Resoudre codex.exe (extension VS Code la plus recente), comme BinaryLocator.FindCodex.
$ext = Get-ChildItem "$env:USERPROFILE\.vscode\extensions" -Directory -Filter "openai.chatgpt-*" -ErrorAction SilentlyContinue |
    Sort-Object Name -Descending | Select-Object -First 1
$codex = if ($ext) { Join-Path $ext.FullName "bin\windows-x86_64\codex.exe" } else { $null }
if (-not $codex -or -not (Test-Path $codex)) { Log "codex.exe introuvable"; exit 1 }

# Mode abonnement : pas de clef API dans l'env du process.
$env:OPENAI_API_KEY = $null
$env:ANTHROPIC_API_KEY = $null
# stdin vers un exe natif : forcer UTF-8 SANS BOM (le BOM casse le parseur stream-json).
$OutputEncoding = New-Object System.Text.UTF8Encoding($false)
[Console]::OutputEncoding = New-Object System.Text.UTF8Encoding($false)

$last = Join-Path $Worktree "codex-last.txt"
Log "demarrage codex ($codex) dans $Worktree"
$startLine = (Get-Content $log -Encoding UTF8 | Measure-Object -Line).Lines
Set-Location $Worktree
$brief = Get-Content $BriefFile -Raw -Encoding UTF8
# codex exec : tache lue sur stdin ; --json = evenements au fil de l'eau ; bypass sandbox
# pour permettre dev + build + git commit (l'acteur committe lui-meme sur sa branche).
$extra = @('-c', "model_reasoning_effort=""$Effort""")
if ($Model) { $extra += @('--model', $Model) }
Log "moteur: effort=$Effort modele=$(if ($Model) { $Model } else { 'defaut config.toml' })"
$brief | & $codex exec --skip-git-repo-check --json --output-last-message $last `
    @extra --dangerously-bypass-approvals-and-sandbox 2>&1 |
    ForEach-Object { Add-Content -Path $log -Value ([string]$_) -Encoding UTF8 }
Log "codex termine (exit $LASTEXITCODE). Dernier message: $last"

# Alerte Slack de fin de delegation (SERZENIA-155 point 2 : notifs symetriques codex/ccode).
# Une session codex delegee est detachee : sans ce ping, la fin passe inapercue. Non bloquant :
# une alerte qui echoue ne doit jamais faire echouer le lot.
$exitCode = $LASTEXITCODE
try {
    $repoRoot = Split-Path $PSScriptRoot -Parent
    $notifyProj = Join-Path $repoRoot "tools\notify"
    $wtName = Split-Path $Worktree -Leaf
    $lastMsg = if (Test-Path $last) { (Get-Content $last -Raw -Encoding UTF8).Trim() } else { "" }
    $env:SPRINTLAUNCHER_HOME = $repoRoot
    # Limite d'utilisation Codex : codex rend 0 sans rien faire ; le dire au lieu d'un faux « terminé ».
    $text = "Delegation codex terminee (exit $exitCode) : $wtName"
    $runLines = Get-Content $log -Encoding UTF8 | Select-Object -Skip $startLine
    $limit = $runLines | Select-String -Pattern 'hit your usage limit[^"]*' | Select-Object -Last 1
    if ($limit) { $text = "Codex ARRETE par sa limite d'utilisation : $wtName — " + $limit.Matches[0].Value; Log $text }
    # notify.exe compilé : `dotnet run` lit le global.json du dossier courant (SERZENIA = SDK 10 absent) et échoue sans bruit.
    $notifyExe = Join-Path $notifyProj "bin\Debug\net8.0\notify.exe"
    if (Test-Path $notifyExe) {
        & $notifyExe --actor codex --level info --text $text --context $lastMsg 2>&1 |
            ForEach-Object { Add-Content -Path $log -Value ("[notify] " + [string]$_) -Encoding UTF8 }
    } else {
        Push-Location $repoRoot
        try {
            & dotnet run --project $notifyProj --verbosity quiet -- --actor codex --level info `
                --text $text --context $lastMsg 2>&1 |
                ForEach-Object { Add-Content -Path $log -Value ("[notify] " + [string]$_) -Encoding UTF8 }
        } finally { Pop-Location }
    }
} catch {
    Log ("notify Slack echoue: " + $_.Exception.Message)
}

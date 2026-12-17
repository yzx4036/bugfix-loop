# One-shot install wrapper for bugfix-loop (PowerShell): clone (or update)
# the repo, bootstrap the environment, then print the activation command.
#
# Usage:
#   powershell -ExecutionPolicy Bypass -File scripts\install.ps1
#   powershell -ExecutionPolicy Bypass -File scripts\install.ps1 -Dest my-dir -Test
#
# Idempotent: running it again pulls the latest main and re-bootstraps.

param(
    [string]$Dest = "bugfix-loop",
    [string]$RepoUrl = "git@github.com:yzx4036/bugfix-loop.git",
    [switch]$Test,
    [switch]$NoVenv
)

$ErrorActionPreference = "Stop"

if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
    throw "git is required"
}

if (Test-Path (Join-Path $Dest ".git")) {
    Write-Host "== existing checkout: $Dest (pulling)"
    git -C $Dest pull --ff-only
    if ($LASTEXITCODE -ne 0) { Write-Warning "git pull failed; continuing with the local checkout" }
}
elseif (Test-Path $Dest) {
    throw "$Dest exists and is not a git checkout"
}
else {
    Write-Host "== cloning $RepoUrl -> $Dest"
    git clone $RepoUrl $Dest
    if ($LASTEXITCODE -ne 0) { throw "git clone failed" }
}

Set-Location $Dest

$python = $null
foreach ($candidate in @("python", "python3", "py")) {
    if (Get-Command $candidate -ErrorAction SilentlyContinue) { $python = $candidate; break }
}
if (-not $python) { throw "python is required" }

$bootstrapArgs = @("scripts/bootstrap.py")
if ($Test) { $bootstrapArgs += "--test" }
if ($NoVenv) { $bootstrapArgs += "--no-venv" }

& $python @bootstrapArgs
if ($LASTEXITCODE -ne 0) { throw "bootstrap failed" }

Write-Host ""
Write-Host "== activate the environment:"
if (Test-Path ".venv\Scripts\Activate.ps1") {
    Write-Host "   .venv\Scripts\Activate.ps1"
    Write-Host "   (if blocked by the execution policy: Set-ExecutionPolicy -Scope Process Bypass)"
}
elseif (Test-Path ".venv/bin/activate") {
    Write-Host "   source .venv/bin/activate"
}
else {
    Write-Host "   (no .venv was created; -NoVenv was used or the venv path is custom)"
}

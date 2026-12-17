# Initialise the bugfix-loop checkout that contains this script (no clone).
#
# Usage:
#   powershell -ExecutionPolicy Bypass -File scripts\init.ps1
#   powershell -ExecutionPolicy Bypass -File scripts\init.ps1 -Test -NoVenv
#
# Unlike install.ps1, this never clones or pulls: it assumes the project is
# already on disk.

param(
    [switch]$Test,
    [switch]$NoVenv
)

$ErrorActionPreference = "Stop"

$Root = Split-Path -Parent $PSScriptRoot
if (-not (Test-Path (Join-Path $Root "pyproject.toml")) -or
    -not (Test-Path (Join-Path $Root "scripts/bootstrap.py"))) {
    throw "$Root does not look like a bugfix-loop checkout"
}
Set-Location $Root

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

# iter-20 DAG acceptance: two projects, two DAGs (task-provided vs project config).
# Usage: pwsh -File acceptance/20-dag/run.ps1
$ErrorActionPreference = "Stop"

$repo = (Resolve-Path (Join-Path $PSScriptRoot "..\..")).Path
$exe = Join-Path $repo ".venv\Scripts\bugfix-loop.exe"
if (-not (Test-Path $exe)) { $exe = "bugfix-loop" }
$python = Join-Path $repo ".venv\Scripts\python.exe"
$demo = Join-Path $repo "acceptance\21-e2e"
$root = Join-Path $env:TEMP "dag-accept-$([guid]::NewGuid().ToString('N').Substring(0, 8))"

Remove-Item $root -Recurse -Force -ErrorAction SilentlyContinue
foreach ($name in "proj-a", "proj-b") {
    $dir = Join-Path $root $name
    New-Item -ItemType Directory -Path $dir -Force | Out-Null
    Copy-Item (Join-Path $demo "src") $dir -Recurse
    Copy-Item (Join-Path $demo "tests") $dir -Recurse
}

# --- project B: the DAG comes from the project config ---------------------
$configB = @'
[dag]
entry = "classify"
version = 1

[[dag.nodes]]
stage = "classify"
next = ["locate"]

[[dag.nodes]]
stage = "locate"
next = ["repro"]

[[dag.nodes]]
stage = "repro"
next = ["fix"]

[[dag.nodes]]
stage = "fix"
next = ["verify"]

[[dag.nodes]]
stage = "verify"

[[dag.nodes]]
stage = "review"

[[dag.nodes]]
stage = "gate"

[[dag.nodes]]
stage = "finalize"

[[dag.nodes]]
stage = "escalate"
'@
Set-Content (Join-Path $root "proj-b\.bugfix-loop.toml") $configB -Encoding utf8

# --- project A: the DAG comes from the task (skips repro) ------------------
$dagA = @{
    entry = "intake"
    version = 1
    nodes = @(
        @{ stage = "intake" }
        @{ stage = "classify"; next = @("locate") }
        @{ stage = "locate"; next = @("fix") }
        @{ stage = "fix"; next = @("verify") }
        @{ stage = "verify" }
        @{ stage = "review" }
        @{ stage = "gate" }
        @{ stage = "finalize" }
        @{ stage = "escalate" }
    )
}

function Write-Task($name, $project, $dag) {
    $task = @{
        task_id = $name
        repo = $project
        bug = "IndexError in score() when records is empty"
        logs = "IndexError: list index out of range"
        test_cmd = "`"$python`" -m unittest discover -s tests -q"
        max_attempts = 3
    }
    if ($dag) { $task["dag"] = $dag }
    $path = Join-Path $root "$name.json"
    $task | ConvertTo-Json -Depth 8 | Set-Content $path -Encoding utf8
    return $path
}

$taskA = Write-Task "task-a" (Join-Path $root "proj-a") $dagA
$taskB = Write-Task "task-b" (Join-Path $root "proj-b") $null

$env:BUGFIX_LLM_PROVIDER = "mock"
try {
    foreach ($item in @(
        @{ name = "A"; home = (Join-Path $root "home-a"); task = $taskA },
        @{ name = "B"; home = (Join-Path $root "home-b"); task = $taskB }
    )) {
        $out = & $exe --home $item.home run --task $item.task 2>&1 | Out-String
        if ($LASTEXITCODE -ne 0) { throw "project $($item.name) failed:`n$out" }
        $out | ConvertFrom-Json | Select-Object status, verify_ok, thread_id | Format-List
    }
}
finally {
    Remove-Item Env:BUGFIX_LLM_PROVIDER -ErrorAction SilentlyContinue
}

# --- check what each thread recorded ---------------------------------------
function Read-Thread($stateHome) {
    $file = Get-ChildItem (Join-Path $stateHome ".bugfix-loop\threads") -Recurse -Filter "state.json" |
        Sort-Object LastWriteTime -Descending | Select-Object -First 1
    Get-Content $file.FullName -Raw | ConvertFrom-Json
}

$a = Read-Thread (Join-Path $root "home-a")
$b = Read-Thread (Join-Path $root "home-b")
$stagesA = ($a.dag.nodes | ForEach-Object { $_.stage }) -join ","
$stagesB = ($b.dag.nodes | ForEach-Object { $_.stage }) -join ","

"`n=== recorded DAGs ==="
"A: entry=$($a.dag.entry) stages=$stagesA"
"B: entry=$($b.dag.entry) stages=$stagesB"

$eventsA = ($a.events -join " ") + " " + [string]$a.phase
$checks = [ordered]@{
    "A dag persisted"        = ($a.dag.entry -eq "intake")
    "A events recorded"      = (($a.events | Measure-Object).Count -gt 0)
    "A skips repro"          = ($stagesA -notmatch "repro") -and ($eventsA -notmatch "repro")
    "B dag from project cfg" = ($b.dag.entry -eq "classify")
    "B has no intake stage"  = ($stagesB -notmatch "intake")
    "A and B differ"         = (($a.dag | ConvertTo-Json -Depth 8) -ne ($b.dag | ConvertTo-Json -Depth 8))
    "both verified"          = ($a.verify_ok -and $b.verify_ok)
}
$failed = $false
foreach ($key in $checks.Keys) {
    "{0,-24} {1}" -f $key, $(if ($checks[$key]) { "PASS" } else { "FAIL"; $failed = $true })
}
if ($failed) { exit 1 }

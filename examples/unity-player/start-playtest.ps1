[CmdletBinding()]
param(
 [Parameter(Mandatory)][string]$ProjectRoot,
 [Parameter(Mandatory)][string]$ExePath,
 [ValidatePattern('^[A-Za-z0-9._-]+$')][string]$Label='build',
 [ValidateSet('Blind','ScriptedTitle')][string]$Mode='Blind',
 [ValidateRange(640,3840)][int]$Width=1920,
 [ValidateRange(480,2160)][int]$Height=1080,
 [switch]$Launch
)
$ErrorActionPreference='Stop'
$root=(Resolve-Path -LiteralPath $ProjectRoot).Path
$exe=Join-Path $root $ExePath
if (!(Test-Path -LiteralPath $exe -PathType Leaf)) { throw "Build not found: $exe" }
$base=Join-Path $root 'test-recordings'
New-Item -ItemType Directory -Force -Path $base | Out-Null
$id=('{0}-{1}-{2}-{3}' -f $Label.ToLowerInvariant(),$Mode.ToLowerInvariant(),(Get-Date -Format 'yyyyMMdd-HHmmss'),([guid]::NewGuid().ToString('N').Substring(0,8)))
$run=Join-Path $base $id
if (Test-Path -LiteralPath $run) { throw 'Run directory exists; refusing reuse.' }
New-Item -ItemType Directory -Path $run | Out-Null
$saves=Join-Path $run 'saves'
New-Item -ItemType Directory -Path $saves | Out-Null
$log=Join-Path $run 'player.log'
$argsList=@('-saves',('"{0}"' -f $saves),'-logFile',('"{0}"' -f $log),'-screen-fullscreen','0','-screen-width',"$Width",'-screen-height',"$Height")
if ($Mode -eq 'ScriptedTitle') {
 $argsList+=@('-shot',('"{0}"' -f (Join-Path $run 'title.png')))
}
$meta=[ordered]@{ label=$Label; executable=$exe; sha256=(Get-FileHash -LiteralPath $exe -Algorithm SHA256).Hash; mode=$Mode; requestedWidth=$Width; requestedHeight=$Height; saves=$saves; log=$log; status='prepared-not-launched'; started=(Get-Date).ToString('o'); note='Disposable saves; no claims about gameplay until report and evidence exist.' }
$metaPath=Join-Path $run 'run.json'
$meta|ConvertTo-Json|Set-Content -LiteralPath $metaPath -Encoding utf8
Copy-Item -LiteralPath (Join-Path $PSScriptRoot '../../skills/game-development/ai-playtesting/REPORT-TEMPLATE.md') -Destination (Join-Path $run 'PLAYTEST.md')
Write-Output "Run: $run"
if (!$Launch) { Write-Output 'Prepared only; no process launched. Pass -Launch for interactive or scripted run.'; return }
# Avoid concurrent copies of the same player. Do not terminate any process.
if (Get-Process -Name ([IO.Path]::GetFileNameWithoutExtension($exe)) -ErrorAction SilentlyContinue) { throw 'This player is already running; ask owner to close it before launch.' }
$p=Start-Process -FilePath $exe -ArgumentList $argsList -WorkingDirectory (Split-Path -Parent $exe) -PassThru
$meta.status='launched'; $meta.pid=$p.Id
$meta|ConvertTo-Json|Set-Content -LiteralPath $metaPath -Encoding utf8
Write-Output "PID: $($p.Id); waiting for player to exit."
$p.WaitForExit()
$meta.status='exited'; $meta.exitCode=$p.ExitCode; $meta.completed=(Get-Date).ToString('o')
$meta|ConvertTo-Json|Set-Content -LiteralPath $metaPath -Encoding utf8
if ($p.ExitCode -ne 0) { throw "Player exit $($p.ExitCode); inspect $log" }
if ($Mode -eq 'ScriptedTitle' -and !(Test-Path -LiteralPath (Join-Path $run 'title.png') -PathType Leaf)) { throw 'Scripted capture absent; inspect player log.' }

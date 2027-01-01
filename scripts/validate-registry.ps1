[CmdletBinding()]
param()
$ErrorActionPreference='Stop'
$root=(Resolve-Path (Join-Path $PSScriptRoot '..')).Path
$r=Get-Content (Join-Path $root 'registry.json') -Raw -Encoding utf8 | ConvertFrom-Json
if ($r.schemaVersion -ne 1) { throw 'Unsupported registry schema' }
$ids=@{}
function CheckFile([string]$p) {
 if ([IO.Path]::IsPathRooted($p) -or $p.Split('/') -contains '..' -or $p.Contains('\')) { throw "Unsafe path: $p" }
 $file=Join-Path $root $p
 if (!(Test-Path -LiteralPath $file -PathType Leaf)) { throw "Missing $p" }
 return $file
}
$null=CheckFile $r.router
foreach($s in $r.skills){
 if ($ids.ContainsKey($s.id)) { throw "Duplicate skill ID $($s.id)" }; $ids[$s.id]=1
 if ($s.id -notmatch '^[a-z0-9]+(-[a-z0-9]+)*$' -or $s.version -notmatch '^\d+\.\d+\.\d+$') { throw "Invalid ID/version $($s.id)" }
 if ($s.status -notin @('pilot','validated','retired')) { throw "Invalid status $($s.status)" }
 $f=CheckFile $s.path
 $t=Get-Content -LiteralPath $f -Raw -Encoding utf8
 if ($t -notmatch ('(?m)^name: '+[regex]::Escape($s.id)+'\s*$') -or $t -notmatch ('(?m)^version: '+[regex]::Escape($s.version)+'\s*$')) { throw "Metadata mismatch $($s.id)" }
 foreach($ref in $s.references){$null=CheckFile $ref}
}
"PASS: $($r.skills.Count) registered skill IDs, valid unique metadata, existing files and references; content quality/runtime not asserted."

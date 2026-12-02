# Installs the Blender Skills Hub as a global Claude Code skill.
#   .\install.ps1                 -> hub skill + library into ~/.claude/skills/blender-skills-hub
#   .\install.ps1 -AlsoGlobal     -> also copy all Blender skills into ~/.claude/skills (available everywhere)
# Re-run after `git pull` to update. Your projects keep their own copies until you redeploy.
param([switch]$AlsoGlobal)

$ErrorActionPreference = 'Stop'
$repo   = $PSScriptRoot
$skills = Join-Path $HOME '.claude\skills'
$hub    = Join-Path $skills 'blender-skills-hub'

New-Item -ItemType Directory -Force $hub | Out-Null
Copy-Item -Recurse -Force (Join-Path $repo 'hub\blender-skills-hub\*') $hub
foreach ($d in 'scripts', 'catalog', 'skills') {
    $t = Join-Path $hub $d
    if (Test-Path $t) { Remove-Item -Recurse -Force $t }
    Copy-Item -Recurse -Force (Join-Path $repo $d) $t
}
Write-Host "Hub installed: $hub"

if ($AlsoGlobal) {
    Get-ChildItem (Join-Path $repo 'skills') -Directory | ForEach-Object {
        Copy-Item -Recurse -Force $_.FullName (Join-Path $skills $_.Name)
    }
    Write-Host "All Blender skills copied to $skills"
}
Write-Host "Start a new Claude Code session, then type /blender-skills-hub in any project."

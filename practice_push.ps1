param(
    [string]$Message = "Update Python practice"
)

Set-Location $PSScriptRoot

$status = git status --porcelain
if (-not $status) {
    Write-Host "No practice changes to push."
    exit 0
}

git add -A

$hasChanges = git diff --cached --quiet
if ($LASTEXITCODE -eq 0) {
    Write-Host "No staged practice changes to commit."
    exit 0
}

git commit -m $Message
if ($LASTEXITCODE -ne 0) {
    exit $LASTEXITCODE
}

$branch = git branch --show-current
if (-not $branch) {
    Write-Host "Git is not on a branch."
    exit 1
}

git push -u origin $branch
exit $LASTEXITCODE

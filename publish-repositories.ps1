# Creates separate public repositories. Existing repositories are skipped.
$ErrorActionPreference = 'Stop'
$OutputEncoding = [System.Text.UTF8Encoding]::new($false)
$owner = 'spr738'
$Gh = (Get-Command gh -ErrorAction Stop).Source
& $Gh auth status --hostname github.com
if ($LASTEXITCODE -ne 0) {
    & $Gh auth login --hostname github.com --git-protocol https --web
    if ($LASTEXITCODE -ne 0) { throw 'GitHub sign-in failed.' }
}
$account = (& $Gh api user --jq '.login').Trim()
if ($LASTEXITCODE -ne 0 -or $account -ne $owner) { throw "Sign in as $owner before publishing." }

function Invoke-GitHubJson {
    param([string]$Endpoint, [string]$Method, [hashtable]$Body)
    $json = ConvertTo-Json -InputObject $Body -Depth 20 -Compress
    $result = $json | & $Gh api $Endpoint --method $Method --input -
    if ($LASTEXITCODE -ne 0) { throw "GitHub API failed: $Endpoint" }
    return ($result | ConvertFrom-Json)
}

$names = @(
    'enterprise-knowledge-rag',
    'business-workflow-ai-agent',
    'intelligent-invoice-processing',
    'industrial-predictive-maintenance-ml',
    'manufacturing-defect-detection',
    'multilingual-speech-assistant',
    'personalized-recommendation-engine',
    'domain-llm-lora-finetuning',
    'demand-forecasting-system',
    'end-to-end-mlops-platform'
)
foreach ($name in $names) {
    $repo = "$owner/$name"
    $dir = Join-Path (Join-Path $PSScriptRoot 'projects') $name
    if (-not (Test-Path -LiteralPath (Join-Path $dir 'README.md'))) { throw "Missing project: $dir" }
    & $Gh api "repos/$repo" --silent 2>$null
    if ($LASTEXITCODE -eq 0) {
        Write-Host "Skipping existing repository $repo"
        continue
    }
    Write-Host "Creating public repository $repo"
    & $Gh repo create $repo --public --add-readme
    if ($LASTEXITCODE -ne 0) { throw "Could not create $repo. Retry later if rate-limited." }
    $branch = (& $Gh api "repos/$repo" --jq '.default_branch').Trim()
    if ($LASTEXITCODE -ne 0 -or -not $branch) { throw "Cannot read default branch for $repo" }
    $head = (& $Gh api "repos/$repo/git/ref/heads/$branch" --jq '.object.sha').Trim()
    if ($LASTEXITCODE -ne 0 -or -not $head) { throw "Cannot read initial commit for $repo" }
    $entries = @()
    foreach ($file in Get-ChildItem -LiteralPath $dir -Recurse -File -Force) {
        $relative = $file.FullName.Substring($dir.Length + 1).Replace('\', '/')
        if ($relative -match '(^|/)(__pycache__|artifacts|mlruns|\.git|\.venv)(/|$)' -or $relative -like '*.pyc') { continue }
        $entries += @{ path = $relative; mode = '100644'; type = 'blob'; content = [System.IO.File]::ReadAllText($file.FullName) }
    }
    $tree = Invoke-GitHubJson "repos/$repo/git/trees" 'POST' @{ tree = @($entries) }
    $commit = Invoke-GitHubJson "repos/$repo/git/commits" 'POST' @{
        message = 'Add project implementation, tests and documentation'
        tree = $tree.sha
        parents = @($head)
    }
    $null = Invoke-GitHubJson "repos/$repo/git/refs/heads/$branch" 'PATCH' @{ sha = $commit.sha; force = $false }
    Write-Host "Published https://github.com/$repo"
}

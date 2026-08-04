<#
.SYNOPSIS
    Creates the Enterprise RAG Support Platform directory structure.

.DESCRIPTION
    Safe to run repeatedly. Existing directories and files are preserved.
    By default, it creates folders in the project root (the parent of this
    script's directory). Pass -ProjectRoot to create the structure elsewhere.

.EXAMPLE
    .\scripts\setup_structure.ps1

.EXAMPLE
    .\scripts\setup_structure.ps1 -ProjectRoot C:\Projects\enterprise-rag-support-platform
#>

[CmdletBinding()]
param(
    [Parameter()]
    [string]$ProjectRoot = (Split-Path -Parent $PSScriptRoot)
)

$ErrorActionPreference = 'Stop'
$projectPath = [System.IO.Path]::GetFullPath($ProjectRoot)

$directories = @(
    'app',
    'app/agents',
    'app/api',
    'app/api/v1',
    'app/api/v1/routes',
    'app/core',
    'app/memory',
    'app/models',
    'app/prompts',
    'app/rag',
    'app/services',
    'app/tools',
    'app/utils',
    'data/documents',
    'data/embeddings',
    'data/samples',
    'docs',
    'scripts',
    'docker',
    'tests',
    '.github/workflows'
)

foreach ($directory in $directories) {
    $directoryPath = Join-Path $projectPath $directory
    New-Item -ItemType Directory -Path $directoryPath -Force | Out-Null
}

# Keep intentionally empty, versioned directories visible in Git.
$gitKeepDirectories = @(
    'app/agents',
    'app/memory',
    'app/models',
    'app/prompts',
    'app/rag',
    'app/services',
    'app/tools',
    'app/utils',
    'data/documents',
    'data/embeddings',
    'data/samples',
    'docs',
    'docker',
    '.github/workflows'
)

foreach ($directory in $gitKeepDirectories) {
    $gitKeepPath = Join-Path (Join-Path $projectPath $directory) '.gitkeep'
    if (-not (Test-Path -LiteralPath $gitKeepPath)) {
        New-Item -ItemType File -Path $gitKeepPath | Out-Null
    }
}

Write-Host "Project structure is ready: $projectPath" -ForegroundColor Green

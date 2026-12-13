<#
.SYNOPSIS
    Validates local DevSecOps pipeline prerequisites for dual-region Azure IaC deployments.
#>
param(
    [Parameter(Mandatory = $false)]
    [ValidateSet("dev", "uat", "prod")]
    [string]$Environment = "dev"
)

$ErrorActionPreference = "Stop"

$requiredTools = @("terraform", "python", "git")
foreach ($tool in $requiredTools) {
    if (-not (Get-Command $tool -ErrorAction SilentlyContinue)) {
        throw "Required CLI tool not found in PATH: $tool"
    }
}

Write-Output "All pipeline prerequisites verified for environment '$Environment'."

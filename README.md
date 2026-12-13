# Azure DevSecOps CI/CD Pipelines (Dual-Region HLD)

[![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-Reusable_Workflows-2088FF?style=for-the-badge&logo=githubactions&logoColor=white)](.github/workflows/multiregion-orchestrator.yml)
[![Checkov](https://img.shields.io/badge/Checkov-IaC_Security_Scan-00D2FF?style=for-the-badge&logo=checkmarx&logoColor=white)](.github/workflows/reusable-security-scan.yml)
[![Infracost](https://img.shields.io/badge/Infracost-FinOps_Estimation-A78BFA?style=for-the-badge&logo=terraform&logoColor=white)](.github/workflows/reusable-cost-estimation.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-10B981?style=for-the-badge)](LICENSE)

Reusable multi-stage DevSecOps pipeline templates (`validate`, `security-scan`, `cost-estimation`, `apply`, and `drift-detection`) engineered for the **India & USA Dual-Region Azure 3-Tier Landing Zone** (Azure Front Door, Application Gateway WAF v2, Azure Firewall, VPN Gateway, NSGs, Azure Bastion, Key Vault, Storage Account, Azure Policy, and Azure Monitor).

---

## Pipeline Workflow

```mermaid
flowchart LR
    Trigger["Push / PR / Cron"] --> Validate["Stage 1: Validate & Fmt"]
    Validate --> SecScan["Stage 2: Security Scan (Checkov + HLD Guardrails)"]
    Validate --> Cost["Stage 2: Cost Estimation (Infracost India + USA)"]
    SecScan --> Gate{"Branch == main?"}
    Cost --> Gate
    Gate -->|"Yes"| Apply["Stage 3: OIDC Terraform Apply"]
    Trigger -->|"Daily 02:00 UTC"| Drift["Stage 4: Drift Detection"]
```

---

## Repository Structure

```text
azure-devsecops-iac-pipelines/
├── .gitignore
├── LICENSE
├── README.md
├── .github/
│   └── workflows/
│       ├── multiregion-orchestrator.yml    # End-to-end 5-stage orchestrator
│       ├── reusable-validate.yml           # fmt + init + validate
│       ├── reusable-security-scan.yml      # Checkov + HLD security guardrails
│       ├── reusable-cost-estimation.yml    # Infracost India/USA breakdown
│       ├── reusable-apply.yml              # Azure OIDC federated apply
│       └── reusable-drift-detection.yml    # Scheduled detailed-exitcode drift check
└── scripts/
    ├── hld_security_guardrails.py          # Verifies WAF, Firewall, NSG, Bastion, Key Vault, Policy
    ├── summarize_cost_delta.py             # Formats Infracost JSON output
    ├── evaluate_drift.py                   # Evaluates Terraform drift exit codes
    └── Test-PipelinePrerequisites.ps1      # Local toolchain preflight check
```

---

## Quick-Start Commands

```bash
# Run HLD security guardrail verification against the IaC repo
python scripts/hld_security_guardrails.py --iac-root ../azure-multiregion-landing-zone-iac --env prod

# Run local PowerShell toolchain check
powershell -ExecutionPolicy Bypass -File scripts/Test-PipelinePrerequisites.ps1 -Environment dev
```

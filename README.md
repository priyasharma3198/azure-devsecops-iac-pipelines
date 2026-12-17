<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=12,24,32,45&height=160&section=header&text=Azure%20DevSecOps%20CI%2FCD%20Pipelines&fontSize=32&fontAlignY=40&desc=Automated%20Validation%2C%20Security%20Scanning%2C%20FinOps%20Cost%20Checks%20%26%20Drift%20Detection&descFontSize=15&descAlignY=64&font=Outfit" width="100%" alt="DevSecOps Pipelines Banner" />

[![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-Reusable_Workflows-2088FF?style=for-the-badge&logo=githubactions&logoColor=white)](.github/workflows/multiregion-orchestrator.yml)
[![Checkov](https://img.shields.io/badge/Checkov-IaC_Security_Scan-00D2FF?style=for-the-badge&logo=checkmarx&logoColor=white)](.github/workflows/reusable-security-scan.yml)
[![Infracost](https://img.shields.io/badge/Infracost-FinOps_Estimation-7C3AED?style=for-the-badge&logo=terraform&logoColor=white)](.github/workflows/reusable-cost-estimation.yml)
[![Drift Detection](https://img.shields.io/badge/Drift_Detection-Daily_02%3A00_UTC-EA580C?style=for-the-badge)](.github/workflows/reusable-drift-detection.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-059669?style=for-the-badge)](LICENSE)

</div>

---

## 💡 What This Project Does (In Simple Words)

Think of this repository as an **automated security & quality inspector** for cloud infrastructure changes. Whenever an engineer proposes a change to the India or USA cloud environment, these pipelines automatically check **4 things before deployment**:

1. **Does the code have syntax errors?** (`validate`)
2. **Are any security rules broken?** (e.g., someone accidentally turned on a public IP or turned off WAF/Bastion) (`security-scan`)
3. **How much will this change cost per month in India & USA?** (`cost-estimation`)
4. **Did anyone make unauthorized manual changes in Azure?** (`drift-detection`)

---

## 🔄 Pipeline Workflow

```mermaid
flowchart LR
    Trigger["⚡ Push / PR / Daily Schedule"] --> Validate["1️⃣ Validate & Fmt\n(terraform fmt + validate)"]
    Validate --> SecScan["2️⃣ Security Scan\n(Checkov + Python HLD Guardrails)"]
    Validate --> Cost["💰 Cost Estimation\n(Infracost India + USA)"]
    SecScan --> Gate{"🚦 Approved & Branch == main?"}
    Cost --> Gate
    Gate -->|"Yes"| Apply["🚀 OIDC Terraform Apply\n(Passwordless Azure Auth)"]
    Trigger -->|"Daily 02:00 UTC"| Drift["🔍 Drift Detection\n(Catch Manual Portal Changes)"]

    style Trigger fill:#F59E0B,stroke:#FDE68A,color:#0F172A
    style Validate fill:#0284C7,stroke:#7DD3FC,color:#ffffff
    style SecScan fill:#E11D48,stroke:#FDA4AF,color:#ffffff
    style Cost fill:#7C3AED,stroke:#DDD6FE,color:#ffffff
    style Gate fill:#0D9488,stroke:#99F6E4,color:#ffffff
    style Apply fill:#059669,stroke:#A7F3D0,color:#ffffff
    style Drift fill:#EA580C,stroke:#FED7AA,color:#ffffff
```

---

## 🧩 Pipeline Stages Explained

| Stage | Workflow File | Plain-English Role |
| :--- | :--- | :--- |
| **Orchestrator** | `multiregion-orchestrator.yml` | Runs all stages end-to-end across `dev`, `uat`, and `prod` |
| **1. Validate** | `reusable-validate.yml` | Verifies clean Terraform formatting and syntax before anything runs |
| **2. Security Scan** | `reusable-security-scan.yml` | Runs **Checkov** + `hld_security_guardrails.py` to enforce WAF v2, Firewall, NSGs, Bastion & Key Vault |
| **3. Cost Check** | `reusable-cost-estimation.yml` | Estimates monthly cloud spend delta for India & USA using **Infracost** |
| **4. Apply (OIDC)** | `reusable-apply.yml` | Deploys safely to Azure using passwordless **OIDC federated tokens** (zero stored secrets!) |
| **5. Drift Check** | `reusable-drift-detection.yml` | Runs daily at `02:00 UTC` to detect configuration drift between Git and live Azure |

---

## 📂 Repository Structure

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

## 🚀 Quick-Start Commands

```bash
# 1. Run Python HLD security guardrails against the Landing Zone IaC repo
python scripts/hld_security_guardrails.py --iac-root ../azure-multiregion-landing-zone-iac --env prod

# 2. Run local PowerShell toolchain readiness check
powershell -ExecutionPolicy Bypass -File scripts/Test-PipelinePrerequisites.ps1 -Environment dev
```

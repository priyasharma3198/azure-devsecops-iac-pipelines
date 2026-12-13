"""Verify mandatory HLD security controls exist in Terraform modules and environment configs."""
from __future__ import annotations

import argparse
import pathlib
import sys

REQUIRED_HLD_CONTROLS = {
    "WAF_v2": "Application Gateway WAF v2 policy",
    "azurerm_cdn_frontdoor_profile": "Azure Front Door global ingress",
    "azurerm_firewall": "Azure Firewall regional perimeter",
    "azurerm_bastion_host": "Azure Bastion admin access",
    "azurerm_network_security_group": "Subnet Network Security Groups",
    "azurerm_key_vault": "Azure Key Vault secrets store",
    "azurerm_resource_group_policy_assignment": "Azure Policy governance",
}


def scan_iac_tree(iac_root: pathlib.Path) -> list[str]:
    """Return missing HLD control identifiers across all .tf files."""
    tf_contents = "\n".join(
        path.read_text(encoding="utf-8", errors="ignore")
        for path in iac_root.rglob("*.tf")
    )
    if not tf_contents:
        return ["No Terraform (.tf) files found under iac_root"]

    missing = [
        f"{token} ({label})"
        for token, label in REQUIRED_HLD_CONTROLS.items()
        if token not in tf_contents
    ]
    return missing


def check_public_ip_hardening(iac_root: pathlib.Path, env: str) -> list[str]:
    """Fail if prod tfvars.example enables direct VM public IPs."""
    findings: list[str] = []
    if env == "prod":
        for tfvars in iac_root.rglob("prod/*.tfvars*"):
            text = tfvars.read_text(encoding="utf-8", errors="ignore")
            if "enable_vm_public_ips     = true" in text or "enable_vm_public_ips = true" in text:
                findings.append(f"Direct VM public IPs enabled in {tfvars}; route admin via Bastion.")
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate HLD security controls in IaC.")
    parser.add_argument("--iac-root", required=True, help="Path to IaC root directory")
    parser.add_argument("--env", required=True, choices=["dev", "uat", "prod"])
    args = parser.parse_args()

    root = pathlib.Path(args.iac_root)
    missing = scan_iac_tree(root)
    hardening_issues = check_public_ip_hardening(root, args.env)

    if missing or hardening_issues:
        for item in missing + hardening_issues:
            print(f"[FAIL] {item}", file=sys.stderr)
        return 1

    print(f"[PASS] All {len(REQUIRED_HLD_CONTROLS)} HLD security controls verified for {args.env}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

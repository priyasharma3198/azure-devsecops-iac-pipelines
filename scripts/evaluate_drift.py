"""Interpret terraform plan -detailed-exitcode results for scheduled drift checks."""
from __future__ import annotations

import argparse
import sys


def main() -> int:
    parser = argparse.ArgumentParser(description="Evaluate Terraform drift exit code.")
    parser.add_argument("--exit-code", required=True, type=int)
    parser.add_argument("--env", required=True)
    args = parser.parse_args()

    if args.exit_code == 0:
        print(f"[OK] No infrastructure drift detected in {args.env}.")
        return 0
    if args.exit_code == 2:
        print(f"[DRIFT] Configuration drift detected in {args.env}; review drift-plan.txt.", file=sys.stderr)
        return 2

    print(f"[ERROR] Terraform plan failed in {args.env} with exit code {args.exit_code}.", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())

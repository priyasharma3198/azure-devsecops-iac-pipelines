"""Summarize Infracost JSON output for the dual-region India & USA architecture."""
from __future__ import annotations

import argparse
import json
import pathlib


def summarize(infracost_json: pathlib.Path, env: str) -> str:
    data = json.loads(infracost_json.read_text(encoding="utf-8"))
    total_monthly = float(data.get("totalMonthlyCost", "0") or 0)
    projects = data.get("projects", [])
    lines = [
        f"### FinOps Cost Estimate ({env.upper()})",
        f"- Estimated Total Monthly Cost: ${total_monthly:,.2f}",
        f"- Projects Evaluated: {len(projects)}",
    ]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Summarize Infracost JSON breakdown.")
    parser.add_argument("--input", required=True, help="Path to infracost.json")
    parser.add_argument("--env", required=True, help="Environment name")
    args = parser.parse_args()
    print(summarize(pathlib.Path(args.input), args.env))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

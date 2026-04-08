from __future__ import annotations

import argparse

from edge_deploy_qa.loader import load_inventory, load_release
from edge_deploy_qa.reporting import write_json_report, write_markdown_report
from edge_deploy_qa.rollout import simulate_rollout
from edge_deploy_qa.verifier import verify_inventory


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Edge Deploy QA Kit")
    subparsers = parser.add_subparsers(dest="command", required=True)

    verify = subparsers.add_parser("verify", help="Run compatibility verification")
    verify.add_argument("--inventory", required=True)
    verify.add_argument("--release", required=True)
    verify.add_argument("--json-out", default="reports/verification_report.json")

    rollout = subparsers.add_parser("simulate-rollout", help="Verify and simulate rollout")
    rollout.add_argument("--inventory", required=True)
    rollout.add_argument("--release", required=True)
    rollout.add_argument("--json-out", default="reports/rollout_report.json")
    rollout.add_argument("--md-out", default="reports/verification_report.md")

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    devices = load_inventory(args.inventory)
    release = load_release(args.release)
    verification_report = verify_inventory(devices, release)

    if args.command == "verify":
        write_json_report(verification_report, args.json_out)
        print(f"Verification completed. Saved {args.json_out}")
        return

    rollout_report = simulate_rollout(verification_report)
    write_json_report(rollout_report, args.json_out)
    write_markdown_report(verification_report, rollout_report, args.md_out)
    print(f"Rollout simulation completed. Saved {args.json_out} and {args.md_out}")


if __name__ == "__main__":
    main()

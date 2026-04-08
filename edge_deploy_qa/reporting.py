from __future__ import annotations

import json
from pathlib import Path


def write_json_report(report: dict, output_path: str) -> None:
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(report, indent=2), encoding="utf-8")


def write_markdown_report(verification_report: dict, rollout_report: dict, output_path: str) -> None:
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    lines = [
        "# Edge Deploy Verification Report",
        "",
        f"- Release version: **{verification_report['release_version']}**",
        f"- Total devices: **{verification_report['total_devices']}**",
        f"- Passed: **{verification_report['passed_count']}**",
        f"- Failed: **{verification_report['failed_count']}**",
        "",
        "## Device results",
        "",
        "| Hostname | Status | Notes |",
        "|---|---|---|",
    ]

    for item in verification_report["results"]:
        status = "PASS" if item["passed"] else "FAIL"
        notes = "; ".join(item["reasons"])
        lines.append(f"| {item['hostname']} | {status} | {notes} |")

    lines.extend(
        [
            "",
            "## Rollout simulation",
            "",
            f"- Upgraded devices: **{rollout_report['summary']['upgraded_count']}**",
            f"- Skipped devices: **{rollout_report['summary']['skipped_count']}**",
            "",
        ]
    )

    path.write_text("\n".join(lines) + "\n", encoding="utf-8")

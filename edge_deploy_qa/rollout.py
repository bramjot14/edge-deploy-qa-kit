from __future__ import annotations


def simulate_rollout(verification_report: dict) -> dict:
    upgraded = []
    skipped = []

    for item in verification_report["results"]:
        if item["passed"]:
            upgraded.append(
                {
                    "hostname": item["hostname"],
                    "result": "upgraded",
                    "version": item["target_version"],
                }
            )
        else:
            skipped.append(
                {
                    "hostname": item["hostname"],
                    "result": "skipped",
                    "reason": "; ".join(item["reasons"]),
                }
            )

    return {
        "release_version": verification_report["release_version"],
        "upgraded": upgraded,
        "skipped": skipped,
        "summary": {
            "upgraded_count": len(upgraded),
            "skipped_count": len(skipped),
        },
    }

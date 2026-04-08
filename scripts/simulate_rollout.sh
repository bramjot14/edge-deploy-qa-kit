#!/usr/bin/env bash
set -euo pipefail

python -m edge_deploy_qa.cli simulate-rollout   --inventory inventory/devices.json   --release releases/release_2026_04.json   --json-out reports/rollout_report.json   --md-out reports/verification_report.md

# Requirements

## Problem statement
Before rolling out a software or firmware package across a mixed device fleet, QA must verify compatibility, environment readiness, and upgrade policy compliance.

## User stories
1. As a QA engineer, I need a repeatable compatibility check so that I can confirm only supported devices are upgraded.
2. As a QA engineer, I need to reject active or blocked devices so that rollout evidence matches customer expectations.
3. As a project manager, I need a clear report showing pass/fail counts so that sign-off decisions are easy to review.
4. As a QA teammate, I need bug regression coverage for path handling and device-state validation.

## Acceptance criteria
- Inventory and release manifest load from file paths, including Windows-style paths.
- Unsupported models, OS values, ports, device states, and blocked devices must fail validation.
- Verification and rollout reports are written to disk.
- The project includes cross-platform run scripts and CI.

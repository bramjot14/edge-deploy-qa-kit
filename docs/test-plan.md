# Test Plan

## Scope
- Inventory and release manifest loading
- Verification rules for compatibility and readiness
- Rollout simulation
- Regression coverage for previously reported bugs
- Cross-platform file path and shell execution notes

## Test approach
- **Smoke:** verify baseline inventory against the release manifest.
- **Functional:** inspect each rule independently (model, OS, RAM, disk, ports, device state, policy block).
- **Regression:** confirm Windows-style path loading and busy device rejection remain fixed.
- **Documentation review:** ensure report outputs are understandable for project managers and distributed QA teammates.

## Entry criteria
- Python 3.11 available
- `inventory/devices.json` and `releases/release_2026_04.json` present

## Exit criteria
- pytest passes
- Reports generated in `reports/`
- No open critical defects in the release checklist

# Test Cases

| ID | Title | Preconditions | Steps | Expected Result | Type |
|---|---|---|---|---|---|
| ED-001 | Baseline verification report generated | Dependencies installed | Run `python -m edge_deploy_qa.cli verify` | JSON report is created in `reports/` | Smoke |
| ED-002 | Eligible encoder passes verification | Baseline data | Verify `enc-qa-01` against release manifest | Result is PASS | Functional |
| ED-003 | Maintenance device is rejected | Baseline data | Verify `mv-qa-02` | Result is FAIL with idle-state reason | Functional |
| ED-004 | Unsupported gateway is rejected | Baseline data | Verify `gw-stage-01` | Result is FAIL with model/type/resource reasons | Negative |
| ED-005 | Blocked device is skipped in rollout | Baseline data | Run rollout simulation | `playout-01` appears in skipped list | Regression |
| ED-006 | Windows-style path still loads release manifest | Temp release file exists | Load release file using backslash path | Release loads successfully | Regression |

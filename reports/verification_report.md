# Edge Deploy Verification Report

- Release version: **4.3.0**
- Total devices: **4**
- Passed: **1**
- Failed: **3**

## Device results

| Hostname | Status | Notes |
|---|---|---|
| enc-qa-01 | PASS | Ready for upgrade. |
| mv-qa-02 | FAIL | Device state must be idle before upgrade. Observed: maintenance. |
| gw-stage-01 | FAIL | Unsupported device type: gateway.; Unsupported model: EVT-GW-5.; Insufficient RAM: 4 GB.; Insufficient disk: 32 GB.; Missing required ports: [443]. |
| playout-01 | FAIL | Device is blocked for maintenance or policy reasons. |

## Rollout simulation

- Upgraded devices: **1**
- Skipped devices: **3**


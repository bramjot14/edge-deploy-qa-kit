# BUG-202 - Busy devices incorrectly marked ready

- **Severity:** High
- **Environment:** Ubuntu 24.04
- **Build:** 0.9.0
- **Reporter:** Bramjot Singh

## Summary
A multiviewer in active use could appear eligible for rollout because the busy-state validation was incomplete.

## Expected result
Only `idle` devices should pass verification.

## Actual result
Busy devices were not always rejected, increasing rollout risk.

## Validation after fix
Regression test added and passing. Busy devices now fail with a clear reason.

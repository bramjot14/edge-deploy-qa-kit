# Defect Validation Log

## BUG-201 - Windows manifest path parsing
- **Issue:** Windows-style paths were not normalized correctly.
- **Original impact:** Testers on Windows could not load manifests using copied file paths.
- **Validation method:** Added regression test `test_bug_201_windows_style_manifest_path_is_supported`.
- **Current result:** PASS

## BUG-202 - Busy devices were incorrectly eligible for rollout
- **Issue:** Earlier logic did not consistently block non-idle devices.
- **Validation method:** Added regression test `test_bug_202_busy_device_is_rejected_for_upgrade`.
- **Current result:** PASS

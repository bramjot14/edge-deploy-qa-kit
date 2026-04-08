# BUG-201 - Windows manifest path parsing fails

- **Severity:** Medium
- **Environment:** Windows 11
- **Build:** 0.8.0
- **Reporter:** Bramjot Singh

## Summary
When a tester copied a Windows path into the CLI, the manifest failed to load because the backslash format was not normalized.

## Expected result
The CLI should accept both POSIX-style and Windows-style file paths.

## Actual result
The tool raised a file loading error and blocked release verification.

## Validation after fix
Regression test added and passing.

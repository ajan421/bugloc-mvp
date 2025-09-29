# Bug Report: Division by zero not handled in calculator.div

- ID: BUG-001
- Component: sample_project/calculator.py
- Severity: High
- Priority: P1
- Environment: Python 3.13, pytest, coverage

## Summary
Calling `div(a, b)` with `b == 0` raises `ZeroDivisionError`. The function lacks a zero-check. Consumers like `services.safe_divide_str` expect safe behavior.

## Steps to Reproduce
1. Import `div` from `sample_project.calculator`.
2. Call `div(10, 0)`.

## Expected
Graceful handling of division by zero (sentinel like `inf` or a clear, domain-specific error), consistent with callers.

## Actual
`ZeroDivisionError: division by zero` thrown from `calculator.div`.

## Suspected Root Cause
`div` directly returns `a / b` without validating `b`.

## Impact
Breaks flows that depend on safe division; inconsistent behavior across services.

## Suggested Fix
Add a zero check in `div` and align service expectations/tests accordingly.

"""Service layer composing utilities; used to create more execution paths."""

from .calculator import add, sub, mul, div, mean
from .string_ops import normalize_ws

def summarize_numbers(nums):
    total = 0
    for n in nums:
        total = add(total, n)
    avg = mean(nums)
    return {"sum": total, "avg": avg}

def safe_divide_str(a, b):
    # Intentionally rely on buggy div() to exercise failing path
    try:
        val = div(a, b)
    except ZeroDivisionError:
        return "inf"
    return normalize_ws(f" {val} ")



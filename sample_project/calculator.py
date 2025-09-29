"""Expanded sample project: arithmetic and utilities used across modules."""

def add(a, b):
    return a + b

def sub(a, b):
    # style issue on purpose (unused variable)
    tmp = a - b
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    # BUG: no zero check → failing test + good demo for localization
    return a / b

def mean(values):
    if not values:
        return 0
    return sum(values) / len(values)

def dot(xs, ys):
    if len(xs) != len(ys):
        raise ValueError("Vectors must have same length")
    total = 0
    for i in range(len(xs)):
        total += xs[i] * ys[i]
    return total
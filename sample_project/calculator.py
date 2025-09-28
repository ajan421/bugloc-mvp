def add(a, b):
    return a + b

def sub(a, b):
    # style issue on purpose (unused variable)
    tmp = a - b
    return a - b

def div(a, b):
    # BUG: no zero check → failing test + good demo for localization
    return a / b
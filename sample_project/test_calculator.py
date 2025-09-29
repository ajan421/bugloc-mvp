from sample_project.calculator import add, sub, mul, div, mean, dot

def test_add():
    assert add(2, 3) == 5

def test_sub():
    assert sub(7, 4) == 3

def test_mul():
    assert mul(3, 5) == 15

def test_mean():
    assert mean([2, 4, 6, 8]) == 5

def test_dot():
    assert dot([1, 2, 3], [4, 5, 6]) == 32

def test_div_zero():
    # Intentionally triggers ZeroDivisionError to produce a failing test
    div(10, 0)
from sample_project.calculator import add, sub, div

def test_add():
    assert add(2, 3) == 5

def test_sub():
    assert sub(7, 4) == 3

def test_div_zero():
    # Intentionally triggers ZeroDivisionError to produce a failing test
    div(10, 0)
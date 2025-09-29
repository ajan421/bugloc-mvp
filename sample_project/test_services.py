from sample_project.services import summarize_numbers, safe_divide_str

def test_summarize_numbers():
    s = summarize_numbers([1, 2, 3, 4])
    assert s["sum"] == 10
    assert s["avg"] == 2.5

def test_safe_divide_str_zero():
    # Should return 'inf' for division by zero path
    assert safe_divide_str(10, 0) == "inf"



def add3s(a, b, c):
    return a + b + c

def test_add():
    assert add3s(1, 2, 3) == 6
    assert add3s(-1, -2, -3) == -6
    assert add3s(0, 0, 0) == 0
    assert add3s(1.5, 2.5, 3.5) == 7.5
    assert add3s(-1.5, -2.5, -3.5) == -7.5
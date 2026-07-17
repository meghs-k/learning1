from app.calculator import add
from app.calculator import subtract
from app.calculator import divide


def test_add():
    assert add(2, 3) == 5

def test_subtract():
    assert subtract(5, 3) == 2

def test_divide():
    assert divide(6,2) == 3
    assert divide(10,10) == 1

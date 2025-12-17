import pytest

def test_addition_exists():

    from calculator import Calculator
    
    calc = Calculator()
    
    result = calc.add(2, 3)
    assert result == 5, "2 + 3 должно быть 5"
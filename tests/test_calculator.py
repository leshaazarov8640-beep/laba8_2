def test_subtraction_exists():
    from calculator import Calculator
    
    calc = Calculator()
    
    result = calc.subtract(10, 4)
    assert result == 6, "10 - 4 должно быть 6"
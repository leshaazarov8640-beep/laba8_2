def test_subtraction_different_numbers():
    from calculator import Calculator
    
    calc = Calculator()
    
    result = calc.subtract(20, 5)
    assert result == 15, "20 - 5 должно быть 15"
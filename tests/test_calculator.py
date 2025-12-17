def test_addition_with_different_numbers():
    from calculator import Calculator
    
    calc = Calculator()
    
    result = calc.add(10, 20)
    assert result == 30, "10 + 20 должно быть 30"
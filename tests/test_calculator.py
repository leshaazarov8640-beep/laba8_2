def test_calculate_method():
    from calculator import Calculator
    
    calc = Calculator()
    
    assert calc.calculate('+', 5, 3) == 8
    assert calc.calculate('-', 10, 4) == 6
    assert calc.calculate('/', 15, 3) == 5
import pytest

class Calculator:
    """Простой калькулятор с базовыми операциями"""
    
    def add(self, a: float, b: float) -> float:
        """Сложение двух чисел"""
        return a + b
    
    def subtract(self, a: float, b: float) -> float:
        """Вычитание"""
        return a - b
    
    def multiply(self, a: float, b: float) -> float:
        """Умножение"""
        return a * b
    
    def divide(self, a: float, b: float) -> float:
        """Деление с проверкой на ноль"""
        if b == 0:
            raise ValueError("На ноль нельзя делить")
        return a / b

def test_addition():
    calc = Calculator()
    assert calc.add(5, 3) == 8

def test_subtraction():
    calc = Calculator()
    assert calc.subtract(10, 4) == 6

def test_multiplication():
    calc = Calculator()
    assert calc.multiply(7, 6) == 42

def test_division():
    calc = Calculator()
    assert calc.divide(15, 3) == 5

def test_division_by_zero():
    calc = Calculator()
    with pytest.raises(ValueError, match="На ноль нельзя делить"):
        calc.divide(10, 0)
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
    
    def calculate(self, operation: str, a: float, b: float) -> float:
        """Универсальный метод для вычислений"""
        operations = {
            '+': self.add,
            '-': self.subtract,
            '*': self.multiply,
            '/': self.divide
        }
        
        if operation not in operations:
            raise ValueError(f"Неподдерживаемая операция: {operation}")
        
        return operations[operation](a, b)


# Пример использования калькулятора
if __name__ == "__main__":
    calc = Calculator()
    
    print("=== Демонстрация калькулятора ===")
    print(f"5 + 3 = {calc.add(5, 3)}")
    print(f"10 - 4 = {calc.subtract(10, 4)}")
    print(f"7 * 6 = {calc.multiply(7, 6)}")
    print(f"15 / 3 = {calc.divide(15, 3)}")
    
    # Использование универсального метода
    print(f"20 + 5 = {calc.calculate('+', 20, 5)}")
    
    try:
        calc.divide(10, 0)
    except ValueError as e:
        print(f"Ошибка: {e}")
class Calculator:

    def add(self, a: float, b: float) -> float:
        return a + b
    
    def subtract(self, a: float, b: float) -> float:
        return a - b
    
    def divide(self, a: float, b: float) -> float:
        if b == 0:
            raise ValueError("На ноль нельзя делить")
        return a / b
    
    def calculate(self, operation: str, a: float, b: float) -> float:
        operations = {
            '+': self.add,
            '-': self.subtract,
            '/': self.divide
        }
        
        if operation not in operations:
            raise ValueError(f"Неподдерживаемая операция: {operation}")
        
        return operations[operation](a, b)
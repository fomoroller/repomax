#!/usr/bin/env python3
"""
Placeholder Python code for file1.py
"""

class SimpleCalculator:
    """
    A basic calculator class with simple operations
    """
    def __init__(self, initial_value=0):
        self.value = initial_value
    
    def add(self, x):
        self.value += x
        return self.value
    
    def subtract(self, x):
        self.value -= x
        return self.value
    
    def multiply(self, x):
        self.value *= x
        return self.value
    
    def divide(self, x):
        if x == 0:
            raise ValueError("Cannot divide by zero")
        self.value /= x
        return self.value

if __name__ == "__main__":
    calc = SimpleCalculator(10)
    print(f"Initial value: {calc.value}")
    print(f"After adding 5: {calc.add(5)}")
    print(f"After subtracting 3: {calc.subtract(3)}")
    print("This is a placeholder script in file1.py")
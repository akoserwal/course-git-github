"""
Basic Mathematical Operations

This module provides fundamental arithmetic operations for the calculator.
These operations form the core functionality and demonstrate basic Git workflows.

Operations included:
- Addition
- Subtraction  
- Multiplication
- Division (with zero-division protection)
"""

from typing import Union

Number = Union[int, float]


class BasicOperations:
    """
    A class containing basic mathematical operations.
    
    This class provides static methods for fundamental arithmetic operations
    that are commonly used in calculator applications.
    """
    
    @staticmethod
    def add(a: Number, b: Number) -> Number:
        """
        Add two numbers together.
        
        Args:
            a (Number): First number
            b (Number): Second number
            
        Returns:
            Number: Sum of a and b
            
        Example:
            >>> BasicOperations.add(5, 3)
            8
            >>> BasicOperations.add(2.5, 1.5)
            4.0
        """
        return a + b
    
    @staticmethod
    def subtract(a: Number, b: Number) -> Number:
        """
        Subtract second number from first number.
        
        Args:
            a (Number): Number to subtract from
            b (Number): Number to subtract
            
        Returns:
            Number: Difference of a and b (a - b)
            
        Example:
            >>> BasicOperations.subtract(10, 3)
            7
            >>> BasicOperations.subtract(5.5, 2.2)
            3.3
        """
        return a - b
    
    @staticmethod
    def multiply(a: Number, b: Number) -> Number:
        """
        Multiply two numbers together.
        
        Args:
            a (Number): First number
            b (Number): Second number
            
        Returns:
            Number: Product of a and b
            
        Example:
            >>> BasicOperations.multiply(4, 5)
            20
            >>> BasicOperations.multiply(2.5, 4)
            10.0
        """
        return a * b
    
    @staticmethod
    def divide(a: Number, b: Number) -> Number:
        """
        Divide first number by second number.
        
        Args:
            a (Number): Dividend (number to be divided)
            b (Number): Divisor (number to divide by)
            
        Returns:
            Number: Quotient of a divided by b
            
        Raises:
            ValueError: If attempting to divide by zero
            
        Example:
            >>> BasicOperations.divide(15, 3)
            5.0
            >>> BasicOperations.divide(7, 2)
            3.5
        """
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b
    
    @staticmethod
    def modulo(a: Number, b: Number) -> Number:
        """
        Calculate remainder of division (modulo operation).
        
        Args:
            a (Number): Dividend
            b (Number): Divisor
            
        Returns:
            Number: Remainder of a divided by b
            
        Raises:
            ValueError: If attempting to modulo by zero
            
        Example:
            >>> BasicOperations.modulo(10, 3)
            1
            >>> BasicOperations.modulo(15, 4)
            3
        """
        if b == 0:
            raise ValueError("Cannot perform modulo by zero")
        return a % b
    
    @staticmethod
    def integer_divide(a: Number, b: Number) -> int:
        """
        Perform integer division (floor division).
        
        Args:
            a (Number): Dividend
            b (Number): Divisor
            
        Returns:
            int: Integer result of division (floor of a / b)
            
        Raises:
            ValueError: If attempting to divide by zero
            
        Example:
            >>> BasicOperations.integer_divide(17, 5)
            3
            >>> BasicOperations.integer_divide(20, 6)
            3
        """
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return int(a // b)


# Convenience functions for direct import
def add(a: Number, b: Number) -> Number:
    """Convenience function for addition."""
    return BasicOperations.add(a, b)


def subtract(a: Number, b: Number) -> Number:
    """Convenience function for subtraction."""
    return BasicOperations.subtract(a, b)


def multiply(a: Number, b: Number) -> Number:
    """Convenience function for multiplication."""
    return BasicOperations.multiply(a, b)


def divide(a: Number, b: Number) -> Number:
    """Convenience function for division."""
    return BasicOperations.divide(a, b)


def modulo(a: Number, b: Number) -> Number:
    """Convenience function for modulo operation."""
    return BasicOperations.modulo(a, b)


def integer_divide(a: Number, b: Number) -> int:
    """Convenience function for integer division."""
    return BasicOperations.integer_divide(a, b)
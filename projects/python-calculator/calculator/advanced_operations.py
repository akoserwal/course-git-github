"""
Advanced Mathematical Operations

This module provides advanced mathematical functions for the calculator.
These operations demonstrate more complex Git workflows including feature branches
and collaborative development scenarios.

Operations included:
- Power and square root
- Factorial and combinations
- Logarithmic functions
- Trigonometric functions
"""

import math
from typing import Union

Number = Union[int, float]


class AdvancedOperations:
    """
    A class containing advanced mathematical operations.
    
    This class provides static methods for complex mathematical operations
    that extend the calculator's capabilities beyond basic arithmetic.
    """
    
    @staticmethod
    def power(base: Number, exponent: Number) -> Number:
        """
        Raise base to the power of exponent.
        
        Args:
            base (Number): The base number
            exponent (Number): The exponent
            
        Returns:
            Number: base raised to the power of exponent
            
        Example:
            >>> AdvancedOperations.power(2, 3)
            8
            >>> AdvancedOperations.power(5, 0.5)
            2.23606797749979
        """
        return base ** exponent
    
    @staticmethod
    def square_root(number: Number) -> float:
        """
        Calculate the square root of a number.
        
        Args:
            number (Number): The number to find square root of
            
        Returns:
            float: Square root of the number
            
        Raises:
            ValueError: If number is negative
            
        Example:
            >>> AdvancedOperations.square_root(16)
            4.0
            >>> AdvancedOperations.square_root(2)
            1.4142135623730951
        """
        if number < 0:
            raise ValueError("Cannot calculate square root of negative number")
        return math.sqrt(number)
    
    @staticmethod
    def factorial(n: int) -> int:
        """
        Calculate the factorial of a non-negative integer.
        
        Args:
            n (int): Non-negative integer
            
        Returns:
            int: Factorial of n (n!)
            
        Raises:
            ValueError: If n is negative or not an integer
            
        Example:
            >>> AdvancedOperations.factorial(5)
            120
            >>> AdvancedOperations.factorial(0)
            1
        """
        if not isinstance(n, int):
            raise ValueError("Factorial is only defined for integers")
        if n < 0:
            raise ValueError("Factorial is not defined for negative numbers")
        
        return math.factorial(n)
    
    @staticmethod
    def logarithm(number: Number, base: Number = math.e) -> float:
        """
        Calculate logarithm of number with specified base.
        
        Args:
            number (Number): Number to calculate logarithm of
            base (Number): Base of logarithm (default: e for natural log)
            
        Returns:
            float: Logarithm of number with specified base
            
        Raises:
            ValueError: If number <= 0 or base <= 0 or base == 1
            
        Example:
            >>> AdvancedOperations.logarithm(8, 2)
            3.0
            >>> AdvancedOperations.logarithm(10, 10)
            1.0
        """
        if number <= 0:
            raise ValueError("Logarithm is only defined for positive numbers")
        if base <= 0 or base == 1:
            raise ValueError("Base must be positive and not equal to 1")
        
        if base == math.e:
            return math.log(number)
        elif base == 10:
            return math.log10(number)
        elif base == 2:
            return math.log2(number)
        else:
            return math.log(number) / math.log(base)
    
    @staticmethod
    def sine(angle: Number, degrees: bool = False) -> float:
        """
        Calculate sine of an angle.
        
        Args:
            angle (Number): Angle value
            degrees (bool): If True, angle is in degrees; if False, in radians
            
        Returns:
            float: Sine of the angle
            
        Example:
            >>> AdvancedOperations.sine(math.pi / 2)
            1.0
            >>> AdvancedOperations.sine(90, degrees=True)
            1.0
        """
        if degrees:
            angle = math.radians(angle)
        return math.sin(angle)
    
    @staticmethod
    def cosine(angle: Number, degrees: bool = False) -> float:
        """
        Calculate cosine of an angle.
        
        Args:
            angle (Number): Angle value
            degrees (bool): If True, angle is in degrees; if False, in radians
            
        Returns:
            float: Cosine of the angle
            
        Example:
            >>> AdvancedOperations.cosine(0)
            1.0
            >>> AdvancedOperations.cosine(90, degrees=True)
            6.123233995736766e-17
        """
        if degrees:
            angle = math.radians(angle)
        return math.cos(angle)
    
    @staticmethod
    def tangent(angle: Number, degrees: bool = False) -> float:
        """
        Calculate tangent of an angle.
        
        Args:
            angle (Number): Angle value
            degrees (bool): If True, angle is in degrees; if False, in radians
            
        Returns:
            float: Tangent of the angle
            
        Example:
            >>> AdvancedOperations.tangent(math.pi / 4)
            0.9999999999999999
            >>> AdvancedOperations.tangent(45, degrees=True)
            0.9999999999999999
        """
        if degrees:
            angle = math.radians(angle)
        return math.tan(angle)
    
    @staticmethod
    def absolute_value(number: Number) -> Number:
        """
        Calculate absolute value of a number.
        
        Args:
            number (Number): Input number
            
        Returns:
            Number: Absolute value of the number
            
        Example:
            >>> AdvancedOperations.absolute_value(-5)
            5
            >>> AdvancedOperations.absolute_value(3.14)
            3.14
        """
        return abs(number)
    
    @staticmethod
    def ceiling(number: Number) -> int:
        """
        Round number up to nearest integer.
        
        Args:
            number (Number): Number to round up
            
        Returns:
            int: Smallest integer greater than or equal to number
            
        Example:
            >>> AdvancedOperations.ceiling(4.1)
            5
            >>> AdvancedOperations.ceiling(-2.9)
            -2
        """
        return math.ceil(number)
    
    @staticmethod
    def floor(number: Number) -> int:
        """
        Round number down to nearest integer.
        
        Args:
            number (Number): Number to round down
            
        Returns:
            int: Largest integer less than or equal to number
            
        Example:
            >>> AdvancedOperations.floor(4.9)
            4
            >>> AdvancedOperations.floor(-2.1)
            -3
        """
        return math.floor(number)


# Convenience functions for direct import
def power(base: Number, exponent: Number) -> Number:
    """Convenience function for power operation."""
    return AdvancedOperations.power(base, exponent)


def sqrt(number: Number) -> float:
    """Convenience function for square root."""
    return AdvancedOperations.square_root(number)


def factorial(n: int) -> int:
    """Convenience function for factorial."""
    return AdvancedOperations.factorial(n)


def log(number: Number, base: Number = math.e) -> float:
    """Convenience function for logarithm."""
    return AdvancedOperations.logarithm(number, base)


def sin(angle: Number, degrees: bool = False) -> float:
    """Convenience function for sine."""
    return AdvancedOperations.sine(angle, degrees)


def cos(angle: Number, degrees: bool = False) -> float:
    """Convenience function for cosine."""
    return AdvancedOperations.cosine(angle, degrees)


def tan(angle: Number, degrees: bool = False) -> float:
    """Convenience function for tangent."""
    return AdvancedOperations.tangent(angle, degrees)


def abs_val(number: Number) -> Number:
    """Convenience function for absolute value."""
    return AdvancedOperations.absolute_value(number)
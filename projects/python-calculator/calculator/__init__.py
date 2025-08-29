"""
Python Calculator Package

A comprehensive calculator package demonstrating Git workflows with Python code.
This package provides basic and advanced mathematical operations with a clean API.

Modules:
    basic_operations: Fundamental arithmetic operations (+, -, *, /)
    advanced_operations: Advanced mathematical functions (sqrt, power, factorial)
    calculator: Main calculator class and evaluation engine
    utils: Utility functions for display and formatting

Usage:
    from calculator import Calculator
    calc = Calculator()
    result = calc.evaluate("5 + 3 * 2")
"""

__version__ = "1.0.0"
__author__ = "Git & GitHub Course"
__email__ = "course@example.com"

# Import main classes for convenient access
from .calculator import Calculator
from .basic_operations import BasicOperations
from .advanced_operations import AdvancedOperations

__all__ = [
    "Calculator",
    "BasicOperations", 
    "AdvancedOperations"
]
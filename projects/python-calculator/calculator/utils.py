"""
Utility Functions

Helper functions for the calculator application including display formatting,
input validation, and user interface elements. This module demonstrates
utility organization and modular design principles.

Functions:
- Display helpers (welcome, help, formatting)
- Input validation and parsing
- Number format conversion
- Configuration management
"""

import sys
from typing import Union, List, Optional

Number = Union[int, float]


def display_welcome():
    """
    Display welcome message and application information.
    """
    print("=" * 60)
    print("🧮 PYTHON CALCULATOR")
    print("=" * 60)
    print("A Git & GitHub Course Project")
    print("Version: 1.0.0")
    print("")
    print("This calculator demonstrates Git workflows with Python code.")
    print("Features: Basic math, advanced functions, memory, and history.")
    print("=" * 60)


def display_help():
    """
    Display help information about available commands and operations.
    """
    help_text = """
📚 CALCULATOR HELP

🔢 BASIC OPERATIONS:
   Addition:       5 + 3
   Subtraction:    10 - 4
   Multiplication: 6 * 7
   Division:       15 / 3
   Modulo:         17 % 5
   Power:          2 ** 3 or 2 ^ 3

🧮 ADVANCED FUNCTIONS:
   sqrt(16)        → Square root
   pow(2, 3)       → Power function
   factorial(5)    → Factorial (5!)
   log(100, 10)    → Logarithm with base
   ln(2.718)       → Natural logarithm
   log10(1000)     → Base-10 logarithm
   sin(90)         → Sine (degrees)
   cos(0)          → Cosine (degrees)
   tan(45)         → Tangent (degrees)
   abs(-5)         → Absolute value
   ceil(4.2)       → Round up
   floor(4.8)      → Round down

💾 MEMORY COMMANDS:
   memory store 42     → Store value in memory
   memory recall       → Show memory value
   memory clear        → Clear memory
   memory add 10       → Add to memory
   memory subtract 5   → Subtract from memory

📋 HISTORY COMMANDS:
   history         → Show calculation history
   clear           → Clear history

🎮 GENERAL COMMANDS:
   help            → Show this help
   quit / exit / q → Exit calculator

📝 EXAMPLES:
   Calculator> 5 + 3 * 2
   Result: 11

   Calculator> sqrt(16) + pow(2, 3)
   Result: 12.0

   Calculator> memory store 100
   Calculator> memory add 50
   Calculator> memory recall
   Memory: 150
"""
    print(help_text)


def format_number(number: Number, precision: int = 10) -> str:
    """
    Format a number for display with appropriate precision.
    
    Args:
        number (Number): Number to format
        precision (int): Maximum decimal places to show
        
    Returns:
        str: Formatted number string
        
    Example:
        >>> format_number(3.14159, 2)
        '3.14'
        >>> format_number(42.0)
        '42'
    """
    if isinstance(number, int):
        return str(number)
    
    # Remove trailing zeros and decimal point if not needed
    formatted = f"{number:.{precision}f}".rstrip('0').rstrip('.')
    
    # Handle scientific notation for very large or small numbers
    if abs(number) >= 1e10 or (abs(number) < 1e-4 and number != 0):
        return f"{number:.{precision}e}"
    
    return formatted if formatted else "0"


def parse_number(text: str) -> Number:
    """
    Parse a string into a number (int or float).
    
    Args:
        text (str): String representation of a number
        
    Returns:
        Number: Parsed number
        
    Raises:
        ValueError: If text cannot be parsed as a number
        
    Example:
        >>> parse_number("42")
        42
        >>> parse_number("3.14")
        3.14
    """
    text = text.strip()
    
    # Handle different number formats
    if text.lower() in ['pi', 'π']:
        return 3.141592653589793
    elif text.lower() == 'e':
        return 2.718281828459045
    
    # Try to parse as integer first, then float
    try:
        if '.' in text or 'e' in text.lower():
            return float(text)
        else:
            return int(text)
    except ValueError:
        raise ValueError(f"Invalid number format: {text}")


def validate_expression(expression: str) -> bool:
    """
    Validate that an expression contains only allowed characters.
    
    Args:
        expression (str): Expression to validate
        
    Returns:
        bool: True if expression is valid, False otherwise
    """
    # Define allowed characters for mathematical expressions
    allowed_chars = set('0123456789+-*/().%^√πe ')
    allowed_functions = ['sqrt', 'pow', 'factorial', 'log', 'ln', 'log10',
                        'sin', 'cos', 'tan', 'abs', 'ceil', 'floor']
    
    # Remove function names for validation
    temp_expr = expression
    for func in allowed_functions:
        temp_expr = temp_expr.replace(func, '')
    
    # Check if all remaining characters are allowed
    return all(c in allowed_chars for c in temp_expr)


def convert_to_binary(number: int) -> str:
    """
    Convert an integer to binary representation.
    
    Args:
        number (int): Integer to convert
        
    Returns:
        str: Binary representation
        
    Example:
        >>> convert_to_binary(10)
        '0b1010'
    """
    return bin(number)


def convert_to_hexadecimal(number: int) -> str:
    """
    Convert an integer to hexadecimal representation.
    
    Args:
        number (int): Integer to convert
        
    Returns:
        str: Hexadecimal representation
        
    Example:
        >>> convert_to_hexadecimal(255)
        '0xff'
    """
    return hex(number)


def convert_to_octal(number: int) -> str:
    """
    Convert an integer to octal representation.
    
    Args:
        number (int): Integer to convert
        
    Returns:
        str: Octal representation
        
    Example:
        >>> convert_to_octal(64)
        '0o100'
    """
    return oct(number)


def get_number_info(number: Number) -> dict:
    """
    Get comprehensive information about a number.
    
    Args:
        number (Number): Number to analyze
        
    Returns:
        dict: Dictionary containing number information
        
    Example:
        >>> get_number_info(42)
        {'value': 42, 'type': 'integer', 'binary': '0b101010', ...}
    """
    info = {
        'value': number,
        'type': 'integer' if isinstance(number, int) else 'float',
        'absolute': abs(number),
        'sign': 'positive' if number > 0 else 'negative' if number < 0 else 'zero'
    }
    
    if isinstance(number, int):
        info.update({
            'binary': convert_to_binary(number),
            'hexadecimal': convert_to_hexadecimal(number),
            'octal': convert_to_octal(number),
            'is_even': number % 2 == 0,
            'is_prime': is_prime(number) if number > 1 else False
        })
    else:
        info.update({
            'integer_part': int(number),
            'fractional_part': number - int(number),
            'rounded': round(number),
            'ceiling': int(number) + (1 if number > int(number) else 0),
            'floor': int(number)
        })
    
    return info


def is_prime(n: int) -> bool:
    """
    Check if a number is prime.
    
    Args:
        n (int): Number to check
        
    Returns:
        bool: True if number is prime, False otherwise
        
    Example:
        >>> is_prime(17)
        True
        >>> is_prime(15)
        False
    """
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    return True


def create_calculation_summary(expression: str, result: Number, 
                             execution_time: float = None) -> str:
    """
    Create a formatted summary of a calculation.
    
    Args:
        expression (str): The calculated expression
        result (Number): The result of the calculation
        execution_time (float): Time taken to calculate (optional)
        
    Returns:
        str: Formatted calculation summary
    """
    summary = f"Expression: {expression}\n"
    summary += f"Result: {format_number(result)}\n"
    
    if isinstance(result, (int, float)):
        number_info = get_number_info(result)
        summary += f"Type: {number_info['type']}\n"
        
        if isinstance(result, int) and abs(result) <= 1000000:
            summary += f"Binary: {number_info['binary']}\n"
            summary += f"Hexadecimal: {number_info['hexadecimal']}\n"
    
    if execution_time is not None:
        summary += f"Execution time: {execution_time:.4f} seconds\n"
    
    return summary


def safe_input(prompt: str, default: str = "") -> str:
    """
    Safely get user input with error handling.
    
    Args:
        prompt (str): Prompt to display to user
        default (str): Default value if input is empty
        
    Returns:
        str: User input or default value
    """
    try:
        user_input = input(prompt).strip()
        return user_input if user_input else default
    except (EOFError, KeyboardInterrupt):
        print("\nExiting...")
        sys.exit(0)
    except Exception as e:
        print(f"Input error: {e}")
        return default
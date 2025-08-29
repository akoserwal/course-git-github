"""
Calculator Engine

The main calculator class that ties together all operations and provides
the primary interface for mathematical calculations. This demonstrates
more complex Git workflows including class design and integration.

Features:
- Expression evaluation
- History tracking
- Memory functions
- Error handling
"""

import re
import math
from typing import List, Dict, Any, Union
from datetime import datetime

from .basic_operations import BasicOperations
from .advanced_operations import AdvancedOperations

Number = Union[int, float]


class Calculator:
    """
    Main calculator engine that handles expression evaluation and maintains state.
    
    This class provides a comprehensive calculator interface with support for
    basic and advanced operations, memory functions, and calculation history.
    
    Attributes:
        history (List[Dict]): List of previous calculations
        memory (Number): Stored memory value
        precision (int): Number of decimal places for results
    """
    
    def __init__(self, precision: int = 10):
        """
        Initialize calculator with empty history and memory.
        
        Args:
            precision (int): Number of decimal places for display (default: 10)
        """
        self.history: List[Dict[str, Any]] = []
        self.memory: Number = 0
        self.precision = precision
        self.basic_ops = BasicOperations()
        self.advanced_ops = AdvancedOperations()
        
        # Define operation mappings for evaluation
        self.operations = {
            '+': self.basic_ops.add,
            '-': self.basic_ops.subtract,
            '*': self.basic_ops.multiply,
            '/': self.basic_ops.divide,
            '%': self.basic_ops.modulo,
            '//': self.basic_ops.integer_divide,
            '**': self.advanced_ops.power,
            '^': self.advanced_ops.power,  # Alternative power symbol
        }
        
        # Define function mappings
        self.functions = {
            'sqrt': self.advanced_ops.square_root,
            'pow': self.advanced_ops.power,
            'factorial': self.advanced_ops.factorial,
            'log': self.advanced_ops.logarithm,
            'ln': lambda x: self.advanced_ops.logarithm(x, math.e),
            'log10': lambda x: self.advanced_ops.logarithm(x, 10),
            'sin': self.advanced_ops.sine,
            'cos': self.advanced_ops.cosine,
            'tan': self.advanced_ops.tangent,
            'abs': self.advanced_ops.absolute_value,
            'ceil': self.advanced_ops.ceiling,
            'floor': self.advanced_ops.floor,
        }
    
    def evaluate(self, expression: str) -> Number:
        """
        Evaluate a mathematical expression and return the result.
        
        Args:
            expression (str): Mathematical expression to evaluate
            
        Returns:
            Number: Result of the calculation
            
        Raises:
            ValueError: If expression is invalid or contains errors
            
        Example:
            >>> calc = Calculator()
            >>> calc.evaluate("5 + 3 * 2")
            11
            >>> calc.evaluate("sqrt(16)")
            4.0
        """
        try:
            # Clean and preprocess the expression
            expression = self._preprocess_expression(expression)
            
            # Handle special functions
            expression = self._handle_functions(expression)
            
            # Evaluate the expression safely
            result = self._safe_eval(expression)
            
            # Round to specified precision
            if isinstance(result, float):
                result = round(result, self.precision)
            
            # Add to history
            self._add_to_history(expression, result)
            
            return result
            
        except Exception as e:
            raise ValueError(f"Invalid expression: {e}")
    
    def _preprocess_expression(self, expression: str) -> str:
        """
        Clean and preprocess the expression for evaluation.
        
        Args:
            expression (str): Raw expression input
            
        Returns:
            str: Cleaned expression
        """
        # Remove whitespace
        expression = expression.replace(' ', '')
        
        # Replace common alternative symbols
        expression = expression.replace('^', '**')
        expression = expression.replace('×', '*')
        expression = expression.replace('÷', '/')
        
        # Handle implicit multiplication (e.g., 2(3+4) -> 2*(3+4))
        expression = re.sub(r'(\d)(\()', r'\1*\2', expression)
        expression = re.sub(r'(\))(\d)', r'\1*\2', expression)
        
        return expression
    
    def _handle_functions(self, expression: str) -> str:
        """
        Replace function calls with their evaluated results.
        
        Args:
            expression (str): Expression containing function calls
            
        Returns:
            str: Expression with functions replaced by values
        """
        # Pattern to match function calls like sqrt(16) or log(100, 10)
        function_pattern = r'([a-zA-Z]+)\(([^)]+)\)'
        
        def replace_function(match):
            func_name = match.group(1)
            args_str = match.group(2)
            
            if func_name not in self.functions:
                raise ValueError(f"Unknown function: {func_name}")
            
            # Parse arguments
            args = [float(arg.strip()) for arg in args_str.split(',')]
            
            # Call the function
            func = self.functions[func_name]
            if len(args) == 1:
                result = func(args[0])
            elif len(args) == 2:
                result = func(args[0], args[1])
            else:
                raise ValueError(f"Invalid number of arguments for {func_name}")
            
            return str(result)
        
        # Replace all function calls
        while re.search(function_pattern, expression):
            expression = re.sub(function_pattern, replace_function, expression)
        
        return expression
    
    def _safe_eval(self, expression: str) -> Number:
        """
        Safely evaluate a mathematical expression.
        
        Args:
            expression (str): Mathematical expression
            
        Returns:
            Number: Result of evaluation
            
        Raises:
            ValueError: If expression contains invalid operations
        """
        # Allow only safe characters and operations
        allowed_chars = set('0123456789+-*/().%^ ')
        if not all(c in allowed_chars for c in expression):
            raise ValueError("Expression contains invalid characters")
        
        # Use eval with restricted globals for safety
        safe_dict = {
            "__builtins__": {},
            "abs": abs,
            "round": round,
            "pow": pow,
            "max": max,
            "min": min,
        }
        
        try:
            result = eval(expression, safe_dict)
            return result
        except ZeroDivisionError:
            raise ValueError("Division by zero")
        except Exception as e:
            raise ValueError(f"Evaluation error: {e}")
    
    def _add_to_history(self, expression: str, result: Number):
        """
        Add calculation to history.
        
        Args:
            expression (str): The expression that was calculated
            result (Number): The result of the calculation
        """
        entry = {
            'expression': expression,
            'result': result,
            'timestamp': datetime.now().isoformat()
        }
        self.history.append(entry)
    
    def show_history(self, count: int = 10):
        """
        Display calculation history.
        
        Args:
            count (int): Number of recent calculations to show
        """
        if not self.history:
            print("No calculation history available.")
            return
        
        print(f"\nLast {min(count, len(self.history))} calculations:")
        print("-" * 50)
        
        for entry in self.history[-count:]:
            timestamp = datetime.fromisoformat(entry['timestamp'])
            time_str = timestamp.strftime("%H:%M:%S")
            print(f"[{time_str}] {entry['expression']} = {entry['result']}")
    
    def clear_history(self):
        """Clear all calculation history."""
        self.history.clear()
    
    def store_memory(self, value: Number):
        """
        Store a value in memory.
        
        Args:
            value (Number): Value to store in memory
        """
        self.memory = value
        print(f"Stored {value} in memory")
    
    def recall_memory(self) -> Number:
        """
        Recall value from memory.
        
        Returns:
            Number: Value stored in memory
        """
        return self.memory
    
    def clear_memory(self):
        """Clear memory value."""
        self.memory = 0
        print("Memory cleared")
    
    def add_to_memory(self, value: Number):
        """
        Add value to current memory.
        
        Args:
            value (Number): Value to add to memory
        """
        self.memory += value
        print(f"Added {value} to memory. Memory now: {self.memory}")
    
    def subtract_from_memory(self, value: Number):
        """
        Subtract value from current memory.
        
        Args:
            value (Number): Value to subtract from memory
        """
        self.memory -= value
        print(f"Subtracted {value} from memory. Memory now: {self.memory}")
    
    def handle_memory_command(self, command: str):
        """
        Handle memory-related commands.
        
        Args:
            command (str): Memory command (e.g., "memory store 5", "memory recall")
        """
        parts = command.split()
        if len(parts) < 2:
            print("Memory commands: store <value>, recall, clear, add <value>, subtract <value>")
            return
        
        operation = parts[1].lower()
        
        if operation == "recall":
            print(f"Memory: {self.memory}")
        elif operation == "clear":
            self.clear_memory()
        elif operation in ["store", "add", "subtract"] and len(parts) >= 3:
            try:
                value = float(parts[2])
                if operation == "store":
                    self.store_memory(value)
                elif operation == "add":
                    self.add_to_memory(value)
                elif operation == "subtract":
                    self.subtract_from_memory(value)
            except ValueError:
                print("Invalid number format")
        else:
            print("Memory commands: store <value>, recall, clear, add <value>, subtract <value>")
    
    def get_last_result(self) -> Number:
        """
        Get the result of the last calculation.
        
        Returns:
            Number: Last calculation result, or 0 if no history
        """
        if self.history:
            return self.history[-1]['result']
        return 0
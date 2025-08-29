#!/usr/bin/env python3
"""
Python Calculator - Main Entry Point

A command-line calculator application demonstrating Git workflows with Python.
This project is used throughout the Git and GitHub course to practice
version control with real code.

Author: Git & GitHub Course
Version: 1.0.0
"""

import sys
from calculator.calculator import Calculator
from calculator.utils import display_welcome, display_help


def main():
    """
    Main application entry point.
    
    Initializes the calculator and starts the interactive session.
    """
    display_welcome()
    
    calc = Calculator()
    
    print("Type 'help' for available commands or 'quit' to exit.")
    print("Enter calculations like: 5 + 3 or sqrt(16)")
    print("-" * 50)
    
    while True:
        try:
            user_input = input("Calculator> ").strip()
            
            if not user_input:
                continue
                
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("Thank you for using Python Calculator!")
                break
                
            if user_input.lower() in ['help', 'h']:
                display_help()
                continue
                
            if user_input.lower() == 'history':
                calc.show_history()
                continue
                
            if user_input.lower() == 'clear':
                calc.clear_history()
                print("History cleared.")
                continue
                
            if user_input.lower().startswith('memory'):
                calc.handle_memory_command(user_input)
                continue
            
            # Process calculation
            result = calc.evaluate(user_input)
            print(f"Result: {result}")
            
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except EOFError:
            print("\n\nGoodbye!")
            break
        except Exception as e:
            print(f"Error: {e}")
            print("Type 'help' for usage information.")


if __name__ == "__main__":
    main()
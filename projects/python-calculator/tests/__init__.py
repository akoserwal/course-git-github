"""
Test Suite for Python Calculator

This package contains comprehensive tests for the calculator application.
Tests are organized by module and demonstrate testing best practices
alongside Git workflows.

Test Modules:
    test_basic_operations: Tests for basic arithmetic operations
    test_advanced_operations: Tests for advanced mathematical functions  
    test_calculator: Tests for the main calculator engine
    test_utils: Tests for utility functions

Usage:
    # Run all tests
    python -m pytest tests/
    
    # Run specific test module
    python -m pytest tests/test_basic_operations.py
    
    # Run with coverage
    python -m pytest tests/ --cov=calculator
    
    # Run in verbose mode
    python -m pytest tests/ -v
"""

__version__ = "1.0.0"
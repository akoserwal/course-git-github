"""
Test Suite for Basic Operations

Comprehensive tests for the BasicOperations class demonstrating
testing best practices and Git workflow integration.

Test Categories:
- Basic arithmetic operations
- Error handling and edge cases
- Type validation
- Performance considerations
"""

import pytest
import math
from calculator.basic_operations import BasicOperations, add, subtract, multiply, divide


class TestBasicOperations:
    """Test suite for BasicOperations class."""
    
    def test_addition_positive_numbers(self):
        """Test addition with positive numbers."""
        assert BasicOperations.add(5, 3) == 8
        assert BasicOperations.add(10, 20) == 30
        assert BasicOperations.add(1.5, 2.5) == 4.0
    
    def test_addition_negative_numbers(self):
        """Test addition with negative numbers."""
        assert BasicOperations.add(-5, -3) == -8
        assert BasicOperations.add(-10, 5) == -5
        assert BasicOperations.add(10, -3) == 7
    
    def test_addition_zero(self):
        """Test addition with zero."""
        assert BasicOperations.add(0, 5) == 5
        assert BasicOperations.add(5, 0) == 5
        assert BasicOperations.add(0, 0) == 0
    
    def test_addition_float_precision(self):
        """Test addition with floating point precision."""
        result = BasicOperations.add(0.1, 0.2)
        assert abs(result - 0.3) < 1e-10
    
    def test_subtraction_positive_numbers(self):
        """Test subtraction with positive numbers."""
        assert BasicOperations.subtract(10, 3) == 7
        assert BasicOperations.subtract(5, 5) == 0
        assert BasicOperations.subtract(3, 10) == -7
    
    def test_subtraction_negative_numbers(self):
        """Test subtraction with negative numbers."""
        assert BasicOperations.subtract(-5, -3) == -2
        assert BasicOperations.subtract(-5, 3) == -8
        assert BasicOperations.subtract(5, -3) == 8
    
    def test_subtraction_zero(self):
        """Test subtraction with zero."""
        assert BasicOperations.subtract(5, 0) == 5
        assert BasicOperations.subtract(0, 5) == -5
        assert BasicOperations.subtract(0, 0) == 0
    
    def test_multiplication_positive_numbers(self):
        """Test multiplication with positive numbers."""
        assert BasicOperations.multiply(5, 3) == 15
        assert BasicOperations.multiply(4, 7) == 28
        assert BasicOperations.multiply(2.5, 4) == 10.0
    
    def test_multiplication_negative_numbers(self):
        """Test multiplication with negative numbers."""
        assert BasicOperations.multiply(-5, 3) == -15
        assert BasicOperations.multiply(-5, -3) == 15
        assert BasicOperations.multiply(5, -3) == -15
    
    def test_multiplication_zero(self):
        """Test multiplication with zero."""
        assert BasicOperations.multiply(5, 0) == 0
        assert BasicOperations.multiply(0, 5) == 0
        assert BasicOperations.multiply(0, 0) == 0
    
    def test_multiplication_one(self):
        """Test multiplication with one (identity)."""
        assert BasicOperations.multiply(5, 1) == 5
        assert BasicOperations.multiply(1, 5) == 5
        assert BasicOperations.multiply(1, 1) == 1
    
    def test_division_positive_numbers(self):
        """Test division with positive numbers."""
        assert BasicOperations.divide(15, 3) == 5.0
        assert BasicOperations.divide(10, 2) == 5.0
        assert BasicOperations.divide(7, 2) == 3.5
    
    def test_division_negative_numbers(self):
        """Test division with negative numbers."""
        assert BasicOperations.divide(-15, 3) == -5.0
        assert BasicOperations.divide(-15, -3) == 5.0
        assert BasicOperations.divide(15, -3) == -5.0
    
    def test_division_by_zero(self):
        """Test division by zero raises ValueError."""
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            BasicOperations.divide(5, 0)
        
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            BasicOperations.divide(-5, 0)
    
    def test_division_of_zero(self):
        """Test division of zero by non-zero numbers."""
        assert BasicOperations.divide(0, 5) == 0.0
        assert BasicOperations.divide(0, -5) == 0.0
    
    def test_modulo_positive_numbers(self):
        """Test modulo operation with positive numbers."""
        assert BasicOperations.modulo(10, 3) == 1
        assert BasicOperations.modulo(15, 4) == 3
        assert BasicOperations.modulo(8, 2) == 0
    
    def test_modulo_negative_numbers(self):
        """Test modulo operation with negative numbers."""
        assert BasicOperations.modulo(-10, 3) == 2  # Python's modulo behavior
        assert BasicOperations.modulo(10, -3) == -2
        assert BasicOperations.modulo(-10, -3) == -1
    
    def test_modulo_by_zero(self):
        """Test modulo by zero raises ValueError."""
        with pytest.raises(ValueError, match="Cannot perform modulo by zero"):
            BasicOperations.modulo(5, 0)
    
    def test_integer_divide_positive_numbers(self):
        """Test integer division with positive numbers."""
        assert BasicOperations.integer_divide(17, 5) == 3
        assert BasicOperations.integer_divide(20, 6) == 3
        assert BasicOperations.integer_divide(15, 3) == 5
    
    def test_integer_divide_negative_numbers(self):
        """Test integer division with negative numbers."""
        assert BasicOperations.integer_divide(-17, 5) == -4  # Floor division behavior
        assert BasicOperations.integer_divide(17, -5) == -4
        assert BasicOperations.integer_divide(-17, -5) == 3
    
    def test_integer_divide_by_zero(self):
        """Test integer division by zero raises ValueError."""
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            BasicOperations.integer_divide(5, 0)


class TestConvenienceFunctions:
    """Test suite for convenience functions."""
    
    def test_add_function(self):
        """Test add convenience function."""
        assert add(5, 3) == 8
        assert add(-2, 7) == 5
    
    def test_subtract_function(self):
        """Test subtract convenience function."""
        assert subtract(10, 4) == 6
        assert subtract(3, 8) == -5
    
    def test_multiply_function(self):
        """Test multiply convenience function."""
        assert multiply(6, 7) == 42
        assert multiply(-3, 4) == -12
    
    def test_divide_function(self):
        """Test divide convenience function."""
        assert divide(20, 4) == 5.0
        assert divide(7, 2) == 3.5
    
    def test_modulo_function(self):
        """Test modulo convenience function."""
        assert modulo(17, 5) == 2
        assert modulo(20, 6) == 2
    
    def test_integer_divide_function(self):
        """Test integer_divide convenience function."""
        assert integer_divide(17, 5) == 3
        assert integer_divide(20, 6) == 3


class TestEdgeCases:
    """Test suite for edge cases and boundary conditions."""
    
    def test_very_large_numbers(self):
        """Test operations with very large numbers."""
        large_num = 10**15
        assert BasicOperations.add(large_num, 1) == large_num + 1
        assert BasicOperations.multiply(large_num, 2) == large_num * 2
    
    def test_very_small_numbers(self):
        """Test operations with very small numbers."""
        small_num = 1e-15
        assert BasicOperations.add(small_num, small_num) == 2 * small_num
        assert BasicOperations.multiply(small_num, 2) == 2 * small_num
    
    def test_infinity_handling(self):
        """Test operations with infinity."""
        inf = float('inf')
        assert BasicOperations.add(inf, 1) == inf
        assert BasicOperations.multiply(inf, 2) == inf
        
        # Division by infinity should work
        assert BasicOperations.divide(5, inf) == 0.0
    
    def test_nan_handling(self):
        """Test operations with NaN."""
        nan = float('nan')
        result = BasicOperations.add(nan, 1)
        assert math.isnan(result)
        
        result = BasicOperations.multiply(nan, 2)
        assert math.isnan(result)
    
    def test_mixed_int_float_operations(self):
        """Test operations mixing integers and floats."""
        assert BasicOperations.add(5, 3.5) == 8.5
        assert BasicOperations.subtract(10.5, 3) == 7.5
        assert BasicOperations.multiply(4, 2.5) == 10.0
        assert BasicOperations.divide(15, 2) == 7.5


class TestPerformance:
    """Test suite for performance considerations."""
    
    def test_operation_speed(self):
        """Test that operations complete quickly."""
        import time
        
        start_time = time.time()
        for _ in range(10000):
            BasicOperations.add(123.456, 789.012)
        end_time = time.time()
        
        # Should complete 10,000 operations in less than 1 second
        assert (end_time - start_time) < 1.0
    
    def test_precision_consistency(self):
        """Test that operations maintain precision consistently."""
        # Test that repeated operations maintain precision
        result = 0.0
        for _ in range(100):
            result = BasicOperations.add(result, 0.01)
        
        # Should be close to 1.0, accounting for floating point precision
        assert abs(result - 1.0) < 1e-10


# Integration tests
class TestOperationsIntegration:
    """Test suite for integration between different operations."""
    
    def test_compound_operations(self):
        """Test combining multiple operations."""
        # Test: (5 + 3) * 2 / 4 = 4
        step1 = BasicOperations.add(5, 3)  # 8
        step2 = BasicOperations.multiply(step1, 2)  # 16
        step3 = BasicOperations.divide(step2, 4)  # 4
        assert step3 == 4.0
    
    def test_order_of_operations_simulation(self):
        """Test simulating order of operations manually."""
        # Test: 2 + 3 * 4 should be calculated as 2 + (3 * 4) = 14
        multiplication_first = BasicOperations.multiply(3, 4)  # 12
        result = BasicOperations.add(2, multiplication_first)  # 14
        assert result == 14
        
        # Not: (2 + 3) * 4 = 20
        addition_first = BasicOperations.add(2, 3)  # 5
        wrong_result = BasicOperations.multiply(addition_first, 4)  # 20
        assert wrong_result == 20
        assert result != wrong_result


if __name__ == "__main__":
    # Allow running tests directly
    pytest.main([__file__])
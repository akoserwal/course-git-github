# Exercise 2.3: Advanced Branching

**Objective**: Implement professional Git Flow workflow with a Python microservices project.

**Estimated Time**: 75 minutes

**Prerequisites**: 
- Completed Exercises 2.1 and 2.2
- Understanding of branching and merging
- Familiarity with release management concepts

## Learning Goals

By completing this exercise, you will:
- Implement Git Flow methodology in practice
- Manage feature, develop, release, and hotfix branches
- Practice version tagging and release management
- Handle multiple concurrent features
- Experience real-world branching scenarios

## Step-by-Step Instructions

### Step 1: Set Up Git Flow Project Structure

1. **Create a new microservices project:**
   ```bash
   mkdir calculator-api
   cd calculator-api
   git init
   ```

2. **Set up initial project structure:**
   ```python
   # app.py - Main API application
   """
   Calculator Microservice API
   Demonstrates Git Flow with professional development.
   """
   
   from flask import Flask, request, jsonify
   from datetime import datetime
   import logging
   
   app = Flask(__name__)
   
   # Configure logging
   logging.basicConfig(level=logging.INFO)
   logger = logging.getLogger(__name__)
   
   class CalculatorService:
       """Core calculator service."""
       
       @staticmethod
       def add(a, b):
           return a + b
       
       @staticmethod
       def subtract(a, b):
           return a - b
       
       @staticmethod
       def multiply(a, b):
           return a * b
       
       @staticmethod
       def divide(a, b):
           if b == 0:
               raise ValueError("Division by zero")
           return a / b
   
   @app.route('/health')
   def health_check():
       """Health check endpoint."""
       return jsonify({
           'status': 'healthy',
           'timestamp': datetime.now().isoformat(),
           'version': '1.0.0'
       })
   
   @app.route('/api/calculate', methods=['POST'])
   def calculate():
       """Calculate endpoint."""
       try:
           data = request.get_json()
           operation = data.get('operation')
           a = float(data.get('a'))
           b = float(data.get('b'))
           
           calc = CalculatorService()
           
           if operation == 'add':
               result = calc.add(a, b)
           elif operation == 'subtract':
               result = calc.subtract(a, b)
           elif operation == 'multiply':
               result = calc.multiply(a, b)
           elif operation == 'divide':
               result = calc.divide(a, b)
           else:
               return jsonify({'error': 'Invalid operation'}), 400
           
           logger.info(f"Calculation: {a} {operation} {b} = {result}")
           
           return jsonify({
               'result': result,
               'operation': operation,
               'operands': [a, b],
               'timestamp': datetime.now().isoformat()
           })
           
       except Exception as e:
           logger.error(f"Calculation error: {str(e)}")
           return jsonify({'error': str(e)}), 400
   
   if __name__ == '__main__':
       app.run(debug=True, host='0.0.0.0', port=5000)
   ```

3. **Create supporting files:**
   ```python
   # requirements.txt
   Flask==2.3.3
   pytest==7.4.2
   pytest-flask==1.2.0
   ```

   ```python
   # config.py
   """Configuration management."""
   
   import os
   
   class Config:
       SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key'
       DEBUG = False
       TESTING = False
       
   class DevelopmentConfig(Config):
       DEBUG = True
       
   class TestingConfig(Config):
       TESTING = True
       
   class ProductionConfig(Config):
       pass
   
   config = {
       'development': DevelopmentConfig,
       'testing': TestingConfig,
       'production': ProductionConfig,
       'default': DevelopmentConfig
   }
   ```

   ```python
   # tests/test_calculator.py
   """Unit tests for calculator service."""
   
   import pytest
   import sys
   import os
   
   # Add parent directory to path
   sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
   
   from app import CalculatorService
   
   class TestCalculatorService:
       def test_add(self):
           assert CalculatorService.add(2, 3) == 5
           assert CalculatorService.add(-1, 1) == 0
           
       def test_subtract(self):
           assert CalculatorService.subtract(5, 3) == 2
           assert CalculatorService.subtract(1, 1) == 0
           
       def test_multiply(self):
           assert CalculatorService.multiply(3, 4) == 12
           assert CalculatorService.multiply(-2, 3) == -6
           
       def test_divide(self):
           assert CalculatorService.divide(10, 2) == 5
           assert CalculatorService.divide(7, 2) == 3.5
           
       def test_divide_by_zero(self):
           with pytest.raises(ValueError):
               CalculatorService.divide(1, 0)
   ```

   ```bash
   # Create .gitignore
   cat > .gitignore << 'EOF'
   __pycache__/
   *.pyc
   *.pyo
   .env
   venv/
   .pytest_cache/
   instance/
   .coverage
   htmlcov/
   dist/
   build/
   *.egg-info/
   EOF
   ```

4. **Create directory structure:**
   ```bash
   mkdir tests
   mv test_calculator.py tests/ 2>/dev/null || true
   ```

5. **Initial commit on main:**
   ```bash
   git add .
   git commit -m "Initial commit: Calculator microservice v1.0.0"
   git tag v1.0.0
   ```

### Step 2: Set Up Git Flow Branches

1. **Create develop branch from main:**
   ```bash
   git checkout -b develop
   git push origin develop 2>/dev/null || true  # Simulate pushing to remote
   ```

2. **Understand Git Flow branch structure:**
   ```
   main      - Production releases only
   develop   - Integration branch for features  
   feature/* - Individual feature development
   release/* - Release preparation
   hotfix/*  - Critical production fixes
   ```

### Step 3: Develop Features Using Git Flow

1. **Feature 1: Advanced Mathematical Operations**
   ```bash
   # Start feature from develop
   git checkout develop
   git checkout -b feature/advanced-math
   ```

   ```python
   # Add to app.py - update CalculatorService class
   import math
   
   class CalculatorService:
       """Core calculator service with advanced operations."""
       
       @staticmethod
       def add(a, b):
           return a + b
       
       @staticmethod
       def subtract(a, b):
           return a - b
       
       @staticmethod
       def multiply(a, b):
           return a * b
       
       @staticmethod
       def divide(a, b):
           if b == 0:
               raise ValueError("Division by zero")
           return a / b
       
       # New advanced operations
       @staticmethod
       def power(a, b):
           return a ** b
       
       @staticmethod
       def square_root(a):
           if a < 0:
               raise ValueError("Cannot calculate square root of negative number")
           return math.sqrt(a)
       
       @staticmethod
       def logarithm(a, base=math.e):
           if a <= 0:
               raise ValueError("Logarithm undefined for non-positive numbers")
           if base <= 0 or base == 1:
               raise ValueError("Invalid logarithm base")
           return math.log(a) / math.log(base)
       
       @staticmethod
       def factorial(n):
           if not isinstance(n, int) or n < 0:
               raise ValueError("Factorial is only defined for non-negative integers")
           return math.factorial(n)
   ```

   ```python
   # Update calculate endpoint to handle new operations
   @app.route('/api/calculate', methods=['POST'])
   def calculate():
       """Calculate endpoint with advanced operations."""
       try:
           data = request.get_json()
           operation = data.get('operation')
           a = float(data.get('a'))
           
           calc = CalculatorService()
           
           # Single operand operations
           if operation in ['square_root', 'factorial']:
               if operation == 'square_root':
                   result = calc.square_root(a)
               elif operation == 'factorial':
                   result = calc.factorial(int(a))
               
               logger.info(f"Calculation: {operation}({a}) = {result}")
               return jsonify({
                   'result': result,
                   'operation': operation,
                   'operands': [a],
                   'timestamp': datetime.now().isoformat()
               })
           
           # Two operand operations
           b = float(data.get('b'))
           
           if operation == 'add':
               result = calc.add(a, b)
           elif operation == 'subtract':
               result = calc.subtract(a, b)
           elif operation == 'multiply':
               result = calc.multiply(a, b)
           elif operation == 'divide':
               result = calc.divide(a, b)
           elif operation == 'power':
               result = calc.power(a, b)
           elif operation == 'logarithm':
               result = calc.logarithm(a, b)
           else:
               return jsonify({'error': 'Invalid operation'}), 400
           
           logger.info(f"Calculation: {a} {operation} {b} = {result}")
           
           return jsonify({
               'result': result,
               'operation': operation,
               'operands': [a, b],
               'timestamp': datetime.now().isoformat()
           })
           
       except Exception as e:
           logger.error(f"Calculation error: {str(e)}")
           return jsonify({'error': str(e)}), 400
   ```

   ```python
   # Add tests for new operations
   # tests/test_advanced_math.py
   """Tests for advanced mathematical operations."""
   
   import pytest
   import math
   import sys
   import os
   
   sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
   
   from app import CalculatorService
   
   class TestAdvancedMath:
       def test_power(self):
           assert CalculatorService.power(2, 3) == 8
           assert CalculatorService.power(5, 0) == 1
           
       def test_square_root(self):
           assert CalculatorService.square_root(16) == 4
           assert CalculatorService.square_root(2) == pytest.approx(1.414, rel=1e-3)
           
       def test_square_root_negative(self):
           with pytest.raises(ValueError):
               CalculatorService.square_root(-1)
               
       def test_logarithm(self):
           assert CalculatorService.logarithm(math.e) == pytest.approx(1, rel=1e-10)
           assert CalculatorService.logarithm(100, 10) == pytest.approx(2, rel=1e-10)
           
       def test_factorial(self):
           assert CalculatorService.factorial(5) == 120
           assert CalculatorService.factorial(0) == 1
           
       def test_factorial_negative(self):
           with pytest.raises(ValueError):
               CalculatorService.factorial(-1)
   ```

   ```bash
   git add tests/test_advanced_math.py
   git add app.py
   git commit -m "Add advanced mathematical operations: power, sqrt, log, factorial"
   ```

2. **Feature 2: API Versioning and Documentation**
   ```bash
   # Finish advanced math feature first
   git checkout develop
   git merge --no-ff feature/advanced-math
   git branch -d feature/advanced-math
   
   # Start new feature
   git checkout -b feature/api-versioning
   ```

   ```python
   # Add API versioning support
   # api/v1/__init__.py
   """API v1 module."""
   ```

   ```python
   # api/v1/calculator.py
   """Calculator API v1 endpoints."""
   
   from flask import Blueprint, request, jsonify
   from datetime import datetime
   import logging
   
   # Import from parent directory
   import sys
   import os
   sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
   from app import CalculatorService
   
   calculator_v1 = Blueprint('calculator_v1', __name__)
   logger = logging.getLogger(__name__)
   
   @calculator_v1.route('/calculate', methods=['POST'])
   def calculate():
       """Calculate endpoint v1."""
       try:
           data = request.get_json()
           operation = data.get('operation')
           a = float(data.get('a'))
           
           calc = CalculatorService()
           
           # Handle single operand operations
           if operation in ['square_root', 'factorial']:
               if operation == 'square_root':
                   result = calc.square_root(a)
               elif operation == 'factorial':
                   result = calc.factorial(int(a))
               
               return jsonify({
                   'api_version': '1.0',
                   'result': result,
                   'operation': operation,
                   'operands': [a],
                   'timestamp': datetime.now().isoformat(),
                   'success': True
               })
           
           # Handle two operand operations
           b = float(data.get('b'))
           operations = {
               'add': calc.add,
               'subtract': calc.subtract,
               'multiply': calc.multiply,
               'divide': calc.divide,
               'power': calc.power,
               'logarithm': calc.logarithm
           }
           
           if operation not in operations:
               return jsonify({
                   'api_version': '1.0',
                   'error': 'Invalid operation',
                   'supported_operations': list(operations.keys()) + ['square_root', 'factorial'],
                   'success': False
               }), 400
           
           result = operations[operation](a, b)
           
           return jsonify({
               'api_version': '1.0',
               'result': result,
               'operation': operation,
               'operands': [a, b],
               'timestamp': datetime.now().isoformat(),
               'success': True
           })
           
       except Exception as e:
           logger.error(f"API v1 calculation error: {str(e)}")
           return jsonify({
               'api_version': '1.0',
               'error': str(e),
               'success': False
           }), 400
   
   @calculator_v1.route('/operations', methods=['GET'])
   def list_operations():
       """List all available operations."""
       return jsonify({
           'api_version': '1.0',
           'operations': {
               'basic': ['add', 'subtract', 'multiply', 'divide'],
               'advanced': ['power', 'square_root', 'logarithm', 'factorial']
           },
           'endpoint': '/api/v1/calculate',
           'methods': ['POST'],
           'success': True
       })
   ```

   ```bash
   mkdir -p api/v1
   # Move the calculator.py file to the right location
   # Create __init__.py files
   touch api/__init__.py
   touch api/v1/__init__.py
   ```

   ```python
   # Update main app.py to use blueprints
   # Add this after the imports:
   from api.v1.calculator import calculator_v1
   
   # Register blueprint
   app.register_blueprint(calculator_v1, url_prefix='/api/v1')
   
   # Add API documentation endpoint
   @app.route('/api/docs')
   def api_docs():
       """API documentation."""
       return jsonify({
           'service': 'Calculator Microservice',
           'version': '1.1.0',
           'api_versions': {
               'v1': {
                   'base_url': '/api/v1',
                   'endpoints': {
                       '/calculate': 'POST - Perform calculations',
                       '/operations': 'GET - List available operations'
                   }
               }
           },
           'health_check': '/health',
           'documentation': '/api/docs'
       })
   ```

   ```bash
   git add .
   git commit -m "Add API v1 with versioning and comprehensive documentation"
   ```

### Step 4: Release Preparation

1. **Create release branch:**
   ```bash
   git checkout develop
   git checkout -b release/v1.1.0
   ```

2. **Prepare release:**
   ```python
   # Update version information
   # In app.py, update health check:
   @app.route('/health')
   def health_check():
       """Health check endpoint."""
       return jsonify({
           'status': 'healthy',
           'timestamp': datetime.now().isoformat(),
           'version': '1.1.0',
           'features': ['basic_math', 'advanced_math', 'api_versioning']
       })
   ```

   ```bash
   # Create CHANGELOG.md
   cat > CHANGELOG.md << 'EOF'
   # Changelog
   
   All notable changes to Calculator Microservice will be documented here.
   
   ## [1.1.0] - 2024-01-15
   
   ### Added
   - Advanced mathematical operations (power, square root, logarithm, factorial)
   - API versioning with v1 endpoints
   - Comprehensive API documentation
   - Enhanced error handling and validation
   - Operation listing endpoint
   
   ### Changed
   - Improved API response format with success indicators
   - Enhanced logging throughout the application
   
   ### Fixed
   - Better error messages for invalid operations
   
   ## [1.0.0] - 2024-01-01
   
   ### Added
   - Initial calculator microservice
   - Basic mathematical operations (add, subtract, multiply, divide)
   - Health check endpoint
   - Docker support
   - Unit test suite
   EOF
   ```

   ```bash
   git add app.py CHANGELOG.md
   git commit -m "Release v1.1.0: Update version info and add changelog"
   ```

3. **Final testing and bug fixes:**
   ```bash
   # Run tests
   python -m pytest tests/ -v
   
   # If any bugs found, fix them on release branch
   # For example, fix a small issue:
   ```

   ```python
   # Fix potential issue in logarithm function
   # Update error message for better UX
   @staticmethod
   def logarithm(a, base=math.e):
       if a <= 0:
           raise ValueError("Logarithm is only defined for positive numbers")
       if base <= 0 or base == 1:
           raise ValueError("Logarithm base must be positive and not equal to 1")
       return math.log(a) / math.log(base)
   ```

   ```bash
   git add app.py
   git commit -m "Fix: Improve error messages for logarithm function"
   ```

### Step 5: Complete Release

1. **Merge release to main:**
   ```bash
   git checkout main
   git merge --no-ff release/v1.1.0
   git tag -a v1.1.0 -m "Release v1.1.0: Advanced math operations and API versioning"
   ```

2. **Merge release back to develop:**
   ```bash
   git checkout develop
   git merge --no-ff release/v1.1.0
   git branch -d release/v1.1.0
   ```

### Step 6: Hotfix Workflow

1. **Simulate critical bug in production:**
   ```bash
   git checkout main
   git checkout -b hotfix/division-precision-fix
   ```

2. **Fix the critical issue:**
   ```python
   # In app.py, improve division precision
   @staticmethod
   def divide(a, b):
       if b == 0:
           raise ValueError("Division by zero is not allowed")
       # Use Decimal for better precision in critical calculations
       from decimal import Decimal, getcontext
       getcontext().prec = 28
       return float(Decimal(str(a)) / Decimal(str(b)))
   ```

   ```python
   # Update requirements.txt to include decimal (though it's built-in)
   # Add test for precision
   # tests/test_precision.py
   """Tests for calculation precision."""
   
   import pytest
   import sys
   import os
   
   sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
   
   from app import CalculatorService
   
   class TestPrecision:
       def test_division_precision(self):
           # Test precision issue that caused problems
           result = CalculatorService.divide(1, 3)
           # Should handle precision better
           assert abs(result - 0.3333333333333333) < 1e-15
           
       def test_large_number_division(self):
           result = CalculatorService.divide(1e16, 3)
           expected = 1e16 / 3
           assert abs(result - expected) < 1e-10
   ```

   ```bash
   git add app.py tests/test_precision.py
   git commit -m "Hotfix: Improve division precision for critical calculations"
   
   # Update version for hotfix
   # In app.py:
   'version': '1.1.1'
   
   git add app.py
   git commit -m "Bump version to 1.1.1 for hotfix"
   ```

3. **Apply hotfix:**
   ```bash
   # Merge to main
   git checkout main
   git merge --no-ff hotfix/division-precision-fix
   git tag -a v1.1.1 -m "Hotfix v1.1.1: Fix division precision issue"
   
   # Merge to develop
   git checkout develop
   git merge --no-ff hotfix/division-precision-fix
   
   # Clean up
   git branch -d hotfix/division-precision-fix
   ```

### Step 7: Concurrent Feature Development

1. **Start multiple features simultaneously:**
   ```bash
   # Feature 1: Statistics operations
   git checkout develop
   git checkout -b feature/statistics
   
   # Add statistics functions (mean, median, mode, std dev)
   # ... (implement statistics operations)
   
   git add .
   git commit -m "Add statistics operations: mean, median, mode, std_dev"
   
   # Feature 2: Unit conversion
   git checkout develop
   git checkout -b feature/unit-conversion
   
   # Add unit conversion capabilities
   # ... (implement unit conversions)
   
   git add .
   git commit -m "Add unit conversion system for length, weight, temperature"
   ```

2. **Practice feature integration:**
   ```bash
   # Merge features back to develop
   git checkout develop
   git merge --no-ff feature/statistics
   git merge --no-ff feature/unit-conversion
   
   # Clean up
   git branch -d feature/statistics
   git branch -d feature/unit-conversion
   ```

## Verification Steps

1. **Test the complete application:**
   ```bash
   python app.py
   # Test all endpoints and operations
   
   # Run full test suite
   python -m pytest tests/ -v --coverage
   ```

2. **Verify Git Flow structure:**
   ```bash
   git log --oneline --all --graph
   # Should show clear Git Flow pattern
   
   git tag
   # Should show version tags
   ```

3. **Check branch cleanliness:**
   ```bash
   git branch
   # Should only show main and develop (active features if any)
   ```

## Expected Results

After completing this exercise, you should have:

- ✅ Implemented complete Git Flow workflow
- ✅ Managed feature, develop, release, and hotfix branches
- ✅ Created proper version tags and changelog
- ✅ Handled concurrent feature development
- ✅ Professional microservice with comprehensive API
- ✅ Understanding of enterprise branching strategies

## Git Flow Commands Summary

| Branch Type | Purpose | Created From | Merged To |
|-------------|---------|--------------|-----------|
| **feature/** | New features | develop | develop |
| **release/** | Release preparation | develop | main + develop |
| **hotfix/** | Critical fixes | main | main + develop |
| **develop** | Integration branch | main | main (via release) |
| **main** | Production code | - | - |

## Workflow Benefits

- **Parallel Development**: Multiple features can be developed simultaneously
- **Stable Main**: Main branch is always production-ready
- **Release Management**: Dedicated branches for release preparation
- **Emergency Fixes**: Hotfix branches for critical production issues
- **Clear History**: Branch structure shows development progression

## Extension Challenges

1. **Automated Testing**: Set up automated tests for each branch type
2. **Release Automation**: Script the release process
3. **Feature Flags**: Implement feature toggles for incomplete features
4. **Deployment Pipeline**: Connect branches to different environments

## Assessment Checklist

- [ ] Successfully implemented Git Flow methodology
- [ ] Can manage feature branches independently
- [ ] Understands release branch preparation process
- [ ] Can handle hotfix workflow for production issues
- [ ] Maintains clean branch history and proper merging
- [ ] Uses appropriate version tagging strategy
- [ ] Has working microservice with comprehensive features
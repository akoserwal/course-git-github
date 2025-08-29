# Exercise 1.2: Working Directory Management

**Objective**: Master staging and committing changes with Python code modifications.

**Estimated Time**: 30 minutes

**Prerequisites**: 
- Completed Exercise 1.1
- Understanding of basic Git commands

## Learning Goals

By completing this exercise, you will:
- Understand the three states of files in Git (working, staged, committed)
- Practice selective staging with `git add`
- Learn to use `git diff` to see changes
- Work with Python file modifications in a controlled way

## Step-by-Step Instructions

### Step 1: Setup Working Environment

1. **Create a new Python project:**
   ```bash
   mkdir calculator-basics
   cd calculator-basics
   git init
   ```

2. **Create initial calculator file:**
   ```python
   # calculator.py
   """
   Basic Calculator - Exercise 1.2
   Demonstrates Git working directory management.
   """
   
   def add(a, b):
       return a + b
   
   def subtract(a, b):
       return a - b
   
   if __name__ == "__main__":
       print("Basic Calculator")
       print(f"5 + 3 = {add(5, 3)}")
       print(f"10 - 4 = {subtract(10, 4)}")
   ```

3. **Initial commit:**
   ```bash
   git add calculator.py
   git commit -m "Initial calculator with add and subtract functions"
   ```

### Step 2: Practice Working Directory Changes

1. **Make multiple changes to the file:**
   ```python
   # Update calculator.py to add multiply function and improve output
   """
   Basic Calculator - Exercise 1.2
   Demonstrates Git working directory management.
   """
   
   def add(a, b):
       """Add two numbers."""
       return a + b
   
   def subtract(a, b):
       """Subtract second number from first."""
       return a - b
   
   def multiply(a, b):
       """Multiply two numbers."""
       return a * b
   
   if __name__ == "__main__":
       print("=== Basic Calculator ===")
       print(f"Addition: 5 + 3 = {add(5, 3)}")
       print(f"Subtraction: 10 - 4 = {subtract(10, 4)}")
       print(f"Multiplication: 6 * 7 = {multiply(6, 7)}")
   ```

2. **Check working directory status:**
   ```bash
   git status
   # Shows calculator.py as modified
   
   git diff
   # Shows exactly what changed
   ```

### Step 3: Selective Staging Practice

1. **Create another file with errors:**
   ```python
   # tests.py
   """
   Test file - intentionally has some issues for Git practice.
   """
   
   from calculator import add, subtract, multiply
   
   def test_add():
       assert add(2, 3) == 5
       assert add(-1, 1) == 0
       print("Add tests passed")
   
   def test_subtract():
       assert subtract(5, 3) == 2
       assert subtract(0, 5) == -5
       print("Subtract tests passed")
   
   def test_multiply():
       # This test has an intentional error
       assert multiply(3, 4) == 13  # Wrong! Should be 12
       print("Multiply tests passed")
   
   if __name__ == "__main__":
       test_add()
       test_subtract()
       test_multiply()  # This will fail
   ```

2. **Check status of multiple files:**
   ```bash
   git status
   # Should show both files with changes
   ```

3. **Stage only the good changes:**
   ```bash
   git add calculator.py
   git status
   # Only calculator.py should be staged
   ```

4. **Commit the good changes:**
   ```bash
   git commit -m "Add multiply function and improve documentation"
   ```

### Step 4: Fix and Stage the Test File

1. **Fix the error in tests.py:**
   ```python
   # Fix the multiply test
   def test_multiply():
       assert multiply(3, 4) == 12  # Fixed!
       print("Multiply tests passed")
   ```

2. **Compare before and after:**
   ```bash
   git diff tests.py
   # Shows the fix you made
   ```

3. **Stage and commit the fix:**
   ```bash
   git add tests.py
   git commit -m "Add test suite with fixed multiply test"
   ```

### Step 5: Practice Partial Staging

1. **Make multiple changes to calculator.py:**
   ```python
   # Add division and a main menu
   """
   Basic Calculator - Exercise 1.2
   Demonstrates Git working directory management.
   """
   
   def add(a, b):
       """Add two numbers."""
       return a + b
   
   def subtract(a, b):
       """Subtract second number from first."""
       return a - b
   
   def multiply(a, b):
       """Multiply two numbers."""
       return a * b
   
   def divide(a, b):
       """Divide first number by second."""
       if b == 0:
           raise ValueError("Cannot divide by zero")
       return a / b
   
   def get_user_input():
       """Get calculation input from user."""
       try:
           a = float(input("Enter first number: "))
           op = input("Enter operation (+, -, *, /): ")
           b = float(input("Enter second number: "))
           return a, op, b
       except ValueError:
           print("Invalid input!")
           return None, None, None
   
   def calculate(a, op, b):
       """Perform calculation based on operation."""
       if op == '+':
           return add(a, b)
       elif op == '-':
           return subtract(a, b)
       elif op == '*':
           return multiply(a, b)
       elif op == '/':
           return divide(a, b)
       else:
           raise ValueError(f"Unknown operation: {op}")
   
   if __name__ == "__main__":
       print("=== Interactive Calculator ===")
       
       # Demo calculations
       print("\nDemo calculations:")
       print(f"Addition: 5 + 3 = {add(5, 3)}")
       print(f"Subtraction: 10 - 4 = {subtract(10, 4)}")
       print(f"Multiplication: 6 * 7 = {multiply(6, 7)}")
       print(f"Division: 15 / 3 = {divide(15, 3)}")
       
       # Interactive mode
       print("\nInteractive mode:")
       a, op, b = get_user_input()
       if a is not None:
           try:
               result = calculate(a, op, b)
               print(f"Result: {a} {op} {b} = {result}")
           except Exception as e:
               print(f"Error: {e}")
   ```

2. **Use interactive staging to commit functions separately:**
   ```bash
   git add -p calculator.py
   # Git will show you chunks and ask if you want to stage each one
   # Stage the divide function first
   ```

3. **Commit the divide function:**
   ```bash
   git commit -m "Add divide function with zero division protection"
   ```

4. **Stage and commit the interactive features:**
   ```bash
   git add calculator.py
   git commit -m "Add interactive calculator with user input"
   ```

### Step 6: Working with .gitignore

1. **Create files that shouldn't be tracked:**
   ```bash
   # Create Python cache files (these should be ignored)
   mkdir __pycache__
   echo "fake cache data" > __pycache__/calculator.pyc
   echo "temporary data" > temp.log
   echo "secret config" > config.secret
   ```

2. **Check what Git sees:**
   ```bash
   git status
   # All these files will appear as untracked
   ```

3. **Create .gitignore file:**
   ```bash
   # .gitignore
   __pycache__/
   *.pyc
   *.pyo
   *.log
   *.secret
   .env
   venv/
   .vscode/
   .idea/
   ```

4. **Add and commit .gitignore:**
   ```bash
   git add .gitignore
   git commit -m "Add .gitignore for Python development"
   
   git status
   # The ignored files should no longer appear
   ```

## Verification Steps

1. **Check your commit history:**
   ```bash
   git log --oneline
   # Should show about 5 commits
   ```

2. **Verify your calculator works:**
   ```bash
   python calculator.py
   # Should run demo and prompt for input
   ```

3. **Run tests:**
   ```bash
   python tests.py
   # All tests should pass
   ```

4. **Check clean status:**
   ```bash
   git status
   # Should be clean (nothing to commit)
   ```

## Expected Results

After completing this exercise, you should have:

- ✅ Understanding of Git's three-stage workflow
- ✅ Experience with selective staging using `git add`
- ✅ Knowledge of `git diff` to see changes
- ✅ Working calculator with tests
- ✅ Proper `.gitignore` configuration
- ✅ Clean commit history with logical separations

## Common Issues and Solutions

### Issue: Can't see differences with git diff
**Solution**: Make sure you have changes in working directory before staging

### Issue: Interactive staging not working
**Solution**: Use `git add -p filename` for specific files

### Issue: .gitignore not working
**Solution**: Make sure .gitignore is committed and patterns are correct

## Extension Challenges

1. **Advanced Staging**: Practice `git add -i` for interactive staging
2. **Patch Mode**: Use `git add -p` to stage partial changes
3. **Stashing**: Learn `git stash` to temporarily save changes
4. **File Removal**: Practice `git rm` and `git mv` commands

## Assessment Checklist

- [ ] Can stage specific files while leaving others unstaged
- [ ] Understands difference between working directory and staging area
- [ ] Can use `git diff` and `git diff --staged` effectively
- [ ] Has clean, logical commit history
- [ ] Properly configured .gitignore file
- [ ] Calculator application works correctly
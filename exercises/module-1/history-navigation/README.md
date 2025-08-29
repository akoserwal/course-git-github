# Exercise 1.3: History Navigation

**Objective**: Learn to navigate and explore Git commit history with a Python project.

**Estimated Time**: 40 minutes

**Prerequisites**: 
- Completed Exercises 1.1 and 1.2
- Understanding of basic Git workflow

## Learning Goals

By completing this exercise, you will:
- Master `git log` and its various options
- Use `git show` to examine specific commits
- Practice `git diff` for comparing versions
- Understand how to navigate project history effectively

## Step-by-Step Instructions

### Step 1: Create Project with Rich History

1. **Set up mathematical operations project:**
   ```bash
   mkdir math-library
   cd math-library
   git init
   ```

2. **Create initial version:**
   ```python
   # math_operations.py
   """
   Mathematical Operations Library - Version 1.0
   Exercise 1.3: Git History Navigation
   """
   
   def add(a, b):
       """Add two numbers."""
       return a + b
   
   def subtract(a, b):
       """Subtract b from a."""
       return a - b
   
   # Version 1.0 - Basic operations only
   VERSION = "1.0"
   
   if __name__ == "__main__":
       print(f"Math Library v{VERSION}")
       print(f"5 + 3 = {add(5, 3)}")
       print(f"10 - 4 = {subtract(10, 4)}")
   ```

3. **First commit:**
   ```bash
   git add math_operations.py
   git commit -m "v1.0: Add basic addition and subtraction operations"
   ```

### Step 2: Build More History

1. **Add multiplication and division (v1.1):**
   ```python
   # Update math_operations.py
   """
   Mathematical Operations Library - Version 1.1
   Exercise 1.3: Git History Navigation
   """
   
   def add(a, b):
       """Add two numbers."""
       return a + b
   
   def subtract(a, b):
       """Subtract b from a."""
       return a - b
   
   def multiply(a, b):
       """Multiply two numbers."""
       return a * b
   
   def divide(a, b):
       """Divide a by b."""
       if b == 0:
           raise ValueError("Division by zero is not allowed")
       return a / b
   
   # Version 1.1 - Added multiplication and division
   VERSION = "1.1"
   
   if __name__ == "__main__":
       print(f"Math Library v{VERSION}")
       print(f"5 + 3 = {add(5, 3)}")
       print(f"10 - 4 = {subtract(10, 4)}")
       print(f"6 * 7 = {multiply(6, 7)}")
       print(f"15 / 3 = {divide(15, 3)}")
   ```

2. **Commit v1.1:**
   ```bash
   git add math_operations.py
   git commit -m "v1.1: Add multiplication and division with zero check"
   ```

3. **Add power and square root (v1.2):**
   ```python
   # Update math_operations.py to add advanced functions
   """
   Mathematical Operations Library - Version 1.2
   Exercise 1.3: Git History Navigation
   """
   
   import math
   
   def add(a, b):
       """Add two numbers."""
       return a + b
   
   def subtract(a, b):
       """Subtract b from a."""
       return a - b
   
   def multiply(a, b):
       """Multiply two numbers."""
       return a * b
   
   def divide(a, b):
       """Divide a by b."""
       if b == 0:
           raise ValueError("Division by zero is not allowed")
       return a / b
   
   def power(a, b):
       """Raise a to the power of b."""
       return a ** b
   
   def square_root(a):
       """Calculate square root of a."""
       if a < 0:
           raise ValueError("Square root of negative number is not real")
       return math.sqrt(a)
   
   # Version 1.2 - Added power and square root
   VERSION = "1.2"
   
   if __name__ == "__main__":
       print(f"Math Library v{VERSION}")
       print(f"5 + 3 = {add(5, 3)}")
       print(f"10 - 4 = {subtract(10, 4)}")
       print(f"6 * 7 = {multiply(6, 7)}")
       print(f"15 / 3 = {divide(15, 3)}")
       print(f"2 ** 8 = {power(2, 8)}")
       print(f"√16 = {square_root(16)}")
   ```

4. **Commit v1.2:**
   ```bash
   git add math_operations.py
   git commit -m "v1.2: Add power and square root functions with validation"
   ```

5. **Add constants and utility functions (v1.3):**
   ```python
   # Create constants.py
   """
   Mathematical Constants
   """
   
   import math
   
   PI = math.pi
   E = math.e
   GOLDEN_RATIO = 1.618033988749895
   ```

   ```python
   # Create utils.py
   """
   Utility functions for math operations
   """
   
   def is_even(n):
       """Check if number is even."""
       return n % 2 == 0
   
   def is_prime(n):
       """Check if number is prime."""
       if n < 2:
           return False
       for i in range(2, int(n ** 0.5) + 1):
           if n % i == 0:
               return False
       return True
   
   def factorial(n):
       """Calculate factorial of n."""
       if n < 0:
           raise ValueError("Factorial not defined for negative numbers")
       if n <= 1:
           return 1
       return n * factorial(n - 1)
   ```

6. **Update main file to use new modules:**
   ```python
   # Update math_operations.py
   """
   Mathematical Operations Library - Version 1.3
   Exercise 1.3: Git History Navigation
   """
   
   import math
   from constants import PI, E, GOLDEN_RATIO
   from utils import is_even, is_prime, factorial
   
   def add(a, b):
       """Add two numbers."""
       return a + b
   
   def subtract(a, b):
       """Subtract b from a."""
       return a - b
   
   def multiply(a, b):
       """Multiply two numbers."""
       return a * b
   
   def divide(a, b):
       """Divide a by b."""
       if b == 0:
           raise ValueError("Division by zero is not allowed")
       return a / b
   
   def power(a, b):
       """Raise a to the power of b."""
       return a ** b
   
   def square_root(a):
       """Calculate square root of a."""
       if a < 0:
           raise ValueError("Square root of negative number is not real")
       return math.sqrt(a)
   
   def circle_area(radius):
       """Calculate area of circle."""
       return PI * radius ** 2
   
   # Version 1.3 - Added constants and utilities
   VERSION = "1.3"
   
   if __name__ == "__main__":
       print(f"Math Library v{VERSION}")
       print(f"Constants: π={PI:.3f}, e={E:.3f}, φ={GOLDEN_RATIO:.3f}")
       print()
       
       print("Basic Operations:")
       print(f"5 + 3 = {add(5, 3)}")
       print(f"10 - 4 = {subtract(10, 4)}")
       print(f"6 * 7 = {multiply(6, 7)}")
       print(f"15 / 3 = {divide(15, 3)}")
       
       print("\nAdvanced Operations:")
       print(f"2 ** 8 = {power(2, 8)}")
       print(f"√16 = {square_root(16)}")
       print(f"Circle area (r=5): {circle_area(5):.2f}")
       
       print("\nUtilities:")
       print(f"Is 8 even? {is_even(8)}")
       print(f"Is 17 prime? {is_prime(17)}")
       print(f"5! = {factorial(5)}")
   ```

7. **Commit all v1.3 changes:**
   ```bash
   git add constants.py utils.py math_operations.py
   git commit -m "v1.3: Add constants, utilities, and modular structure"
   ```

### Step 3: Practice History Navigation

1. **View basic log:**
   ```bash
   git log
   # Shows full commit details
   ```

2. **View compact log:**
   ```bash
   git log --oneline
   # Shows abbreviated commit hashes and messages
   ```

3. **View log with file statistics:**
   ```bash
   git log --stat
   # Shows which files changed and how many lines
   ```

4. **View log with actual changes:**
   ```bash
   git log --patch
   # Shows the actual diff for each commit
   ```

5. **Limit log output:**
   ```bash
   git log -3
   # Show only last 3 commits
   
   git log --oneline -2
   # Show last 2 commits in compact format
   ```

### Step 4: Examine Specific Commits

1. **Show specific commit details:**
   ```bash
   # Get commit hash from git log --oneline
   git show <commit-hash>
   # Shows full details of that specific commit
   ```

2. **Show commit with different levels of detail:**
   ```bash
   git show --stat <commit-hash>
   # Shows files changed without full diff
   
   git show --name-only <commit-hash>
   # Shows only file names that changed
   ```

3. **Show specific file in a commit:**
   ```bash
   git show <commit-hash>:math_operations.py
   # Shows content of file at that commit
   ```

### Step 5: Compare Different Versions

1. **Compare current version with previous commits:**
   ```bash
   git diff HEAD~1
   # Compare current with previous commit
   
   git diff HEAD~2
   # Compare current with 2 commits ago
   
   git diff HEAD~3
   # Compare current with 3 commits ago (should be first commit)
   ```

2. **Compare specific commits:**
   ```bash
   # Get commit hashes from git log --oneline
   git diff <old-commit-hash> <new-commit-hash>
   # Shows changes between two specific commits
   ```

3. **Compare specific files across commits:**
   ```bash
   git diff HEAD~2 HEAD -- math_operations.py
   # Shows changes to specific file between commits
   ```

4. **See file evolution:**
   ```bash
   git log --patch -- math_operations.py
   # Shows all changes to specific file over time
   ```

### Step 6: Advanced History Exploration

1. **Search commit messages:**
   ```bash
   git log --grep="Add"
   # Find commits with "Add" in message
   
   git log --grep="v1"
   # Find commits with version information
   ```

2. **Search by author (if working with others):**
   ```bash
   git log --author="Your Name"
   # Show only your commits
   ```

3. **Show file history:**
   ```bash
   git log --follow -- math_operations.py
   # Track file even if it was renamed
   ```

4. **Blame - see who changed each line:**
   ```bash
   git blame math_operations.py
   # Shows who last modified each line
   ```

5. **Find when something was introduced:**
   ```bash
   git log -S "square_root"
   # Find commits that added/removed "square_root"
   ```

### Step 7: Visual History (if available)

1. **Graphical log:**
   ```bash
   git log --graph --oneline --all
   # Shows commits in a graph format
   ```

2. **Pretty formatting:**
   ```bash
   git log --pretty=format:"%h %an %ar %s"
   # Custom format: hash, author, relative date, subject
   ```

## Practical Exercises

### Exercise A: Time Travel
1. Use `git show` to view the math_operations.py file as it was in each version
2. Compare VERSION 1.0 vs VERSION 1.3 using `git diff`
3. Find exactly when the `power` function was added

### Exercise B: Detective Work
1. Use `git blame` to see who (you) added each function
2. Use `git log -S` to find when "factorial" was first mentioned
3. Find the commit that introduced the most lines of code

### Exercise C: History Analysis
1. Count how many commits you have: `git rev-list --count HEAD`
2. Find your longest commit message
3. Calculate how many files you've changed across all commits

## Verification Steps

1. **Test time travel:**
   ```bash
   # Copy a file from an old commit
   git show HEAD~2:math_operations.py > old_version.py
   python old_version.py
   # Should run the older version
   rm old_version.py
   ```

2. **Verify current state:**
   ```bash
   python math_operations.py
   # Should show v1.3 with all features
   ```

3. **Check history completeness:**
   ```bash
   git log --oneline
   # Should show 4 commits (v1.0, v1.1, v1.2, v1.3)
   ```

## Expected Results

After completing this exercise, you should have:

- ✅ Rich commit history with 4 distinct versions
- ✅ Ability to navigate history with various `git log` options
- ✅ Understanding of `git show` for examining commits
- ✅ Skills to compare versions with `git diff`
- ✅ Knowledge of searching through history
- ✅ Working math library demonstrating evolution

## Common Issues and Solutions

### Issue: Too much output from git log
**Solution**: Use `q` to quit the pager, or use `--oneline` for compact view

### Issue: Can't find specific commit
**Solution**: Use `git log --grep="search term"` or `git log -S "code"`

### Issue: Diff output is confusing
**Solution**: Use `--stat` for summary or focus on specific files

## Extension Challenges

1. **Advanced Search**: Find commits that modified only test files
2. **Statistics**: Calculate average commit message length
3. **Visualization**: Create a timeline of your project development
4. **Comparison**: Compare first and last versions side by side

## Assessment Checklist

- [ ] Can navigate commit history effectively
- [ ] Understands different `git log` options
- [ ] Can examine specific commits with `git show`
- [ ] Knows how to compare versions with `git diff`
- [ ] Can search through commit history
- [ ] Understands how to track file evolution
- [ ] Has created meaningful commit history for analysis
# Exercise 1.1: First Repository Setup

**Objective**: Create your first Git repository and practice basic Git commands with Python code.

**Estimated Time**: 45 minutes

**Prerequisites**: 
- Git installed and configured
- Python 3.8+ installed
- Text editor ready

## Learning Goals

By completing this exercise, you will:
- Initialize your first Git repository
- Practice basic Git commands (`init`, `add`, `commit`, `status`)
- Work with Python files in version control
- Understand the Git workflow with real code

## Step-by-Step Instructions

### Step 1: Setup Project Directory

1. **Create a new directory for your project:**
   ```bash
   mkdir my-first-python-repo
   cd my-first-python-repo
   ```

2. **Initialize Git repository:**
   ```bash
   git init
   ```

3. **Verify Git initialization:**
   ```bash
   ls -la
   # You should see a .git directory
   git status
   # Should show "On branch main" (or master)
   ```

### Step 2: Create Your First Python File

1. **Create a simple Python script:**
   ```bash
   # Create the file
   touch hello_world.py
   ```

2. **Add content to the file using your text editor:**
   ```python
   #!/usr/bin/env python3
   """
   My First Git Repository - Hello World
   
   This file demonstrates basic Git workflow with Python code.
   """
   
   def greet(name="World"):
       """
       Return a greeting message.
       
       Args:
           name (str): Name to greet
           
       Returns:
           str: Greeting message
       """
       return f"Hello, {name}!"
   
   
   def main():
       """Main function to run the program."""
       print(greet())
       print(greet("Git User"))
       print("Welcome to Git version control!")
   
   
   if __name__ == "__main__":
       main()
   ```

3. **Test your Python script:**
   ```bash
   python hello_world.py
   ```
   You should see:
   ```
   Hello, World!
   Hello, Git User!
   Welcome to Git version control!
   ```

### Step 3: Practice Git Status and Add

1. **Check repository status:**
   ```bash
   git status
   ```
   Note that `hello_world.py` appears as an "untracked file"

2. **Add the file to staging area:**
   ```bash
   git add hello_world.py
   ```

3. **Check status again:**
   ```bash
   git status
   ```
   Now the file should be listed under "Changes to be committed"

### Step 4: Make Your First Commit

1. **Create your first commit:**
   ```bash
   git commit -m "Add hello world Python script with greeting functions"
   ```

2. **Verify the commit:**
   ```bash
   git status
   # Should show "nothing to commit, working tree clean"
   
   git log
   # Should show your commit with message, author, and timestamp
   ```

### Step 5: Make Changes and Practice the Workflow

1. **Modify the Python file to add a new function:**
   ```python
   # Add this function after the greet function
   def calculate_age_in_days(age_years):
       """
       Calculate age in days (approximate).
       
       Args:
           age_years (int): Age in years
           
       Returns:
           int: Approximate age in days
       """
       return age_years * 365
   
   
   def get_user_info():
       """Get user information interactively."""
       name = input("What's your name? ")
       try:
           age = int(input("What's your age? "))
           days = calculate_age_in_days(age)
           print(f"Hi {name}! You're approximately {days} days old.")
       except ValueError:
           print("Please enter a valid age.")
   
   
   # Update the main function
   def main():
       """Main function to run the program."""
       print(greet())
       print(greet("Git User"))
       print("Welcome to Git version control!")
       print("\n" + "="*40)
       get_user_info()
   ```

2. **Check what changed:**
   ```bash
   git status
   # Should show hello_world.py as modified
   
   git diff
   # Shows exactly what lines changed
   ```

3. **Stage and commit the changes:**
   ```bash
   git add hello_world.py
   git commit -m "Add age calculation and user interaction features"
   ```

### Step 6: Create Additional Files

1. **Create a utility module:**
   ```bash
   touch math_utils.py
   ```

   Add this content:
   ```python
   """
   Math utilities for the Git learning project.
   """
   
   def add_numbers(a, b):
       """Add two numbers."""
       return a + b
   
   
   def multiply_numbers(a, b):
       """Multiply two numbers."""
       return a * b
   
   
   def is_even(number):
       """Check if a number is even."""
       return number % 2 == 0
   
   
   def factorial(n):
       """Calculate factorial of a number."""
       if n < 0:
           raise ValueError("Factorial not defined for negative numbers")
       if n <= 1:
           return 1
       return n * factorial(n - 1)
   ```

2. **Create a configuration file:**
   ```bash
   touch config.py
   ```

   Add this content:
   ```python
   """
   Configuration settings for the Git learning project.
   """
   
   # Application settings
   APP_NAME = "My First Git Repository"
   VERSION = "1.0.0"
   AUTHOR = "Your Name"
   
   # Default values
   DEFAULT_GREETING = "Hello, World!"
   MAX_AGE = 150
   MIN_AGE = 0
   
   # Feature flags
   ENABLE_USER_INTERACTION = True
   ENABLE_AGE_CALCULATION = True
   DEBUG_MODE = False
   ```

3. **Update hello_world.py to use the new modules:**
   ```python
   #!/usr/bin/env python3
   """
   My First Git Repository - Hello World
   
   This file demonstrates basic Git workflow with Python code.
   """
   
   import config
   from math_utils import add_numbers, factorial, is_even
   
   
   def greet(name="World"):
       """
       Return a greeting message.
       
       Args:
           name (str): Name to greet
           
       Returns:
           str: Greeting message
       """
       return f"Hello, {name}!"
   
   
   def calculate_age_in_days(age_years):
       """
       Calculate age in days (approximate).
       
       Args:
           age_years (int): Age in years
           
       Returns:
           int: Approximate age in days
       """
       return multiply_numbers(age_years, 365)
   
   
   def get_user_info():
       """Get user information interactively."""
       if not config.ENABLE_USER_INTERACTION:
           print("User interaction is disabled.")
           return
       
       name = input("What's your name? ")
       try:
           age = int(input("What's your age? "))
           
           if age < config.MIN_AGE or age > config.MAX_AGE:
               print(f"Age must be between {config.MIN_AGE} and {config.MAX_AGE}")
               return
           
           days = calculate_age_in_days(age)
           print(f"Hi {name}! You're approximately {days} days old.")
           
           if config.ENABLE_AGE_CALCULATION:
               print(f"Is your age even? {is_even(age)}")
               if age <= 10:
                   print(f"{age}! = {factorial(age)}")
           
       except ValueError:
           print("Please enter a valid age.")
   
   
   def main():
       """Main function to run the program."""
       print(f"=== {config.APP_NAME} v{config.VERSION} ===")
       print(f"By: {config.AUTHOR}")
       print()
       
       print(greet())
       print(greet("Git User"))
       print("Welcome to Git version control!")
       
       if config.DEBUG_MODE:
           print("Debug: Testing math utilities...")
           print(f"5 + 3 = {add_numbers(5, 3)}")
       
       print("\n" + "="*40)
       get_user_info()
   
   
   if __name__ == "__main__":
       main()
   ```

### Step 7: Work with Multiple Files

1. **Check status of all files:**
   ```bash
   git status
   ```
   You should see multiple untracked and modified files.

2. **Add files individually:**
   ```bash
   git add math_utils.py
   git status
   
   git add config.py
   git status
   
   git add hello_world.py
   git status
   ```

3. **Commit all changes:**
   ```bash
   git commit -m "Refactor code into modules and add configuration
   
   - Create math_utils.py with mathematical functions
   - Add config.py for application settings
   - Update hello_world.py to use new modules
   - Add feature flags and validation"
   ```

### Step 8: Practice Git Log and History

1. **View commit history:**
   ```bash
   git log
   ```

2. **View compact history:**
   ```bash
   git log --oneline
   ```

3. **View detailed changes:**
   ```bash
   git log --stat
   git log --patch
   ```

4. **View specific commit:**
   ```bash
   # Get commit hash from git log --oneline
   git show <commit-hash>
   ```

## Verification Steps

**Test your setup by running these commands:**

1. **Verify Python functionality:**
   ```bash
   python hello_world.py
   ```

2. **Verify Git history:**
   ```bash
   git log --oneline
   # Should show at least 3 commits
   ```

3. **Verify repository status:**
   ```bash
   git status
   # Should show "nothing to commit, working tree clean"
   ```

4. **Test interactive features:**
   Run the program and interact with it to ensure all functionality works.

## Expected Results

After completing this exercise, you should have:

- ✅ A Git repository with `.git` directory
- ✅ At least 3 meaningful commits
- ✅ 3 Python files: `hello_world.py`, `math_utils.py`, `config.py`
- ✅ Working Python application with modular structure
- ✅ Clean Git status (no uncommitted changes)
- ✅ Understanding of basic Git workflow

## Common Issues and Solutions

### Issue: "git: command not found"
**Solution**: Install Git from [git-scm.com](https://git-scm.com)

### Issue: "Please tell me who you are"
**Solution**: Configure Git with your identity:
```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

### Issue: Python import errors
**Solution**: Make sure all files are in the same directory and have the correct syntax.

### Issue: Empty commit message
**Solution**: Always provide a meaningful commit message with `-m` flag.

## Extension Challenges

Once you complete the basic exercise, try these additional challenges:

### Challenge 1: Add Documentation
- Create a `README.md` file for your project
- Add docstrings to all functions
- Commit the documentation changes

### Challenge 2: Error Handling
- Add try/except blocks for better error handling
- Test edge cases in your functions
- Commit improvements separately

### Challenge 3: Testing
- Create a simple test file to verify your functions work
- Add test cases for edge conditions
- Commit tests as a separate feature

### Challenge 4: Git Ignore
- Create a `.gitignore` file
- Add common Python ignore patterns
- Test that ignored files don't appear in `git status`

## Reflection Questions

1. **Workflow Understanding**: Describe the basic Git workflow you practiced.

2. **File Tracking**: What's the difference between untracked, staged, and committed files?

3. **Commit Messages**: Why are good commit messages important?

4. **Project Structure**: How does modular code organization help with version control?

5. **Next Steps**: What Git features would you like to learn next?

## Assessment Checklist

- [ ] Repository successfully initialized
- [ ] All Python files created and functional
- [ ] At least 3 commits with meaningful messages
- [ ] Clean working directory (no uncommitted changes)
- [ ] Can view and understand commit history
- [ ] Application runs without errors
- [ ] Demonstrates understanding of Git workflow

**Estimated completion time**: 45 minutes  
**Difficulty**: Beginner  
**Skills practiced**: `git init`, `git add`, `git commit`, `git status`, `git log`
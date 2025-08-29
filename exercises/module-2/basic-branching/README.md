# Exercise 2.1: Basic Branching

**Objective**: Learn to create, switch between, and manage Git branches with Python development.

**Estimated Time**: 50 minutes

**Prerequisites**: 
- Completed Module 1 exercises
- Understanding of Git commit workflow
- Basic Python programming knowledge

## Learning Goals

By completing this exercise, you will:
- Understand the concept and benefits of Git branches
- Create and switch between branches
- Work on parallel features in different branches
- Practice branch management commands
- See how branches enable safe experimentation

## Step-by-Step Instructions

### Step 1: Set Up Web Application Project

1. **Create a new web application project:**
   ```bash
   mkdir web-calculator
   cd web-calculator
   git init
   ```

2. **Create the main application file:**
   ```python
   # app.py
   """
   Web Calculator - Exercise 2.1
   Demonstrates Git branching with web development.
   """
   
   from flask import Flask, render_template, request, jsonify
   
   app = Flask(__name__)
   
   class Calculator:
       """Simple calculator for web interface."""
       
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
   
   @app.route('/')
   def index():
       """Main page."""
       return '''
       <!DOCTYPE html>
       <html>
       <head>
           <title>Web Calculator</title>
           <style>
               body { font-family: Arial, sans-serif; margin: 50px; }
               .calculator { max-width: 400px; margin: 0 auto; }
               input, button { padding: 10px; margin: 5px; }
               button { background: #007bff; color: white; border: none; }
           </style>
       </head>
       <body>
           <div class="calculator">
               <h1>Web Calculator v1.0</h1>
               <form action="/calculate" method="post">
                   <input type="number" name="a" placeholder="First number" required>
                   <select name="operation">
                       <option value="add">+</option>
                       <option value="subtract">-</option>
                       <option value="multiply">*</option>
                       <option value="divide">/</option>
                   </select>
                   <input type="number" name="b" placeholder="Second number" required>
                   <button type="submit">Calculate</button>
               </form>
           </div>
       </body>
       </html>
       '''
   
   @app.route('/calculate', methods=['POST'])
   def calculate():
       """Perform calculation."""
       try:
           a = float(request.form['a'])
           b = float(request.form['b'])
           operation = request.form['operation']
           
           calc = Calculator()
           
           if operation == 'add':
               result = calc.add(a, b)
           elif operation == 'subtract':
               result = calc.subtract(a, b)
           elif operation == 'multiply':
               result = calc.multiply(a, b)
           elif operation == 'divide':
               result = calc.divide(a, b)
           else:
               return "Invalid operation", 400
           
           return f"<h1>Result: {a} {operation} {b} = {result}</h1><a href='/'>Back</a>"
           
       except Exception as e:
           return f"<h1>Error: {str(e)}</h1><a href='/'>Back</a>"
   
   if __name__ == '__main__':
       app.run(debug=True)
   ```

3. **Create requirements file:**
   ```text
   # requirements.txt
   Flask==2.3.3
   ```

4. **Create .gitignore:**
   ```text
   # .gitignore
   __pycache__/
   *.pyc
   *.pyo
   .env
   venv/
   instance/
   .flask_session
   ```

5. **Initial commit on main branch:**
   ```bash
   git add .
   git commit -m "Initial web calculator with basic operations"
   
   # Check current branch
   git branch
   # Should show * main (or * master)
   ```

### Step 2: Understanding Branches

1. **View current branch information:**
   ```bash
   git branch
   # Shows all local branches with * indicating current
   
   git branch -v
   # Shows branches with last commit info
   
   git status
   # Shows current branch in status message
   ```

2. **Understand what a branch represents:**
   ```bash
   git log --oneline
   # Shows commit history - this is what main branch points to
   ```

### Step 3: Create Your First Feature Branch

1. **Create a branch for adding scientific functions:**
   ```bash
   git branch feature/scientific-operations
   
   git branch
   # Should show both main and feature/scientific-operations
   # * still points to main
   ```

2. **Switch to the new branch:**
   ```bash
   git checkout feature/scientific-operations
   # or use: git switch feature/scientific-operations (Git 2.23+)
   
   git branch
   # * should now point to feature/scientific-operations
   ```

3. **Verify you're on the feature branch:**
   ```bash
   git status
   # Should show "On branch feature/scientific-operations"
   ```

### Step 4: Develop on Feature Branch

1. **Add scientific operations to the Calculator class:**
   ```python
   # Update app.py - add these methods to Calculator class
   import math
   
   class Calculator:
       """Calculator with scientific operations."""
       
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
       
       # New scientific operations
       @staticmethod
       def power(a, b):
           return a ** b
       
       @staticmethod
       def square_root(a):
           if a < 0:
               raise ValueError("Cannot calculate square root of negative number")
           return math.sqrt(a)
       
       @staticmethod
       def sin(a):
           return math.sin(math.radians(a))
       
       @staticmethod
       def cos(a):
           return math.cos(math.radians(a))
       
       @staticmethod
       def logarithm(a):
           if a <= 0:
               raise ValueError("Logarithm undefined for non-positive numbers")
           return math.log(a)
   ```

2. **Update the web interface to include scientific operations:**
   ```python
   # Update the HTML in index() function
   @app.route('/')
   def index():
       """Main page."""
       return '''
       <!DOCTYPE html>
       <html>
       <head>
           <title>Web Calculator</title>
           <style>
               body { font-family: Arial, sans-serif; margin: 50px; }
               .calculator { max-width: 500px; margin: 0 auto; }
               input, button, select { padding: 10px; margin: 5px; }
               button { background: #007bff; color: white; border: none; cursor: pointer; }
               .scientific { background: #28a745; }
               .single-input { display: none; }
           </style>
           <script>
               function toggleInputs() {
                   const operation = document.getElementById('operation').value;
                   const secondInput = document.getElementById('second-input');
                   const singleOps = ['square_root', 'sin', 'cos', 'logarithm'];
                   
                   if (singleOps.includes(operation)) {
                       secondInput.style.display = 'none';
                   } else {
                       secondInput.style.display = 'block';
                   }
               }
           </script>
       </head>
       <body>
           <div class="calculator">
               <h1>Scientific Web Calculator v2.0</h1>
               <form action="/calculate" method="post">
                   <input type="number" step="any" name="a" placeholder="First number" required>
                   <select name="operation" id="operation" onchange="toggleInputs()">
                       <optgroup label="Basic Operations">
                           <option value="add">+</option>
                           <option value="subtract">-</option>
                           <option value="multiply">*</option>
                           <option value="divide">/</option>
                       </optgroup>
                       <optgroup label="Scientific Operations">
                           <option value="power">x^y</option>
                           <option value="square_root">√x</option>
                           <option value="sin">sin(x)</option>
                           <option value="cos">cos(x)</option>
                           <option value="logarithm">ln(x)</option>
                       </optgroup>
                   </select>
                   <div id="second-input">
                       <input type="number" step="any" name="b" placeholder="Second number">
                   </div>
                   <button type="submit">Calculate</button>
               </form>
           </div>
       </body>
       </html>
       '''
   ```

3. **Update the calculate route for new operations:**
   ```python
   # Update calculate() function
   @app.route('/calculate', methods=['POST'])
   def calculate():
       """Perform calculation."""
       try:
           a = float(request.form['a'])
           operation = request.form['operation']
           
           # Single-input operations
           single_input_ops = ['square_root', 'sin', 'cos', 'logarithm']
           if operation in single_input_ops:
               b = None
           else:
               b = float(request.form['b'])
           
           calc = Calculator()
           
           if operation == 'add':
               result = calc.add(a, b)
               expr = f"{a} + {b}"
           elif operation == 'subtract':
               result = calc.subtract(a, b)
               expr = f"{a} - {b}"
           elif operation == 'multiply':
               result = calc.multiply(a, b)
               expr = f"{a} × {b}"
           elif operation == 'divide':
               result = calc.divide(a, b)
               expr = f"{a} ÷ {b}"
           elif operation == 'power':
               result = calc.power(a, b)
               expr = f"{a}^{b}"
           elif operation == 'square_root':
               result = calc.square_root(a)
               expr = f"√{a}"
           elif operation == 'sin':
               result = calc.sin(a)
               expr = f"sin({a}°)"
           elif operation == 'cos':
               result = calc.cos(a)
               expr = f"cos({a}°)"
           elif operation == 'logarithm':
               result = calc.logarithm(a)
               expr = f"ln({a})"
           else:
               return "Invalid operation", 400
           
           return f'''
           <div style="font-family: Arial; margin: 50px; text-align: center;">
               <h1>Result: {expr} = {result:.6f}</h1>
               <a href="/" style="text-decoration: none; background: #007bff; color: white; padding: 10px; border-radius: 5px;">Calculate Another</a>
           </div>
           '''
           
       except Exception as e:
           return f'''
           <div style="font-family: Arial; margin: 50px; text-align: center;">
               <h1>Error: {str(e)}</h1>
               <a href="/" style="text-decoration: none; background: #dc3545; color: white; padding: 10px; border-radius: 5px;">Try Again</a>
           </div>
           '''
   ```

4. **Commit the scientific features:**
   ```bash
   git add app.py
   git commit -m "Add scientific operations: power, sqrt, sin, cos, logarithm"
   
   git log --oneline
   # Should show new commit on feature branch
   ```

### Step 5: Create Another Branch

1. **Switch back to main branch:**
   ```bash
   git checkout main
   
   # Look at app.py - should be the original version!
   # Scientific features are not here
   ```

2. **Create a different feature branch from main:**
   ```bash
   git checkout -b feature/history-tracking
   # This creates and switches to the new branch in one command
   
   git branch
   # Should show all three branches
   ```

3. **Add history tracking feature:**
   ```python
   # Add this to app.py after the Calculator class
   class CalculationHistory:
       """Track calculation history."""
       
       def __init__(self):
           self.history = []
       
       def add_calculation(self, expression, result):
           """Add calculation to history."""
           self.history.append({
               'expression': expression,
               'result': result,
               'timestamp': datetime.now().strftime('%H:%M:%S')
           })
       
       def get_history(self):
           """Get calculation history."""
           return self.history
       
       def clear_history(self):
           """Clear calculation history."""
           self.history = []
   
   # Add this import at the top
   from datetime import datetime
   
   # Create global history instance
   calc_history = CalculationHistory()
   ```

4. **Add history routes:**
   ```python
   # Add these routes to app.py
   @app.route('/history')
   def history():
       """Show calculation history."""
       history_list = calc_history.get_history()
       
       html = '''
       <!DOCTYPE html>
       <html>
       <head>
           <title>Calculation History</title>
           <style>
               body { font-family: Arial, sans-serif; margin: 50px; }
               .history { max-width: 600px; margin: 0 auto; }
               .calculation { padding: 10px; border-bottom: 1px solid #ddd; }
               button { background: #007bff; color: white; border: none; padding: 10px; margin: 5px; }
           </style>
       </head>
       <body>
           <div class="history">
               <h1>Calculation History</h1>
       '''
       
       if history_list:
           for calc in reversed(history_list):  # Show newest first
               html += f'''
               <div class="calculation">
                   <strong>{calc["timestamp"]}</strong> - {calc["expression"]} = {calc["result"]}
               </div>
               '''
       else:
           html += '<p>No calculations yet.</p>'
       
       html += '''
               <br>
               <a href="/"><button>Back to Calculator</button></a>
               <a href="/clear-history"><button style="background: #dc3545;">Clear History</button></a>
           </div>
       </body>
       </html>
       '''
       
       return html
   
   @app.route('/clear-history')
   def clear_history():
       """Clear calculation history."""
       calc_history.clear_history()
       return '<script>alert("History cleared!"); window.location.href="/history";</script>'
   ```

5. **Update main page to include history link:**
   ```python
   # Update the HTML in index() to add history link
   # Add this before the closing </div> in the calculator div:
   # <br><a href="/history" style="text-decoration: none; background: #28a745; color: white; padding: 8px; border-radius: 3px;">View History</a>
   ```

6. **Update calculate function to save to history:**
   ```python
   # In calculate() function, before returning result, add:
   # calc_history.add_calculation(expr, result)
   ```

7. **Commit history feature:**
   ```bash
   git add app.py
   git commit -m "Add calculation history tracking and display"
   ```

### Step 6: Compare Branches

1. **View differences between branches:**
   ```bash
   # Compare current branch with main
   git diff main
   
   # Compare with scientific operations branch
   git diff feature/scientific-operations
   ```

2. **Switch between branches and see changes:**
   ```bash
   git checkout main
   # Look at app.py - original version
   
   git checkout feature/scientific-operations
   # Look at app.py - has scientific functions
   
   git checkout feature/history-tracking
   # Look at app.py - has history functionality
   ```

3. **View branch commit history:**
   ```bash
   git log --oneline --all --graph
   # Shows branching visualization
   ```

### Step 7: Practice Branch Management

1. **List all branches with information:**
   ```bash
   git branch -v
   # Shows last commit on each branch
   
   git branch -vv
   # Shows tracking branch information (if any)
   ```

2. **Create a quick experimental branch:**
   ```bash
   git checkout main
   git checkout -b experiment/styling-improvements
   
   # Make a quick change
   echo "/* Experimental styles */" >> styles.css
   git add styles.css
   git commit -m "Experiment: add external CSS file"
   
   # Delete the experimental branch
   git checkout main
   git branch -d experiment/styling-improvements
   ```

3. **Practice branch switching with uncommitted changes:**
   ```bash
   git checkout feature/history-tracking
   
   # Make some changes but don't commit
   echo "# TODO: Add more features" >> README.md
   
   # Try to switch branches
   git checkout main
   # Git will warn about uncommitted changes
   
   # Clean up
   rm README.md  # or commit the changes
   git checkout main
   ```

## Verification Steps

1. **Test each branch's functionality:**
   ```bash
   # Test main branch
   git checkout main
   python app.py
   # Visit http://localhost:5000 - should see basic calculator
   
   # Test scientific operations branch
   git checkout feature/scientific-operations
   python app.py
   # Should see scientific calculator with advanced functions
   
   # Test history tracking branch
   git checkout feature/history-tracking
   python app.py
   # Should see calculator with history functionality
   ```

2. **Verify branch structure:**
   ```bash
   git log --oneline --all --graph
   # Should show clear branching pattern
   
   git branch -v
   # Should show all branches with their last commits
   ```

## Expected Results

After completing this exercise, you should have:

- ✅ Understanding of Git branch concepts
- ✅ Three branches: main, feature/scientific-operations, feature/history-tracking
- ✅ Different functionality on each branch
- ✅ Ability to switch between branches and see changes
- ✅ Experience with branch creation and management commands

## Common Issues and Solutions

### Issue: "error: Your local changes would be overwritten"
**Solution**: Commit or stash changes before switching branches

### Issue: Can't remember which branch has which features
**Solution**: Use descriptive branch names and `git branch -v` to see last commits

### Issue: Lost track of current branch
**Solution**: Use `git status` or `git branch` to see current branch

## Branch Commands Summary

| Command | Purpose |
|---------|---------|
| `git branch` | List all branches |
| `git branch <name>` | Create new branch |
| `git checkout <name>` | Switch to branch |
| `git checkout -b <name>` | Create and switch to branch |
| `git branch -d <name>` | Delete branch (safe) |
| `git branch -D <name>` | Force delete branch |
| `git log --graph --all` | Visualize branch structure |

## Extension Challenges

1. **Feature Integration**: Think about how to combine scientific operations with history tracking
2. **Branch Naming**: Practice different branch naming conventions
3. **Experimental Features**: Create temporary branches for trying new ideas
4. **Branch Cleanup**: Practice deleting old branches safely

## Assessment Checklist

- [ ] Can create branches with appropriate names
- [ ] Can switch between branches successfully
- [ ] Understands that each branch has independent changes
- [ ] Can view branch differences and history
- [ ] Knows how to clean up unnecessary branches
- [ ] Has working features on separate branches
- [ ] Understands when and why to use branches
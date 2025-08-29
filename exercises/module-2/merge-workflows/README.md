# Exercise 2.2: Merge Workflows

**Objective**: Learn to merge branches and resolve conflicts in realistic development scenarios.

**Estimated Time**: 60 minutes

**Prerequisites**: 
- Completed Exercise 2.1 (Basic Branching)
- Understanding of branch creation and switching
- Python web development basics

## Learning Goals

By completing this exercise, you will:
- Understand different types of merges (fast-forward, three-way)
- Practice merging branches successfully
- Experience and resolve merge conflicts
- Learn merge strategies and best practices
- Integrate features from multiple branches

## Step-by-Step Instructions

### Step 1: Prepare Merge Environment

1. **Continue from previous exercise or set up similar structure:**
   ```bash
   cd web-calculator  # From Exercise 2.1
   
   # Verify you have the branches
   git branch
   # Should show: main, feature/scientific-operations, feature/history-tracking
   
   # Start from main branch
   git checkout main
   ```

2. **Review current state:**
   ```bash
   git log --oneline --all --graph
   # Shows the current branch structure
   ```

### Step 2: Simple Fast-Forward Merge

1. **Create a simple feature branch for UI improvements:**
   ```bash
   git checkout main
   git checkout -b feature/ui-improvements
   ```

2. **Make simple UI improvements:**
   ```python
   # Update app.py - improve the styling in index() function
   @app.route('/')
   def index():
       return '''
       <!DOCTYPE html>
       <html>
       <head>
           <title>Web Calculator</title>
           <meta charset="UTF-8">
           <meta name="viewport" content="width=device-width, initial-scale=1.0">
           <style>
               * { margin: 0; padding: 0; box-sizing: border-box; }
               body { 
                   font-family: 'Segoe UI', Arial, sans-serif; 
                   background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                   min-height: 100vh;
                   display: flex;
                   justify-content: center;
                   align-items: center;
               }
               .calculator { 
                   background: white;
                   max-width: 400px; 
                   padding: 30px;
                   border-radius: 15px;
                   box-shadow: 0 10px 30px rgba(0,0,0,0.3);
               }
               h1 { 
                   text-align: center; 
                   color: #333; 
                   margin-bottom: 30px;
                   font-size: 24px;
               }
               input, button, select { 
                   width: 100%;
                   padding: 12px; 
                   margin: 8px 0; 
                   border: 2px solid #ddd;
                   border-radius: 8px;
                   font-size: 16px;
               }
               button { 
                   background: linear-gradient(45deg, #007bff, #0056b3);
                   color: white; 
                   border: none; 
                   cursor: pointer;
                   font-weight: bold;
                   transition: transform 0.2s;
               }
               button:hover { 
                   transform: translateY(-2px);
                   box-shadow: 0 5px 15px rgba(0,123,255,0.4);
               }
               select { background: white; }
               input:focus, select:focus { 
                   outline: none; 
                   border-color: #007bff; 
                   box-shadow: 0 0 0 3px rgba(0,123,255,0.1);
               }
           </style>
       </head>
       <body>
           <div class="calculator">
               <h1>🧮 Web Calculator</h1>
               <form action="/calculate" method="post">
                   <input type="number" step="any" name="a" placeholder="Enter first number" required>
                   <select name="operation">
                       <option value="add">➕ Addition</option>
                       <option value="subtract">➖ Subtraction</option>
                       <option value="multiply">✖️ Multiplication</option>
                       <option value="divide">➗ Division</option>
                   </select>
                   <input type="number" step="any" name="b" placeholder="Enter second number" required>
                   <button type="submit">Calculate Result</button>
               </form>
           </div>
       </body>
       </html>
       '''
   ```

3. **Commit UI improvements:**
   ```bash
   git add app.py
   git commit -m "Improve UI with modern styling and responsive design"
   ```

4. **Perform fast-forward merge:**
   ```bash
   git checkout main
   git merge feature/ui-improvements
   # This should be a fast-forward merge since main hasn't changed
   
   git log --oneline
   # Should show the UI improvement commit now on main
   ```

5. **Clean up merged branch:**
   ```bash
   git branch -d feature/ui-improvements
   ```

### Step 3: Three-Way Merge (No Conflicts)

1. **Merge scientific operations into main:**
   ```bash
   git checkout main
   git merge feature/scientific-operations
   # This creates a merge commit since both branches have diverged
   ```

2. **Examine the merge:**
   ```bash
   git log --oneline --graph
   # Should show merge commit and both parent commits
   
   git show HEAD
   # Shows the merge commit details
   ```

3. **Test the merged functionality:**
   ```bash
   python app.py
   # Should now have both improved UI and scientific operations
   ```

### Step 4: Create Merge Conflicts

1. **Make conflicting changes on main:**
   ```bash
   git checkout main
   
   # Update the title and add some features
   # Modify the index() function to change the title
   ```

   ```python
   # In app.py, update the title in index() function:
   # Change <h1>🧮 Web Calculator</h1>
   # To: <h1>🧮 Advanced Web Calculator v3.0</h1>
   
   # Also add this new route for testing
   @app.route('/api/info')
   def api_info():
       """API information endpoint."""
       return jsonify({
           'name': 'Advanced Web Calculator',
           'version': '3.0',
           'features': ['basic_math', 'scientific_operations'],
           'status': 'active'
       })
   ```

2. **Commit changes on main:**
   ```bash
   git add app.py
   git commit -m "Update to v3.0 and add API info endpoint"
   ```

3. **Switch to history branch and make conflicting changes:**
   ```bash
   git checkout feature/history-tracking
   
   # Make conflicting changes to the same areas
   # Update the title differently and add conflicting features
   ```

   ```python
   # In app.py on history branch, change title to:
   # <h1>📊 Calculator with History v2.5</h1>
   
   # Add a conflicting API endpoint
   @app.route('/api/info')
   def api_info():
       """API information for history-enabled calculator."""
       return jsonify({
           'name': 'Calculator with History',
           'version': '2.5',
           'features': ['basic_math', 'history_tracking', 'data_export'],
           'database': 'enabled',
           'status': 'beta'
       })
   ```

4. **Commit conflicting changes:**
   ```bash
   git add app.py
   git commit -m "Update to v2.5 with history API and data export features"
   ```

### Step 5: Resolve Merge Conflicts

1. **Attempt to merge and encounter conflicts:**
   ```bash
   git checkout main
   git merge feature/history-tracking
   # This will create merge conflicts
   ```

2. **Examine the conflict:**
   ```bash
   git status
   # Shows conflicted files
   
   git diff
   # Shows conflict markers in detail
   ```

3. **Open app.py and find conflict markers:**
   ```python
   # You'll see something like this:
   <<<<<<< HEAD
       <h1>🧮 Advanced Web Calculator v3.0</h1>
   =======
       <h1>📊 Calculator with History v2.5</h1>
   >>>>>>> feature/history-tracking
   
   # And:
   <<<<<<< HEAD
   @app.route('/api/info')
   def api_info():
       """API information endpoint."""
       return jsonify({
           'name': 'Advanced Web Calculator',
           'version': '3.0',
           'features': ['basic_math', 'scientific_operations'],
           'status': 'active'
       })
   =======
   @app.route('/api/info')
   def api_info():
       """API information for history-enabled calculator."""
       return jsonify({
           'name': 'Calculator with History',
           'version': '2.5',
           'features': ['basic_math', 'history_tracking', 'data_export'],
           'database': 'enabled',
           'status': 'beta'
       })
   >>>>>>> feature/history-tracking
   ```

4. **Resolve conflicts by combining the best of both:**
   ```python
   # Replace the conflicted sections with:
   <h1>🧮📊 Advanced Calculator with History v3.0</h1>
   
   # And for the API:
   @app.route('/api/info')
   def api_info():
       """Comprehensive API information endpoint."""
       return jsonify({
           'name': 'Advanced Calculator with History',
           'version': '3.0',
           'features': [
               'basic_math', 
               'scientific_operations', 
               'history_tracking', 
               'data_export'
           ],
           'database': 'enabled',
           'status': 'active'
       })
   ```

5. **Test the resolution:**
   ```bash
   python app.py
   # Make sure the application still works
   # Test both scientific operations and history features
   ```

6. **Complete the merge:**
   ```bash
   git add app.py
   git status
   # Should show "All conflicts fixed but you are still merging"
   
   git commit -m "Merge history tracking: combine v3.0 features with history functionality
   
   Resolved conflicts by:
   - Combining titles to show both advanced and history features
   - Merging API endpoints to include all feature sets
   - Maintaining version 3.0 while adding history capabilities"
   ```

### Step 6: Advanced Merge Scenarios

1. **Create a branch with multiple files and conflicts:**
   ```bash
   git checkout -b feature/configuration-system
   
   # Create config.py
   cat > config.py << 'EOF'
   """
   Configuration system for web calculator.
   """
   
   class Config:
       SECRET_KEY = 'calculator-secret-key-v1'
       DEBUG = True
       HOST = '127.0.0.1'
       PORT = 5000
       
       # Calculator settings
       MAX_PRECISION = 10
       ENABLE_SCIENTIFIC = True
       ENABLE_HISTORY = True
       MAX_HISTORY_ITEMS = 100
       
       # API settings
       API_VERSION = '3.0'
       RATE_LIMIT = 1000  # requests per hour
   EOF
   
   # Create utils.py
   cat > utils.py << 'EOF'
   """
   Utility functions for the calculator.
   """
   
   import json
   from datetime import datetime
   
   def format_number(num, precision=6):
       """Format number for display."""
       if abs(num) > 1e6 or abs(num) < 1e-6:
           return f"{num:.2e}"
       return f"{num:.{precision}f}".rstrip('0').rstrip('.')
   
   def export_history_json(history_list):
       """Export history as JSON."""
       return json.dumps({
           'export_date': datetime.now().isoformat(),
           'calculations': history_list
       }, indent=2)
   
   def validate_number_input(value):
       """Validate numeric input."""
       try:
           return float(value)
       except (ValueError, TypeError):
           raise ValueError(f"Invalid number: {value}")
   EOF
   
   git add config.py utils.py
   git commit -m "Add configuration system and utility functions"
   ```

2. **Meanwhile, make changes to main:**
   ```bash
   git checkout main
   
   # Create a different config.py on main
   cat > config.py << 'EOF'
   """
   Simple configuration for web calculator.
   """
   
   # Basic settings
   DEBUG_MODE = True
   APP_NAME = "Advanced Calculator with History"
   VERSION = "3.0"
   
   # Server settings
   DEFAULT_HOST = 'localhost'
   DEFAULT_PORT = 8080
   
   # Feature flags
   SCIENTIFIC_ENABLED = True
   HISTORY_ENABLED = True
   API_ENABLED = True
   EOF
   
   git add config.py
   git commit -m "Add basic configuration file with feature flags"
   ```

3. **Merge with conflicts in new files:**
   ```bash
   git merge feature/configuration-system
   # Will have conflicts in config.py
   ```

4. **Resolve by combining both approaches:**
   ```python
   # Edit config.py to combine both approaches:
   """
   Comprehensive configuration for web calculator.
   """
   
   class Config:
       # App information
       APP_NAME = "Advanced Calculator with History"
       VERSION = "3.0"
       SECRET_KEY = 'calculator-secret-key-v1'
       
       # Server settings
       DEBUG = True
       HOST = 'localhost'
       PORT = 8080
       
       # Calculator settings
       MAX_PRECISION = 10
       SCIENTIFIC_ENABLED = True
       HISTORY_ENABLED = True
       MAX_HISTORY_ITEMS = 100
       API_ENABLED = True
       
       # API settings
       API_VERSION = '3.0'
       RATE_LIMIT = 1000  # requests per hour
   ```

5. **Complete the merge:**
   ```bash
   git add config.py
   git commit -m "Merge configuration system: combine class-based and simple config approaches"
   ```

### Step 7: Merge Strategies and Best Practices

1. **Practice different merge strategies:**
   ```bash
   # Create a simple feature to test strategies
   git checkout -b feature/error-handling
   
   # Add error handling improvements
   # (Add try-catch blocks, validation, etc.)
   
   git add .
   git commit -m "Improve error handling throughout application"
   
   git checkout main
   ```

2. **Try merge with --no-ff (no fast-forward):**
   ```bash
   git merge --no-ff feature/error-handling
   # Forces creation of merge commit even if fast-forward is possible
   ```

3. **Practice squash merging:**
   ```bash
   git checkout -b feature/documentation
   
   # Make several small commits
   echo "# Calculator Documentation" > README.md
   git add README.md
   git commit -m "Add basic README"
   
   echo "## Installation" >> README.md
   git add README.md
   git commit -m "Add installation section"
   
   echo "## Usage" >> README.md
   git add README.md
   git commit -m "Add usage section"
   
   git checkout main
   git merge --squash feature/documentation
   # Combines all commits into staging area
   
   git commit -m "Add comprehensive documentation with installation and usage guides"
   
   git branch -d feature/documentation
   ```

## Verification Steps

1. **Test merged functionality:**
   ```bash
   python app.py
   # Should have all features: UI improvements, scientific operations, history
   # Test each feature to ensure nothing broke during merging
   ```

2. **Verify merge history:**
   ```bash
   git log --oneline --graph --all
   # Should show clean merge history with resolved conflicts
   ```

3. **Check file integrity:**
   ```bash
   git status
   # Should be clean with no conflicts
   
   python -m py_compile app.py
   # Should compile without syntax errors
   ```

## Expected Results

After completing this exercise, you should have:

- ✅ Experience with fast-forward merges
- ✅ Understanding of three-way merges
- ✅ Ability to resolve merge conflicts manually
- ✅ Knowledge of different merge strategies (--no-ff, --squash)
- ✅ Integrated web calculator with multiple features
- ✅ Clean merge history showing integration points

## Common Issues and Solutions

### Issue: Merge conflicts seem overwhelming
**Solution**: Take conflicts one section at a time, understand what each side is trying to do

### Issue: Accidentally committed with conflict markers
**Solution**: Use `git reset --soft HEAD~1` to undo commit and fix conflicts

### Issue: Lost track of what files are conflicted
**Solution**: Use `git status` to see all conflicted files, resolve each one

### Issue: Merge result doesn't work
**Solution**: Test thoroughly after resolving conflicts, make additional fixes if needed

## Merge Commands Summary

| Command | Purpose |
|---------|---------|
| `git merge <branch>` | Merge branch into current branch |
| `git merge --no-ff <branch>` | Force merge commit creation |
| `git merge --squash <branch>` | Combine all commits into one |
| `git merge --abort` | Cancel merge in progress |
| `git status` | Check merge conflict status |
| `git diff` | See conflict details |

## Conflict Resolution Process

1. **Identify conflicted files** with `git status`
2. **Open each file** and locate conflict markers
3. **Understand both changes** and their intent
4. **Edit files** to combine or choose changes
5. **Remove all conflict markers** (`<<<<<<<`, `=======`, `>>>>>>>`)
6. **Test the resolution** to ensure it works
7. **Stage resolved files** with `git add`
8. **Complete merge** with `git commit`

## Extension Challenges

1. **Complex Conflicts**: Create conflicts in multiple files simultaneously
2. **Binary File Conflicts**: Practice handling conflicts in non-text files
3. **Merge Tools**: Try external merge tools like `vimdiff` or `meld`
4. **Merge Strategies**: Research and try other merge strategies

## Assessment Checklist

- [ ] Can perform fast-forward merges successfully
- [ ] Understands when three-way merges occur
- [ ] Can identify and resolve merge conflicts
- [ ] Knows different merge strategies and when to use them
- [ ] Can maintain working code through complex merges
- [ ] Understands merge commit history and graph visualization
- [ ] Can clean up branches after successful merges
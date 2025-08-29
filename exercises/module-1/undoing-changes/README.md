# Exercise 1.4: Undoing Changes

**Objective**: Learn safe ways to undo changes at different stages of the Git workflow.

**Estimated Time**: 45 minutes

**Prerequisites**: 
- Completed Exercises 1.1, 1.2, and 1.3
- Understanding of Git's three-stage workflow

## Learning Goals

By completing this exercise, you will:
- Understand different types of "undo" operations in Git
- Practice safe change reversal techniques
- Learn when to use `checkout`, `reset`, and `revert`
- Experience recovery from common mistakes with Python code

## Step-by-Step Instructions

### Step 1: Set Up Practice Environment

1. **Create a new project for safe experimentation:**
   ```bash
   mkdir data-processor
   cd data-processor
   git init
   ```

2. **Create initial data processing script:**
   ```python
   # data_processor.py
   """
   Data Processing Utility - Exercise 1.4
   Demonstrates Git undo operations safely.
   """
   
   def process_numbers(numbers):
       """Process a list of numbers."""
       return [x * 2 for x in numbers]
   
   def calculate_average(numbers):
       """Calculate average of numbers."""
       if not numbers:
           return 0
       return sum(numbers) / len(numbers)
   
   def main():
       """Main function."""
       data = [1, 2, 3, 4, 5]
       processed = process_numbers(data)
       average = calculate_average(processed)
       
       print("Data Processor v1.0")
       print(f"Original: {data}")
       print(f"Processed: {processed}")
       print(f"Average: {average}")
   
   if __name__ == "__main__":
       main()
   ```

3. **Initial commit:**
   ```bash
   git add data_processor.py
   git commit -m "Initial data processor with basic functions"
   ```

4. **Add configuration file:**
   ```python
   # config.py
   """
   Configuration for data processor.
   """
   
   # Processing settings
   MULTIPLIER = 2
   ENABLE_LOGGING = True
   OUTPUT_FORMAT = "standard"
   
   # Data validation
   MAX_INPUT_SIZE = 1000
   ALLOW_NEGATIVE = True
   ```

5. **Commit configuration:**
   ```bash
   git add config.py
   git commit -m "Add configuration system"
   ```

### Step 2: Practice Undoing Working Directory Changes

1. **Make some changes you'll want to undo:**
   ```python
   # Modify data_processor.py with "bad" changes
   """
   Data Processing Utility - Exercise 1.4
   Demonstrates Git undo operations safely.
   """
   
   def process_numbers(numbers):
       """Process a list of numbers."""
       # This change breaks the function!
       return [x * 2 * 999 for x in numbers]  # Wrong!
   
   def calculate_average(numbers):
       """Calculate average of numbers."""
       if not numbers:
           return 0
       # Another bad change
       return sum(numbers) / len(numbers) / 100  # Wrong!
   
   def main():
       """Main function."""
       data = [1, 2, 3, 4, 5]
       processed = process_numbers(data)
       average = calculate_average(processed)
       
       print("Data Processor v1.0 - BROKEN VERSION")  # Bad change
       print(f"Original: {data}")
       print(f"Processed: {processed}")
       print(f"Average: {average}")
   
   if __name__ == "__main__":
       main()
   ```

2. **Check what changed:**
   ```bash
   git status
   # Shows data_processor.py as modified
   
   git diff
   # Shows all the bad changes
   ```

3. **Test the broken code:**
   ```bash
   python data_processor.py
   # Should show obviously wrong results
   ```

4. **Undo the working directory changes:**
   ```bash
   git checkout -- data_processor.py
   # Restores file to last committed state
   
   git status
   # Should show clean working directory
   ```

5. **Verify the fix:**
   ```bash
   python data_processor.py
   # Should work correctly again
   ```

### Step 3: Practice Undoing Staged Changes

1. **Make changes and stage them accidentally:**
   ```python
   # Add a new function to data_processor.py
   def buggy_function():
       """This function has bugs and shouldn't be committed yet."""
       result = 10 / 0  # Division by zero!
       return result
   
   # Add this line to main():
   # buggy_function()  # Don't actually add this line yet
   ```

2. **Stage the changes:**
   ```bash
   git add data_processor.py
   git status
   # Shows changes staged for commit
   ```

3. **Realize you don't want to commit this yet - unstage:**
   ```bash
   git reset HEAD data_processor.py
   # Unstages the file but keeps changes in working directory
   
   git status
   # File should now show as modified (not staged)
   ```

4. **Now decide to discard the changes entirely:**
   ```bash
   git checkout -- data_processor.py
   git status
   # Should be clean
   ```

### Step 4: Practice Undoing Commits

1. **Make a commit you'll want to undo:**
   ```python
   # Add a poorly written function to data_processor.py
   def bad_sorting_function(numbers):
       """Sort numbers using inefficient bubble sort."""
       # This is intentionally bad code for demonstration
       n = len(numbers)
       for i in range(n):
           for j in range(0, n - i - 1):
               if numbers[j] > numbers[j + 1]:
                   numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]
       return numbers  # Modifies original list - bad practice!
   ```

2. **Commit the bad code:**
   ```bash
   git add data_processor.py
   git commit -m "Add bubble sort function (this commit will be undone)"
   ```

3. **Method 1: Soft reset (keeps changes in working directory):**
   ```bash
   git reset --soft HEAD~1
   # Undoes commit but keeps changes staged
   
   git status
   # Changes should be staged for commit
   ```

4. **Unstage and modify the function to be better:**
   ```bash
   git reset HEAD data_processor.py
   
   # Now fix the function properly
   # Replace the bad function with this better version:
   ```

   ```python
   def sort_numbers(numbers):
       """Sort numbers efficiently without modifying original."""
       return sorted(numbers)  # Much better!
   ```

5. **Commit the improved version:**
   ```bash
   git add data_processor.py
   git commit -m "Add efficient sorting function using built-in sorted()"
   ```

### Step 5: Practice Reverting Commits

1. **Create a commit that breaks existing functionality:**
   ```python
   # Modify the main() function to break it
   def main():
       """Main function."""
       data = [1, 2, 3, 4, 5]
       processed = process_numbers(data)
       average = calculate_average(processed)
       sorted_data = sort_numbers(data)
       
       print("Data Processor v2.0")
       print(f"Original: {data}")
       print(f"Processed: {processed}")
       print(f"Average: {average}")
       print(f"Sorted: {sorted_data}")
       
       # This line will break everything:
       broken_result = 10 / 0  # Intentional error!
       print(f"This won't print: {broken_result}")
   ```

2. **Commit the breaking change:**
   ```bash
   git add data_processor.py
   git commit -m "Add division by zero - this breaks the program"
   ```

3. **Test that it's broken:**
   ```bash
   python data_processor.py
   # Should crash with ZeroDivisionError
   ```

4. **Use revert to safely undo the breaking commit:**
   ```bash
   git revert HEAD
   # Opens editor for revert commit message
   # Save and close to complete the revert
   ```

5. **Verify the fix:**
   ```bash
   python data_processor.py
   # Should work again
   
   git log --oneline
   # Should show both the breaking commit AND the revert commit
   ```

### Step 6: Advanced Undo Scenarios

1. **Create multiple commits to practice advanced undoing:**
   ```python
   # First, add logging functionality
   import logging
   
   def setup_logging():
       """Set up logging configuration."""
       logging.basicConfig(
           level=logging.INFO,
           format='%(asctime)s - %(levelname)s - %(message)s'
       )
   
   # Update main() to use logging
   def main():
       """Main function."""
       setup_logging()
       logging.info("Starting data processor")
       
       data = [1, 2, 3, 4, 5]
       processed = process_numbers(data)
       average = calculate_average(processed)
       sorted_data = sort_numbers(data)
       
       print("Data Processor v2.1")
       print(f"Original: {data}")
       print(f"Processed: {processed}")
       print(f"Average: {average}")
       print(f"Sorted: {sorted_data}")
       
       logging.info("Data processing completed")
   ```

2. **Commit logging:**
   ```bash
   git add data_processor.py
   git commit -m "Add logging functionality"
   ```

3. **Add error handling:**
   ```python
   # Add error handling to functions
   def process_numbers(numbers):
       """Process a list of numbers."""
       try:
           return [x * 2 for x in numbers]
       except TypeError:
           logging.error("Invalid input for process_numbers")
           return []
   
   def calculate_average(numbers):
       """Calculate average of numbers."""
       try:
           if not numbers:
               return 0
           return sum(numbers) / len(numbers)
       except (TypeError, ZeroDivisionError):
           logging.error("Error calculating average")
           return 0
   ```

4. **Commit error handling:**
   ```bash
   git add data_processor.py
   git commit -m "Add error handling to core functions"
   ```

5. **Now practice selective undoing:**
   ```bash
   # View recent commits
   git log --oneline -5
   
   # Reset to before error handling but keep logging
   git reset --hard HEAD~1
   # This removes the error handling commit entirely
   
   git log --oneline -3
   # Should show logging commit is still there
   ```

### Step 7: Recovery Practice

1. **Simulate accidentally deleting a file:**
   ```bash
   rm config.py
   git status
   # Shows config.py as deleted
   ```

2. **Recover the deleted file:**
   ```bash
   git checkout -- config.py
   # Restores file from last commit
   
   ls
   # config.py should be back
   ```

3. **Practice with staged deletions:**
   ```bash
   git rm config.py
   git status
   # Shows deletion staged for commit
   
   git reset HEAD config.py
   # Unstages the deletion
   
   git checkout -- config.py
   # Restores the file
   ```

## Verification Steps

1. **Check your current state:**
   ```bash
   python data_processor.py
   # Should run without errors and show logging
   ```

2. **Verify commit history:**
   ```bash
   git log --oneline
   # Should show a clean history with your undo operations
   ```

3. **Check all files are present:**
   ```bash
   ls
   # Should show data_processor.py and config.py
   ```

## Expected Results

After completing this exercise, you should have:

- ✅ Understanding of working directory, staging, and commit undo operations
- ✅ Experience with `git checkout --`, `git reset`, and `git revert`
- ✅ Knowledge of when to use each undo method
- ✅ Ability to recover from common mistakes
- ✅ Working data processor with clean commit history

## Common Issues and Solutions

### Issue: Accidentally used git reset --hard
**Solution**: Check `git reflog` to find the lost commit and recover it

### Issue: Can't remember what changes were made
**Solution**: Use `git diff` and `git status` before undoing

### Issue: Confused about which undo command to use
**Solution**: 
- Working directory changes: `git checkout --`
- Staged changes: `git reset HEAD`
- Committed changes: `git revert` (safe) or `git reset` (destructive)

## Undo Commands Summary

| Situation | Command | Effect |
|-----------|---------|--------|
| Discard working changes | `git checkout -- <file>` | Restores file from last commit |
| Unstage changes | `git reset HEAD <file>` | Removes from staging area |
| Undo last commit (soft) | `git reset --soft HEAD~1` | Keeps changes staged |
| Undo last commit (mixed) | `git reset HEAD~1` | Keeps changes unstaged |
| Undo last commit (hard) | `git reset --hard HEAD~1` | Discards changes entirely |
| Safely undo commit | `git revert HEAD` | Creates new commit that undoes |

## Extension Challenges

1. **Interactive Reset**: Practice `git reset -p` for partial undoing
2. **Reflog Recovery**: Use `git reflog` to recover "lost" commits
3. **Selective Revert**: Revert only specific files from a commit
4. **Time Travel**: Use `git checkout <commit>` to visit old states

## Assessment Checklist

- [ ] Can undo working directory changes safely
- [ ] Knows how to unstage changes
- [ ] Understands different types of reset operations
- [ ] Can use revert for safe commit undoing
- [ ] Knows when to use each undo method
- [ ] Can recover deleted files
- [ ] Has clean, working codebase after all operations
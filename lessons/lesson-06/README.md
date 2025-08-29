# Lesson 6: Merging and Resolving Conflicts

## Learning Objectives
By the end of this lesson, you will:
- Understand different types of merges in Git
- Perform fast-forward and three-way merges
- Identify and resolve merge conflicts
- Use merge tools and strategies effectively
- Maintain clean project history through proper merging

## Prerequisites
- Completed Lessons 1-5
- Understanding of branches and commits
- Multiple branches in your practice repository

## Understanding Git Merges

**Merging** is the process of combining changes from different branches. When you merge, Git takes the changes from one branch and integrates them into another.

### Why Merge?
- Integrate completed features into main codebase
- Combine work from different developers
- Bring experimental changes into production
- Synchronize parallel development efforts

## Types of Merges

### 1. Fast-Forward Merge
When the target branch hasn't changed since the source branch was created:

```
Before:
main:    A ← B ← C
              ↑
           feature: D ← E

After:
main:    A ← B ← C ← D ← E
```

Git simply moves the branch pointer forward.

### 2. Three-Way Merge
When both branches have new commits:

```
Before:
main:    A ← B ← C ← F
              ↑
           feature: D ← E

After:
main:    A ← B ← C ← F ← M
              ↑        ↗
           feature: D ← E
```

Git creates a new merge commit (M) that combines both branches.

### 3. Squash Merge
Combines all commits from feature branch into a single commit:

```
Before:
main:    A ← B ← C
              ↑
           feature: D ← E ← F

After:
main:    A ← B ← C ← S (contains changes from D, E, F)
```

## Basic Merge Commands

### Performing Merges
```bash
git checkout main              # Switch to target branch
git merge feature-branch       # Merge feature-branch into main
git merge --no-ff feature-branch  # Force merge commit (no fast-forward)
git merge --squash feature-branch # Squash merge
```

### Merge Status and Cleanup
```bash
git status                     # Check merge status
git merge --abort              # Cancel merge in progress
git branch -d feature-branch   # Delete merged branch
```

## Practical Exercise 1: Simple Merges

### Exercise 1.1: Fast-Forward Merge
Starting with your repository from Lesson 5:

1. **Ensure you're on main branch:**
   ```bash
   cd personal-website
   git checkout main
   git status
   ```

2. **Merge the mobile navigation fix:**
   ```bash
   git merge bugfix-navbar-mobile
   ```
   
   This should be a fast-forward merge since main hasn't changed.

3. **Verify the merge:**
   ```bash
   git log --oneline
   tail -n 15 styles.css  # Mobile styles should be present
   ```

4. **Clean up:**
   ```bash
   git branch -d bugfix-navbar-mobile
   git branch  # Should no longer list the bugfix branch
   ```

### Exercise 1.2: Three-Way Merge Setup
1. **Create conflicting changes on main:**
   ```bash
   git checkout main
   
   # Add footer to main index.html
   sed -i.bak 's|</body>|    <footer>\n        <p>&copy; 2024 Your Name. All rights reserved.</p>\n    </footer>\n</body>|' index.html
   
   git add index.html
   git commit -m "Add copyright footer to main page"
   ```

2. **Switch to feature branch and make different changes:**
   ```bash
   git checkout feature-blog
   
   # Add different footer to the blog page
   sed -i.bak 's|</body>|    <footer>\n        <p>Blog powered by passion for learning</p>\n    </footer>\n</body>|' blog/index.html
   
   # Also modify main index.html differently
   sed -i.bak 's|<p>Welcome to my personal website!</p>|<p>Welcome to my personal website! This site showcases my journey learning web development.</p>|' index.html
   
   git add .
   git commit -m "Update blog footer and improve main page description"
   ```

3. **Attempt to merge:**
   ```bash
   git checkout main
   git merge feature-blog
   ```

You'll likely encounter a merge conflict!

## Understanding Merge Conflicts

A **merge conflict** occurs when Git can't automatically combine changes because:
- Same line(s) were modified differently in both branches
- One branch modified a file while another deleted it
- Both branches added files with the same name but different content

### Conflict Markers
When conflicts occur, Git adds markers to affected files:

```html
<<<<<<< HEAD (main branch)
    <p>Welcome to my personal website!</p>
=======
    <p>Welcome to my personal website! This site showcases my journey learning web development.</p>
>>>>>>> feature-blog
```

**Conflict markers explained:**
- `<<<<<<< HEAD`: Start of current branch's version
- `=======`: Separator between versions
- `>>>>>>> branch-name`: End of merging branch's version

## Resolving Merge Conflicts

### Manual Resolution Process
1. **Identify conflicted files:**
   ```bash
   git status  # Shows files with conflicts
   ```

2. **Edit conflicted files:**
   - Remove conflict markers (`<<<<<<<`, `=======`, `>>>>>>>`)
   - Choose which changes to keep
   - Combine changes if both are needed
   - Test that the result works

3. **Stage resolved files:**
   ```bash
   git add conflicted-file.txt
   ```

4. **Complete the merge:**
   ```bash
   git commit  # Git provides a default merge message
   ```

### Practical Exercise 2: Resolving Conflicts

### Exercise 2.1: Manual Conflict Resolution
1. **From the conflict created above, examine the conflicted file:**
   ```bash
   git status
   cat index.html  # Look for conflict markers
   ```

2. **Resolve the conflict manually:**
   Open `index.html` in your text editor and find the conflict. It might look like:
   ```html
   <<<<<<< HEAD
           <p>Welcome to my personal website!</p>
   =======
           <p>Welcome to my personal website! This site showcases my journey learning web development.</p>
   >>>>>>> feature-blog
   ```

3. **Choose the better version (or combine them):**
   ```html
   <p>Welcome to my personal website! This site showcases my journey learning web development.</p>
   ```

4. **Remove all conflict markers and save the file.**

5. **Stage and complete the merge:**
   ```bash
   git add index.html
   git status  # Should show "All conflicts fixed but you are still merging"
   git commit  # Accept default merge message or write your own
   ```

6. **Verify the merge:**
   ```bash
   git log --oneline --graph
   ```

### Exercise 2.2: Creating and Resolving More Complex Conflicts
1. **Create another feature branch:**
   ```bash
   git checkout -b feature-enhanced-styling
   
   # Modify CSS significantly
   cat >> styles.css << 'EOF'
   
   /* Enhanced styling */
   body {
       background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
       color: white;
   }
   
   header {
       background: rgba(0, 0, 0, 0.3);
       backdrop-filter: blur(10px);
   }
   
   .project {
       background: rgba(255, 255, 255, 0.1);
       border: 1px solid rgba(255, 255, 255, 0.2);
   }
   EOF
   
   git add styles.css
   git commit -m "Add modern gradient background and glass morphism effects"
   ```

2. **Switch to main and make conflicting CSS changes:**
   ```bash
   git checkout main
   
   # Add different styling
   cat >> styles.css << 'EOF'
   
   /* Professional styling */
   body {
       background-color: #f8f9fa;
       border-top: 5px solid #007bff;
   }
   
   header {
       box-shadow: 0 2px 4px rgba(0,0,0,0.1);
   }
   
   .project {
       box-shadow: 0 4px 6px rgba(0,0,0,0.1);
       transition: transform 0.2s;
   }
   
   .project:hover {
       transform: translateY(-2px);
   }
   EOF
   
   git add styles.css
   git commit -m "Add professional styling with subtle shadows and animations"
   ```

3. **Merge and resolve conflicts:**
   ```bash
   git merge feature-enhanced-styling
   # This will create conflicts in styles.css
   
   git status
   # Edit styles.css to resolve conflicts
   # You might choose to combine both approaches or pick one
   
   git add styles.css
   git commit -m "Merge enhanced styling with professional theme"
   ```

## Advanced Merge Strategies

### Merge Tools
Git can use external tools to help resolve conflicts:

```bash
git config --global merge.tool vimdiff    # Use vim for conflicts
git config --global merge.tool vscode     # Use VS Code
git mergetool                              # Launch configured tool
```

### Popular merge tools:
- **VS Code**: Built-in merge conflict resolution
- **Meld**: Visual diff and merge tool
- **KDiff3**: Three-way merge tool
- **P4Merge**: Professional merge tool

### Merge Strategies
```bash
git merge -X ours branch-name      # Prefer current branch for conflicts
git merge -X theirs branch-name    # Prefer incoming branch for conflicts
git merge --strategy=recursive     # Default strategy
git merge --strategy=resolve       # Alternative strategy
```

## Best Practices for Merging

### Before Merging ✅
- **Ensure working directory is clean**
- **Update both branches** if working with remotes
- **Run tests** on the feature branch
- **Review changes** with `git diff`
- **Plan conflict resolution** strategy

### During Conflicts ✅
- **Understand both changes** before resolving
- **Test the resolution** works correctly
- **Remove all conflict markers**
- **Commit with descriptive message**

### After Merging ✅
- **Test the merged result**
- **Delete feature branches** that are no longer needed
- **Update documentation** if necessary
- **Push changes** to remote (covered in later lessons)

## Practical Exercise 3: Advanced Merge Scenarios

### Exercise 3.1: Merge Strategy Practice
1. **Create a test scenario:**
   ```bash
   # Create test branch with simple change
   git checkout -b test-merge-strategy
   echo "# Test file" > test.txt
   git add test.txt
   git commit -m "Add test file"
   
   # Go back to main and create conflicting change
   git checkout main
   echo "# Main file" > test.txt
   git add test.txt
   git commit -m "Add main version of test file"
   ```

2. **Try different merge strategies:**
   ```bash
   # Try merge with "ours" strategy
   git merge -X ours test-merge-strategy
   cat test.txt  # Should show "# Main file"
   
   # Reset to try "theirs" strategy
   git reset --hard HEAD~1
   git merge -X theirs test-merge-strategy
   cat test.txt  # Should show "# Test file"
   ```

3. **Clean up:**
   ```bash
   git branch -d test-merge-strategy
   rm test.txt
   git add test.txt
   git commit -m "Remove test file"
   ```

### Exercise 3.2: Handling File Deletion Conflicts
1. **Create a branch that deletes a file:**
   ```bash
   git checkout -b remove-old-file
   rm -f contact.html  # If it exists from previous exercises
   echo "Removed outdated contact page" > CHANGELOG.md
   git add .
   git commit -m "Remove outdated contact page and add changelog"
   ```

2. **Modify the same file on main:**
   ```bash
   git checkout main
   # If contact.html doesn't exist, create it first
   if [ ! -f contact.html ]; then
       echo "<h1>Contact Page</h1>" > contact.html
   fi
   echo "<p>Updated contact information</p>" >> contact.html
   git add contact.html
   git commit -m "Update contact page with new information"
   ```

3. **Merge and resolve:**
   ```bash
   git merge remove-old-file
   # Resolve the conflict (decide whether to keep or delete the file)
   git status
   # If you decide to keep the deletion:
   git rm contact.html
   git commit -m "Complete merge: remove contact page as planned"
   ```

## Troubleshooting Merges

### Common Problems

**Problem: "Automatic merge failed; fix conflicts and then commit the result"**
- **Solution**: This is normal. Follow the conflict resolution process.

**Problem: Accidentally committed with conflict markers**
- **Solution**: 
```bash
git reset --soft HEAD~1  # Undo commit, keep changes staged
# Fix the conflict markers
git add fixed-file.txt
git commit -m "Properly resolve merge conflict"
```

**Problem: Want to cancel a merge in progress**
- **Solution**:
```bash
git merge --abort  # Returns to state before merge attempt
```

**Problem: Merged wrong branch**
- **Solution**:
```bash
git reset --hard HEAD~1  # Undo last commit (dangerous!)
# or
git revert -m 1 HEAD     # Safer: create commit that undoes merge
```

## Merge vs. Rebase (Preview)

While we'll cover rebasing in advanced lessons, here's the difference:

**Merge:**
- Preserves branch history
- Creates merge commits
- Shows when features were integrated
- Better for shared/public branches

**Rebase:**
- Linear history
- No merge commits
- Cleaner log
- Better for private/local branches

## Assignment: Merge Workflow Mastery

Complete this comprehensive merge exercise:

1. **Create a realistic development scenario:**
   - Feature branch: User authentication
   - Feature branch: Dark mode toggle
   - Bugfix branch: Mobile responsive issues
   - Hotfix branch: Security update

2. **Create intentional conflicts** between branches

3. **Practice different merge strategies:**
   - Fast-forward merge for simple changes
   - Three-way merge for complex integration
   - Conflict resolution for competing changes

4. **Document your process** and decision-making

5. **Create a merge checklist** for future reference

## Knowledge Check

Before moving to Lesson 7, ensure you can:

1. ✅ Explain different types of merges
2. ✅ Perform fast-forward and three-way merges
3. ✅ Identify and read conflict markers
4. ✅ Resolve merge conflicts manually
5. ✅ Use merge strategies effectively
6. ✅ Clean up branches after merging
7. ✅ Troubleshoot common merge problems

## Next Steps

In Lesson 7, you'll learn:
- Advanced branching strategies and workflows
- Git Flow and GitHub Flow
- Release management with branches
- Team collaboration patterns

**Merge Commands Summary:**

| Command | Purpose |
|---------|---------|
| `git merge branch-name` | Merge branch into current branch |
| `git merge --no-ff` | Force merge commit |
| `git merge --squash` | Squash all commits into one |
| `git merge --abort` | Cancel merge in progress |
| `git status` | Check merge conflict status |
| `git mergetool` | Launch merge conflict tool |
| `git branch -d name` | Delete merged branch |

Merging is a critical skill for collaborative development. Master conflict resolution, and you'll be able to integrate code changes confidently in any team environment!
# Lesson 4: Tracking Changes and History

## Learning Objectives
By the end of this lesson, you will:
- Navigate through your project's history effectively
- Compare different versions of files
- Understand how to revert changes safely
- Use Git to investigate when and why changes were made
- Master time travel with Git commands

## Prerequisites
- Completed Lessons 1-3
- A Git repository with several commits
- Understanding of basic Git workflow

## Understanding Git History

Every Git repository maintains a complete history of changes. This history is like a timeline where each commit represents a snapshot of your project at a specific moment.

### The Commit Graph
Git stores history as a directed acyclic graph (DAG) where:
- Each commit points to its parent(s)
- Multiple commits can point to the same parent (branches)
- Each commit has a unique SHA-1 hash identifier

```
A ← B ← C ← D ← E
                ↑
              HEAD (current position)
```

## Viewing Project History

### git log Variations

**Basic log:**
```bash
git log                 # Full commit details
git log --oneline      # Compact one-line format
git log -n 5           # Show last 5 commits
git log --graph        # Visual branch representation
git log --all          # Show all branches
```

**Detailed information:**
```bash
git log --stat         # Show files changed and line counts
git log --patch        # Show actual changes (diff)
git log --name-only    # Show only names of changed files
git log --name-status  # Show names and status of changed files
```

**Filtering logs:**
```bash
git log --since="2 weeks ago"     # Commits from last 2 weeks
git log --until="2023-12-01"      # Commits until specific date
git log --author="John Doe"       # Commits by specific author
git log --grep="bug fix"          # Commits matching message pattern
git log -- filename.txt           # Commits affecting specific file
```

**Advanced formatting:**
```bash
git log --pretty=format:"%h %an %ar %s"
# %h = short hash, %an = author name, %ar = relative date, %s = subject
```

## Comparing Changes

### git diff Command

**Compare working directory with staging area:**
```bash
git diff                    # Unstaged changes
git diff --staged          # Staged changes
git diff HEAD              # All changes since last commit
```

**Compare commits:**
```bash
git diff HEAD~1            # Compare with previous commit
git diff HEAD~2 HEAD~1     # Compare two specific commits
git diff commit1 commit2   # Compare any two commits
git diff branch1 branch2   # Compare branches
```

**Compare specific files:**
```bash
git diff filename.txt           # Changes in specific file
git diff HEAD~1 -- filename.txt # File changes since previous commit
```

### Understanding Diff Output

```diff
diff --git a/index.html b/index.html
index 1234567..abcdefg 100644
--- a/index.html
+++ b/index.html
@@ -10,7 +10,8 @@
 <body>
     <h1>Welcome</h1>
-    <p>Old content</p>
+    <p>New content</p>
+    <p>Additional line</p>
 </body>
```

**Reading diff notation:**
- `---` indicates the original file
- `+++` indicates the modified file
- `@@ -10,7 +10,8 @@` shows line ranges
- `-` indicates deleted lines
- `+` indicates added lines
- Lines without prefix are unchanged context

## Practical Exercise 1: Exploring History

### Exercise 1.1: Creating History to Explore
Starting with your repository from Lesson 3, let's create more history:

1. **Add more content to your website:**
   ```bash
   cd personal-website  # or your project from Lesson 3
   
   # Add a new section to index.html
   cat >> index.html << 'EOF'
   
       <section id="skills">
           <h2>Skills</h2>
           <ul>
               <li>HTML & CSS</li>
               <li>JavaScript</li>
               <li>Git & Version Control</li>
           </ul>
       </section>
   EOF
   
   git add index.html
   git commit -m "Add skills section to website"
   ```

2. **Create a new JavaScript file:**
   ```bash
   cat > script.js << 'EOF'
   // Simple JavaScript for the portfolio website
   
   document.addEventListener('DOMContentLoaded', function() {
       console.log('Portfolio website loaded');
       
       // Add smooth scrolling for navigation links
       const links = document.querySelectorAll('nav a[href^="#"]');
       links.forEach(link => {
           link.addEventListener('click', function(e) {
               e.preventDefault();
               const target = document.querySelector(this.getAttribute('href'));
               if (target) {
                   target.scrollIntoView({ behavior: 'smooth' });
               }
           });
       });
   });
   EOF
   
   git add script.js
   git commit -m "Add JavaScript for smooth scrolling navigation"
   ```

3. **Update HTML to include JavaScript:**
   ```bash
   # Add script tag before closing body tag
   sed -i.bak 's|</body>|    <script src="script.js"></script>\n</body>|' index.html
   
   git add index.html
   git commit -m "Link JavaScript file in HTML"
   ```

4. **Update CSS with new styles:**
   ```bash
   cat >> styles.css << 'EOF'
   
   /* Skills section styling */
   #skills ul {
       list-style-type: disc;
       margin-left: 2rem;
   }
   
   #skills li {
       margin-bottom: 0.5rem;
   }
   
   /* Smooth scrolling enhancement */
   html {
       scroll-behavior: smooth;
   }
   EOF
   
   git add styles.css
   git commit -m "Add CSS styling for skills section and smooth scrolling"
   ```

### Exercise 1.2: Exploring the History
1. **View your commit history:**
   ```bash
   git log --oneline
   git log --graph --oneline --all
   git log --stat
   ```

2. **Examine specific commits:**
   ```bash
   # Get the hash of your second-to-last commit
   git log --oneline -n 5
   
   # View details of a specific commit (replace HASH with actual hash)
   git show HASH
   git show HEAD~1    # Show previous commit
   git show HEAD~2    # Show commit before that
   ```

3. **View file-specific history:**
   ```bash
   git log --oneline -- index.html
   git log --patch -- styles.css
   ```

## Working with File Changes

### Viewing Changes Over Time

**See what changed in a file:**
```bash
git log --patch -- filename.txt     # All changes to file over time
git show HEAD~1:filename.txt        # View file as it was 1 commit ago
git diff HEAD~3..HEAD -- filename.txt # Changes in file over last 3 commits
```

**Find when a line was changed:**
```bash
git blame filename.txt               # See who changed each line and when
git blame -L 10,20 filename.txt      # Blame specific line range
```

### Practical Exercise 2: Investigating Changes

### Exercise 2.1: Using git diff
1. **Make some changes without committing:**
   ```bash
   echo "    <footer><p>&copy; 2024 Your Name</p></footer>" >> index.html
   echo "/* Footer styling */" >> styles.css
   echo "footer { text-align: center; margin-top: 2rem; color: #666; }" >> styles.css
   ```

2. **View different types of diffs:**
   ```bash
   git diff                    # All unstaged changes
   git diff index.html         # Changes to specific file
   git diff --stat             # Summary of changes
   ```

3. **Stage some changes and compare:**
   ```bash
   git add index.html
   git diff                    # Only unstaged changes (CSS)
   git diff --staged           # Only staged changes (HTML)
   git diff HEAD               # All changes compared to last commit
   ```

### Exercise 2.2: Comparing Commits
1. **Compare recent commits:**
   ```bash
   git diff HEAD~1             # Compare with previous commit
   git diff HEAD~2 HEAD~1      # Compare two specific commits
   ```

2. **Compare specific files across commits:**
   ```bash
   git diff HEAD~2 HEAD -- index.html
   git diff HEAD~1..HEAD -- styles.css
   ```

3. **Use different output formats:**
   ```bash
   git diff --name-only HEAD~2 HEAD    # Just show changed files
   git diff --stat HEAD~2 HEAD         # Show change statistics
   ```

## Undoing Changes

Git provides several ways to undo changes depending on what you want to achieve:

### Undoing Working Directory Changes

**Discard changes to a file (dangerous - cannot be undone):**
```bash
git checkout -- filename.txt        # Restore file from last commit
git checkout HEAD -- filename.txt   # Same as above, explicit
git restore filename.txt             # Modern Git command (Git 2.23+)
```

**Discard all working directory changes:**
```bash
git checkout -- .                   # Restore all files
git restore .                       # Modern alternative
```

### Undoing Staged Changes

**Unstage files:**
```bash
git reset HEAD filename.txt          # Unstage specific file
git reset HEAD                       # Unstage all files
git restore --staged filename.txt    # Modern alternative
```

### Undoing Commits

**Undo last commit but keep changes:**
```bash
git reset --soft HEAD~1              # Keep changes staged
git reset --mixed HEAD~1             # Keep changes unstaged (default)
git reset --hard HEAD~1              # Discard changes completely (dangerous)
```

**Create a new commit that undoes previous commit:**
```bash
git revert HEAD                      # Safe way to undo last commit
git revert HEAD~1                    # Undo specific commit
```

### Practical Exercise 3: Safe Undoing

### Exercise 3.1: Undoing Working Directory Changes
1. **Make some changes:**
   ```bash
   echo "This is a mistake" >> README.md
   echo "Another error" > temp.txt
   ```

2. **View and undo changes:**
   ```bash
   git status
   git diff README.md
   
   # Undo changes to README.md
   git checkout -- README.md
   # or git restore README.md
   
   # Remove untracked file
   rm temp.txt
   
   git status  # Should be clean
   ```

### Exercise 3.2: Undoing Staged Changes
1. **Stage your footer changes from earlier:**
   ```bash
   git add styles.css
   git status
   ```

2. **Unstage the changes:**
   ```bash
   git reset HEAD styles.css
   # or git restore --staged styles.css
   
   git status  # Changes should be unstaged but still present
   ```

3. **Complete the commit properly:**
   ```bash
   git add .
   git commit -m "Add footer to website with styling"
   ```

### Exercise 3.3: Safe Commit Undoing
1. **Make a commit you want to undo:**
   ```bash
   echo "This commit will be reverted" > mistake.txt
   git add mistake.txt
   git commit -m "Add file that we'll revert"
   ```

2. **Safely undo with revert:**
   ```bash
   git revert HEAD
   # This opens an editor for the revert commit message
   # Save and close to complete the revert
   
   git log --oneline  # You should see both the original and revert commits
   ls                 # mistake.txt should be gone
   ```

## Advanced History Navigation

### Relative References
Git provides several ways to reference commits:

```bash
HEAD        # Current commit
HEAD~1      # Previous commit (parent)
HEAD~2      # Two commits ago
HEAD^^      # Same as HEAD~2
HEAD^2      # Second parent (in merge commits)
```

### Finding Specific Changes

**Find when a bug was introduced:**
```bash
git bisect start         # Start binary search
git bisect bad           # Mark current commit as bad
git bisect good HEAD~10  # Mark a known good commit
# Git will checkout commits for you to test
git bisect good          # If current commit is good
git bisect bad           # If current commit is bad
git bisect reset         # Return to original HEAD
```

**Search for specific content:**
```bash
git log -S "function name"           # Find commits that added/removed text
git log --grep="bug fix"             # Find commits with message containing text
git log --all --full-history -- file # Find commits that touched deleted file
```

## Best Practices for History Management

### Do's ✅
- **Commit frequently** with logical changes
- **Write descriptive commit messages**
- **Use git revert** instead of git reset for shared repositories
- **Review changes** before committing with git diff
- **Use git blame** to understand code history

### Don'ts ❌
- **Don't use git reset --hard** unless you're sure
- **Don't rewrite history** that's been shared with others
- **Don't make commits too large** or too small
- **Don't commit broken code** to main branch

## Troubleshooting

### Common Issues

**Problem: "detached HEAD state"**
- **Solution**: You're viewing an old commit. Use `git checkout main` to return to the main branch

**Problem: Lost changes after git checkout**
- **Solution**: Changes are gone if not committed. Always commit or stash important changes

**Problem: Can't remember what changed**
- **Solution**: Use `git log --stat` and `git show` to investigate commits

**Problem: Too many commits to review**
- **Solution**: Use `git log --oneline` and filtering options

## Assignment: History Investigation

Use your portfolio website repository to complete these tasks:

1. **Create a detailed commit history** with at least 8 commits
2. **Use git log** to find:
   - When each file was first created
   - Who made the most recent change to each file
   - All commits that modified CSS files
3. **Practice undoing changes** safely:
   - Make and undo working directory changes
   - Stage and unstage files
   - Create and revert a commit
4. **Write a summary** of your project's history using Git commands

## Knowledge Check

Before moving to Lesson 5, ensure you can:

1. ✅ View commit history in various formats
2. ✅ Compare changes between commits
3. ✅ Investigate when and why changes were made
4. ✅ Safely undo changes at different stages
5. ✅ Navigate through project history
6. ✅ Use relative commit references (HEAD~1, etc.)
7. ✅ Find specific changes in history

## Next Steps

In Lesson 5, you'll learn about:
- Creating and working with branches
- Parallel development workflows
- Switching between different lines of development
- Preparing for collaboration

**Useful Git History Commands Summary:**

| Command | Purpose |
|---------|---------|
| `git log` | View commit history |
| `git log --oneline` | Compact history view |
| `git diff` | Compare changes |
| `git show <commit>` | View specific commit |
| `git blame <file>` | See who changed each line |
| `git revert <commit>` | Safely undo a commit |
| `git reset --soft` | Undo commit, keep changes staged |
| `git checkout -- <file>` | Discard working changes |

You now have powerful tools to navigate and understand your project's history! This foundation will be crucial as we move into branching and collaboration in the next lessons.
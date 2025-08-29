# Lesson 3: Your First Repository

## Learning Objectives
By the end of this lesson, you will:
- Create your first Git repository
- Understand the Git repository structure
- Make your first commits
- Navigate between different states of your project
- Use essential Git commands confidently

## Prerequisites
- Completed Lessons 1 and 2
- Git installed and configured
- Comfortable with command line basics

## Understanding Git Repositories

A **repository** (or "repo") is a directory that Git tracks. It contains:
- Your project files
- A hidden `.git` folder with all Git data
- Complete history of all changes
- Configuration specific to this project

### The .git Directory
When you initialize a repository, Git creates a `.git` folder containing:
- **objects/**: Stores all your data (commits, files, etc.)
- **refs/**: Stores branch and tag references
- **HEAD**: Points to the current branch
- **config**: Repository-specific configuration
- **index**: The staging area

## Creating Your First Repository

### Method 1: Initialize a New Repository

1. **Create a project directory:**
   ```bash
   mkdir my-first-repo
   cd my-first-repo
   ```

2. **Initialize Git:**
   ```bash
   git init
   ```

3. **Verify the repository:**
   ```bash
   ls -la  # You should see a .git directory
   git status
   ```

### Method 2: Clone an Existing Repository
```bash
git clone <repository-url>
```
We'll cover cloning in detail when we reach GitHub lessons.

## Essential Git Commands

### git status
Shows the current state of your repository:
```bash
git status
```

**Output meanings:**
- **Untracked files**: New files Git doesn't know about
- **Changes to be committed**: Files in staging area
- **Changes not staged**: Modified files not yet staged

### git add
Stages changes for the next commit:
```bash
git add filename.txt        # Stage a specific file
git add .                   # Stage all changes in current directory
git add *.txt              # Stage all .txt files
git add folder/            # Stage all changes in folder
```

### git commit
Saves staged changes to the repository:
```bash
git commit -m "Your commit message"
git commit                 # Opens editor for multi-line message
git commit -am "message"   # Stage all tracked files and commit
```

### git log
Shows commit history:
```bash
git log                    # Full log
git log --oneline         # Simplified one-line format
git log --graph           # Shows branch structure
git log -n 5              # Shows last 5 commits
```

## The Git Workflow

The basic Git workflow follows this pattern:

```
1. Edit files in working directory
2. Stage changes with git add
3. Commit changes with git commit
4. Repeat
```

### Visual Representation:
```
Working Directory  →  Staging Area  →  Repository
     (edit)            (git add)        (git commit)
```

## Practical Exercise 1: Creating and Managing Your First Repository

### Exercise 1.1: Repository Setup
1. **Create a new project:**
   ```bash
   mkdir portfolio-website
   cd portfolio-website
   git init
   ```

2. **Verify initialization:**
   ```bash
   git status
   ls -la  # Look for .git directory
   ```

3. **Create your first file:**
   ```bash
   echo "# My Portfolio Website" > README.md
   echo "This is my personal portfolio website." >> README.md
   ```

### Exercise 1.2: Making Your First Commit
1. **Check repository status:**
   ```bash
   git status
   ```
   Notice README.md is listed as "untracked"

2. **Stage the file:**
   ```bash
   git add README.md
   git status
   ```
   Now README.md should be "to be committed"

3. **Make your first commit:**
   ```bash
   git commit -m "Add initial README file"
   ```

4. **View your commit:**
   ```bash
   git log
   git log --oneline
   ```

### Exercise 1.3: Multiple Files and Commits
1. **Create an HTML file:**
   ```bash
   cat > index.html << 'EOF'
   <!DOCTYPE html>
   <html>
   <head>
       <title>My Portfolio</title>
   </head>
   <body>
       <h1>Welcome to My Portfolio</h1>
       <p>I'm a developer learning Git!</p>
   </body>
   </html>
   EOF
   ```

2. **Create a CSS file:**
   ```bash
   mkdir css
   cat > css/style.css << 'EOF'
   body {
       font-family: Arial, sans-serif;
       max-width: 800px;
       margin: 0 auto;
       padding: 20px;
   }
   
   h1 {
       color: #333;
       text-align: center;
   }
   EOF
   ```

3. **Check status and stage files:**
   ```bash
   git status
   git add index.html
   git add css/style.css
   git status
   ```

4. **Commit the changes:**
   ```bash
   git commit -m "Add basic HTML structure and CSS styling"
   ```

5. **View your progress:**
   ```bash
   git log --oneline
   ```

## Working with File Changes

### Modifying Existing Files
1. **Edit the HTML file:**
   ```bash
   # Add this line before </body>
   echo "    <p>Last updated: $(date)</p>" >> index.html
   ```

2. **Check what changed:**
   ```bash
   git status
   git diff
   ```

3. **Stage and commit:**
   ```bash
   git add index.html
   git commit -m "Add last updated timestamp"
   ```

### The Staging Area in Detail

The staging area lets you prepare commits carefully:

```bash
# Make multiple changes
echo "## About Me" >> README.md
echo "I love coding and learning new technologies!" >> README.md
echo "    <h2>About Me</h2>" >> index.html

# Check what's changed
git status

# Stage only specific changes
git add README.md

# Check status again
git status

# Commit only staged changes
git commit -m "Update README with About Me section"

# Stage and commit remaining changes
git add index.html
git commit -m "Add About Me section to HTML"
```

## Practical Exercise 2: Working with Git Commands

### Exercise 2.1: Exploring Git Status
1. **Create multiple files:**
   ```bash
   echo "# Projects" > projects.md
   echo "console.log('Hello Git!');" > script.js
   mkdir images
   echo "Placeholder for images" > images/README.md
   ```

2. **Observe status at each step:**
   ```bash
   git status
   git add projects.md
   git status
   git add script.js images/
   git status
   git commit -m "Add projects documentation and JavaScript file"
   git status
   ```

### Exercise 2.2: Understanding Git Diff
1. **Make changes to existing files:**
   ```bash
   echo "## Project 1: Portfolio Website" >> projects.md
   echo "This is my first project using Git." >> projects.md
   ```

2. **View differences:**
   ```bash
   git diff                    # Shows unstaged changes
   git add projects.md
   git diff                    # No output (nothing unstaged)
   git diff --staged          # Shows staged changes
   ```

3. **Commit and check:**
   ```bash
   git commit -m "Add first project to projects list"
   git diff                    # No output (nothing changed)
   ```

### Exercise 2.3: Git Log Exploration
1. **View commit history in different formats:**
   ```bash
   git log
   git log --oneline
   git log --graph --oneline
   git log --stat
   git log --patch
   ```

2. **View specific commit information:**
   ```bash
   git log -1                  # Show last commit
   git log -2 --oneline       # Show last 2 commits, one line each
   ```

## Best Practices for Commits

### Writing Good Commit Messages
**Good commit messages are:**
- Clear and concise
- Written in imperative mood ("Add feature" not "Added feature")
- Descriptive of what changed and why

**Examples:**
```bash
# Good
git commit -m "Add user authentication system"
git commit -m "Fix navigation menu on mobile devices"
git commit -m "Update README with installation instructions"

# Bad
git commit -m "stuff"
git commit -m "fixed it"
git commit -m "changes"
```

### When to Commit
**Commit when you:**
- Complete a logical unit of work
- Fix a bug
- Add a new feature
- Reach a stable state
- Before trying something risky

**Don't commit:**
- Broken code (unless work in progress on a feature branch)
- Uncommitted files mixed with unrelated changes
- Large changes that could be broken into smaller commits

### Commit Frequency
- **Too few commits**: Hard to track progress and find bugs
- **Too many commits**: History becomes cluttered
- **Just right**: Each commit represents a logical change

## Practical Exercise 3: Building a Real Project

### Exercise 3.1: Create a Personal Website
Build a simple personal website using Git workflow:

1. **Plan your commits** (think about logical units):
   - Initial project setup
   - HTML structure
   - CSS styling
   - Content addition
   - Final touches

2. **Create the project:**
   ```bash
   mkdir personal-website
   cd personal-website
   git init
   ```

3. **Initial setup commit:**
   ```bash
   echo "# Personal Website" > README.md
   echo "A simple personal website built while learning Git." >> README.md
   git add README.md
   git commit -m "Initialize project with README"
   ```

4. **HTML structure commit:**
   ```bash
   cat > index.html << 'EOF'
   <!DOCTYPE html>
   <html lang="en">
   <head>
       <meta charset="UTF-8">
       <meta name="viewport" content="width=device-width, initial-scale=1.0">
       <title>Your Name - Personal Website</title>
       <link rel="stylesheet" href="styles.css">
   </head>
   <body>
       <header>
           <h1>Your Name</h1>
           <nav>
               <ul>
                   <li><a href="#about">About</a></li>
                   <li><a href="#projects">Projects</a></li>
                   <li><a href="#contact">Contact</a></li>
               </ul>
           </nav>
       </header>
       
       <main>
           <section id="about">
               <h2>About Me</h2>
               <p>Welcome to my personal website!</p>
           </section>
           
           <section id="projects">
               <h2>Projects</h2>
               <p>Coming soon...</p>
           </section>
           
           <section id="contact">
               <h2>Contact</h2>
               <p>Email: your.email@example.com</p>
           </section>
       </main>
   </body>
   </html>
   EOF
   
   git add index.html
   git commit -m "Add basic HTML structure with navigation"
   ```

5. **CSS styling commit:**
   ```bash
   cat > styles.css << 'EOF'
   * {
       margin: 0;
       padding: 0;
       box-sizing: border-box;
   }
   
   body {
       font-family: Arial, sans-serif;
       line-height: 1.6;
       color: #333;
   }
   
   header {
       background: #333;
       color: white;
       padding: 1rem;
       text-align: center;
   }
   
   nav ul {
       list-style: none;
       display: flex;
       justify-content: center;
       gap: 2rem;
       margin-top: 1rem;
   }
   
   nav a {
       color: white;
       text-decoration: none;
   }
   
   nav a:hover {
       text-decoration: underline;
   }
   
   main {
       max-width: 800px;
       margin: 2rem auto;
       padding: 0 1rem;
   }
   
   section {
       margin-bottom: 2rem;
   }
   
   h2 {
       color: #333;
       margin-bottom: 1rem;
   }
   EOF
   
   git add styles.css
   git commit -m "Add CSS styling for layout and navigation"
   ```

6. **Content addition commit:**
   ```bash
   # Edit index.html to add more content (you can do this manually)
   # Then stage and commit the changes
   git add index.html
   git commit -m "Add detailed content to About and Projects sections"
   ```

7. **Review your work:**
   ```bash
   git log --oneline
   git log --stat
   ```

## Common Git Commands Summary

| Command | Purpose |
|---------|---------|
| `git init` | Initialize a new repository |
| `git status` | Show working tree status |
| `git add <file>` | Stage changes for commit |
| `git add .` | Stage all changes |
| `git commit -m "message"` | Commit staged changes |
| `git log` | Show commit history |
| `git log --oneline` | Show simplified commit history |
| `git diff` | Show unstaged changes |
| `git diff --staged` | Show staged changes |

## Troubleshooting

### Common Issues

**Problem: "not a git repository"**
- **Solution**: Make sure you're in a directory with a Git repository (has `.git` folder)

**Problem: "nothing to commit"**
- **Solution**: Make sure you've made changes and staged them with `git add`

**Problem: Commit message editor opens unexpectedly**
- **Solution**: Either write your message and save, or use `git commit -m "message"` instead

**Problem: "Please tell me who you are" error**
- **Solution**: Configure your name and email:
  ```bash
  git config --global user.name "Your Name"
  git config --global user.email "your.email@example.com"
  ```

### Git Command Help
```bash
git help status      # Detailed help for status command
git status --help    # Same as above
git help             # General Git help
```

## Assignment: Create Your Own Project

Create a Git repository for a project of your choice:

1. **Choose a project** (simple website, documentation, code project, etc.)
2. **Plan your commits** (at least 5 logical commits)
3. **Initialize repository** and make commits following best practices
4. **Document your process** in a commit log explaining each commit's purpose

**Requirements:**
- At least 5 commits
- Multiple file types
- Good commit messages
- Use of staging area
- Clean commit history

## Knowledge Check

Before moving to Lesson 4, ensure you can:

1. ✅ Initialize a new Git repository
2. ✅ Check repository status
3. ✅ Stage changes using `git add`
4. ✅ Make commits with meaningful messages
5. ✅ View commit history
6. ✅ Understand the staging area concept
7. ✅ Use `git diff` to see changes

## Next Steps

In Lesson 4, you'll learn:
- How to track changes over time
- Viewing and comparing different versions
- Reverting changes
- Working with file history
- Time travel with Git

**Project Structure Example:**

After completing this lesson, your project might look like:

```
personal-website/
├── .git/           # Git repository data
├── README.md       # Project documentation
├── index.html      # Main HTML file
├── styles.css      # CSS styling
└── images/         # Image directory
    └── README.md   # Images placeholder
```

You now have a solid foundation in basic Git operations! The repository you've created serves as your first step into version control mastery.
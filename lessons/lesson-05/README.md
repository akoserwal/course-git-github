# Lesson 5: Understanding Branches

## Learning Objectives
By the end of this lesson, you will:
- Understand what branches are and why they're essential
- Create, switch between, and manage branches
- Understand branch workflows and best practices
- Use branches for parallel development
- Prepare for team collaboration scenarios

## Prerequisites
- Completed Lessons 1-4
- Comfortable with basic Git commands
- Understanding of commits and Git history

## What Are Branches?

A **branch** in Git is a lightweight, movable pointer to a specific commit. Think of branches as parallel universes for your code where you can:

- Work on different features simultaneously
- Experiment without affecting main code
- Collaborate with others safely
- Organize development by feature, bug fix, or experiment

### The Main Branch
Every Git repository starts with a default branch (usually called `main` or `master`). This is typically your production-ready code.

### Branch Visualization
```
main:     A ← B ← C ← D
                   ↑
                feature: E ← F
```

In this example:
- `main` branch points to commit D
- `feature` branch started from C and has commits E and F
- Both branches share commits A, B, and C

## Why Use Branches?

### Without Branches (Problems)
- Everyone works on the same code
- Broken features affect everyone
- Hard to experiment safely
- Difficult to organize work
- Merge conflicts are constant

### With Branches (Solutions)
- **Isolation**: Work on features independently
- **Safety**: Main branch stays stable
- **Experimentation**: Try ideas without risk
- **Organization**: Each feature gets its own branch
- **Collaboration**: Team members work in parallel

## Basic Branch Commands

### Viewing Branches
```bash
git branch                    # List local branches
git branch -a                 # List all branches (local and remote)
git branch -v                 # List branches with last commit info
git branch -r                 # List only remote branches
```

### Creating Branches
```bash
git branch feature-name       # Create new branch (don't switch to it)
git checkout -b feature-name  # Create and switch to new branch
git switch -c feature-name    # Modern alternative (Git 2.23+)
```

### Switching Branches
```bash
git checkout branch-name      # Switch to existing branch
git switch branch-name        # Modern alternative
```

### Deleting Branches
```bash
git branch -d branch-name     # Delete merged branch (safe)
git branch -D branch-name     # Force delete branch (dangerous)
```

## Understanding HEAD

**HEAD** is a pointer that indicates which branch (and commit) you're currently on:

```bash
git log --oneline --graph --all  # Visual representation
cat .git/HEAD                     # See what HEAD points to
```

When you switch branches, HEAD moves to point to the new branch.

## Practical Exercise 1: Creating Your First Branches

### Exercise 1.1: Branch Setup
Starting with your portfolio website repository:

1. **Check current branch and status:**
   ```bash
   cd personal-website  # Your repository from previous lessons
   git status
   git branch           # Should show * main (or * master)
   ```

2. **Create a development branch:**
   ```bash
   git branch development
   git branch           # Should show both main and development
   ```

3. **Switch to development branch:**
   ```bash
   git checkout development
   # or git switch development
   
   git branch           # * should be next to development
   ```

### Exercise 1.2: Working on a Feature Branch
1. **Create a feature branch for adding a blog:**
   ```bash
   git checkout -b feature-blog
   # or git switch -c feature-blog
   
   git branch           # Should show all three branches
   ```

2. **Add blog functionality:**
   ```bash
   mkdir blog
   cat > blog/index.html << 'EOF'
   <!DOCTYPE html>
   <html lang="en">
   <head>
       <meta charset="UTF-8">
       <meta name="viewport" content="width=device-width, initial-scale=1.0">
       <title>Blog - Your Name</title>
       <link rel="stylesheet" href="../styles.css">
   </head>
   <body>
       <header>
           <h1>My Blog</h1>
           <nav>
               <ul>
                   <li><a href="../index.html">Home</a></li>
                   <li><a href="#posts">Posts</a></li>
               </ul>
           </nav>
       </header>
       
       <main>
           <section id="posts">
               <h2>Recent Posts</h2>
               <article>
                   <h3>Learning Git and Version Control</h3>
                   <p>Published: November 2024</p>
                   <p>Today I'm learning about Git branches and how they help organize development work...</p>
               </article>
           </section>
       </main>
   </body>
   </html>
   EOF
   ```

3. **Update main navigation to include blog:**
   ```bash
   # Edit index.html to add blog link
   sed -i.bak 's|<li><a href="#contact">Contact</a></li>|<li><a href="blog/index.html">Blog</a></li>\n                   <li><a href="#contact">Contact</a></li>|' index.html
   ```

4. **Commit the blog feature:**
   ```bash
   git add .
   git commit -m "Add blog section with first post and navigation"
   ```

### Exercise 1.3: Working on Multiple Features
1. **Switch back to development and create another feature branch:**
   ```bash
   git checkout development
   git checkout -b feature-portfolio-gallery
   ```

2. **Add a portfolio gallery:**
   ```bash
   mkdir portfolio
   cat > portfolio/index.html << 'EOF'
   <!DOCTYPE html>
   <html lang="en">
   <head>
       <meta charset="UTF-8">
       <meta name="viewport" content="width=device-width, initial-scale=1.0">
       <title>Portfolio - Your Name</title>
       <link rel="stylesheet" href="../styles.css">
   </head>
   <body>
       <header>
           <h1>My Portfolio</h1>
           <nav>
               <ul>
                   <li><a href="../index.html">Home</a></li>
                   <li><a href="#projects">Projects</a></li>
               </ul>
           </nav>
       </header>
       
       <main>
           <section id="projects">
               <h2>My Projects</h2>
               <div class="project-grid">
                   <div class="project">
                       <h3>Personal Website</h3>
                       <p>A responsive personal website built with HTML, CSS, and JavaScript.</p>
                       <p><strong>Technologies:</strong> HTML5, CSS3, JavaScript</p>
                   </div>
                   <div class="project">
                       <h3>Git Learning Repository</h3>
                       <p>A comprehensive project for learning Git version control.</p>
                       <p><strong>Technologies:</strong> Git, Documentation</p>
                   </div>
               </div>
           </section>
       </main>
   </body>
   </html>
   EOF
   ```

3. **Add CSS for portfolio gallery:**
   ```bash
   cat >> styles.css << 'EOF'
   
   /* Portfolio gallery styles */
   .project-grid {
       display: grid;
       grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
       gap: 2rem;
       margin-top: 2rem;
   }
   
   .project {
       border: 1px solid #ddd;
       border-radius: 8px;
       padding: 1.5rem;
       background: #f9f9f9;
   }
   
   .project h3 {
       color: #333;
       margin-bottom: 1rem;
   }
   
   .project p {
       margin-bottom: 0.5rem;
   }
   EOF
   ```

4. **Commit the portfolio feature:**
   ```bash
   git add .
   git commit -m "Add portfolio gallery with project showcase"
   ```

## Branch Navigation and Visualization

### Viewing Branch History
```bash
git log --oneline --graph --all    # Visual representation of all branches
git log --oneline --graph          # Current branch only
git show-branch                    # Text-based branch visualization
```

### Comparing Branches
```bash
git diff main..feature-blog         # Compare main with feature-blog
git diff development..feature-portfolio-gallery  # Compare branches
git log main..feature-blog --oneline # Commits in feature-blog not in main
```

## Practical Exercise 2: Branch Management

### Exercise 2.1: Exploring Branch Differences
1. **Compare your branches:**
   ```bash
   git checkout main
   ls                           # Note what files/folders exist
   
   git checkout feature-blog
   ls                           # Note the differences
   
   git checkout feature-portfolio-gallery
   ls                           # Note the differences
   ```

2. **Visualize branch history:**
   ```bash
   git log --oneline --graph --all
   git log --oneline --graph --all --decorate
   ```

3. **See differences between branches:**
   ```bash
   git diff main..feature-blog
   git diff main..feature-portfolio-gallery
   git diff feature-blog..feature-portfolio-gallery
   ```

### Exercise 2.2: Branch Cleanup and Organization
1. **List all branches with commit info:**
   ```bash
   git branch -v
   ```

2. **Create a bug fix branch:**
   ```bash
   git checkout main
   git checkout -b bugfix-navbar-mobile
   
   # Fix a CSS issue
   cat >> styles.css << 'EOF'
   
   /* Mobile navigation fix */
   @media (max-width: 768px) {
       nav ul {
           flex-direction: column;
           gap: 1rem;
       }
       
       nav li {
           text-align: center;
       }
   }
   EOF
   
   git add styles.css
   git commit -m "Fix navigation layout on mobile devices"
   ```

3. **Switch between branches and observe changes:**
   ```bash
   git checkout main
   tail -n 10 styles.css       # Check if mobile fixes are there
   
   git checkout bugfix-navbar-mobile
   tail -n 10 styles.css       # Mobile fixes should be present
   ```

## Branch Naming Conventions

### Common Patterns
- **Feature branches**: `feature/user-auth`, `feature/shopping-cart`
- **Bug fixes**: `bugfix/login-error`, `fix/mobile-nav`
- **Hotfixes**: `hotfix/security-patch`
- **Experiments**: `experiment/new-ui`, `spike/performance-test`
- **Releases**: `release/v1.2.0`, `release/2024-q1`

### Best Practices
- Use descriptive names
- Include ticket/issue numbers if applicable
- Use consistent naming patterns across your team
- Keep names short but meaningful

## Working with Remote Branches (Preview)

While we'll cover remotes in detail later, here's a preview:

```bash
git branch -r                    # List remote branches
git checkout -b local-name origin/remote-name  # Create local branch from remote
git push origin branch-name      # Push local branch to remote
git branch -u origin/branch-name # Set upstream tracking
```

## Practical Exercise 3: Real-World Branch Workflow

### Exercise 3.1: Simulating Team Development
1. **Create branches for different team members:**
   ```bash
   git checkout development
   
   # Designer working on styling
   git checkout -b feature-design-improvements
   echo "/* Updated color scheme */" >> styles.css
   echo ":root { --primary-color: #2c3e50; --secondary-color: #3498db; }" >> styles.css
   git add styles.css
   git commit -m "Add CSS custom properties for consistent theming"
   
   # Developer working on functionality
   git checkout development
   git checkout -b feature-contact-form
   cat > contact.html << 'EOF'
   <!DOCTYPE html>
   <html lang="en">
   <head>
       <meta charset="UTF-8">
       <meta name="viewport" content="width=device-width, initial-scale=1.0">
       <title>Contact - Your Name</title>
       <link rel="stylesheet" href="styles.css">
   </head>
   <body>
       <header>
           <h1>Contact Me</h1>
           <nav>
               <ul>
                   <li><a href="index.html">Home</a></li>
                   <li><a href="#contact-form">Contact</a></li>
               </ul>
           </nav>
       </header>
       
       <main>
           <section id="contact-form">
               <h2>Get In Touch</h2>
               <form>
                   <label for="name">Name:</label>
                   <input type="text" id="name" name="name" required>
                   
                   <label for="email">Email:</label>
                   <input type="email" id="email" name="email" required>
                   
                   <label for="message">Message:</label>
                   <textarea id="message" name="message" required></textarea>
                   
                   <button type="submit">Send Message</button>
               </form>
           </section>
       </main>
   </body>
   </html>
   EOF
   
   git add contact.html
   git commit -m "Add contact form page"
   ```

2. **View the complete branch structure:**
   ```bash
   git log --oneline --graph --all
   git branch -v
   ```

## Branch Best Practices

### Do's ✅
- **Create branches for each feature/bug fix**
- **Use descriptive branch names**
- **Keep branches focused on single purpose**
- **Delete branches after merging**
- **Regularly sync with main branch**

### Don'ts ❌
- **Don't work directly on main branch**
- **Don't let branches live too long**
- **Don't mix unrelated changes in one branch**
- **Don't forget to commit before switching branches**

## Troubleshooting

### Common Issues

**Problem: "error: Your local changes would be overwritten"**
- **Solution**: Commit or stash changes before switching branches
```bash
git add .
git commit -m "WIP: temporary commit"
# or
git stash
```

**Problem: Can't remember which branch I was working on**
- **Solution**: Use descriptive branch names and check branch history
```bash
git branch -v
git log --oneline --graph --all
```

**Problem: Too many branches cluttering the list**
- **Solution**: Delete merged branches regularly
```bash
git branch -d branch-name  # Safe deletion
git branch -D branch-name  # Force deletion
```

## Assignment: Branch Workflow Practice

Complete this real-world scenario:

1. **Project Setup**: Use your portfolio website as the main project
2. **Create branches** for these scenarios:
   - Feature: Add a testimonials section
   - Feature: Create a blog post template
   - Bugfix: Fix any CSS or HTML issues you find
   - Experiment: Try a different color scheme
3. **Work on each branch independently**
4. **Document the differences** between branches
5. **Create a branch strategy document** explaining when and how to use branches

## Knowledge Check

Before moving to Lesson 6, ensure you can:

1. ✅ Explain what branches are and why they're useful
2. ✅ Create, switch between, and delete branches
3. ✅ View branch history and differences
4. ✅ Use appropriate branch naming conventions
5. ✅ Work on multiple features simultaneously
6. ✅ Understand the concept of HEAD
7. ✅ Visualize branch structure with git log

## Next Steps

In Lesson 6, you'll learn:
- How to merge branches together
- Resolving merge conflicts
- Different merge strategies
- Keeping a clean project history

**Branch Commands Summary:**

| Command | Purpose |
|---------|---------|
| `git branch` | List branches |
| `git branch name` | Create new branch |
| `git checkout -b name` | Create and switch to branch |
| `git switch name` | Switch to branch (modern) |
| `git branch -d name` | Delete merged branch |
| `git log --graph --all` | Visualize branch structure |
| `git diff branch1..branch2` | Compare branches |

Branches are one of Git's most powerful features. They enable parallel development and safe experimentation, making them essential for any serious development work. Master this concept, and you'll be ready for team collaboration!
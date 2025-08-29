# Lesson 1: Introduction to Version Control and Git

## Learning Objectives
By the end of this lesson, you will:
- Understand what version control is and why it's essential
- Know the difference between Git and GitHub
- Understand distributed vs centralized version control
- Be familiar with basic Git terminology

## What is Version Control?

Version control is a system that tracks changes to files over time. Think of it as a detailed history of your project that allows you to:

- **Track Changes**: See exactly what changed, when, and who made the change
- **Revert**: Go back to earlier versions if something breaks
- **Branch**: Work on different features simultaneously
- **Collaborate**: Multiple people can work on the same project safely
- **Backup**: Your code history is preserved

### Real-World Analogy
Imagine you're writing a book:
- **Without version control**: You have "Book_v1.doc", "Book_v2.doc", "Book_final.doc", "Book_final_final.doc"
- **With version control**: You have one "Book" with a complete history of every change, who made it, and why

## Why Git?

Git is currently the most popular version control system because it's:

- **Distributed**: Every developer has a complete copy of the project history
- **Fast**: Operations are performed locally
- **Flexible**: Supports many different workflows
- **Reliable**: Data integrity is built-in
- **Free**: Open source and widely supported

### Git vs GitHub
**Important distinction:**
- **Git**: The version control system (the tool)
- **GitHub**: A hosting service for Git repositories (the platform)

Think of Git as Microsoft Word, and GitHub as Google Drive.

## Core Concepts

### Repository (Repo)
A repository is a directory that Git tracks. It contains:
- Your project files
- Git's tracking information (in `.git` folder)
- Complete history of all changes

### Commit
A commit is a snapshot of your project at a specific point in time. Each commit:
- Has a unique identifier (hash)
- Contains a message describing the changes
- Records who made the change and when

### Working Directory, Staging Area, Repository
Git has three main areas:

```
Working Directory  →  Staging Area  →  Repository
(your files)           (changes to commit)    (committed history)
```

1. **Working Directory**: Where you edit files
2. **Staging Area**: Where you prepare changes for commit
3. **Repository**: Where commits are permanently stored

## Basic Git Workflow

The typical Git workflow:

1. **Edit** files in your working directory
2. **Stage** changes you want to commit
3. **Commit** staged changes to the repository
4. **Repeat**

## Key Terminology

| Term | Definition |
|------|------------|
| **Repository** | A Git-tracked directory containing your project |
| **Commit** | A snapshot of your project at a point in time |
| **Branch** | A parallel line of development |
| **Merge** | Combining changes from different branches |
| **Clone** | Creating a local copy of a remote repository |
| **Push** | Sending local commits to a remote repository |
| **Pull** | Getting updates from a remote repository |
| **Fork** | Creating your own copy of someone else's repository |

## Common Git Commands Preview

You'll learn these commands in upcoming lessons:

```bash
git init          # Initialize a new repository
git add           # Stage changes
git commit        # Save changes to repository
git status        # Check current state
git log           # View commit history
git branch        # Work with branches
git merge         # Combine branches
git push          # Upload to remote repository
git pull          # Download from remote repository
```

## Practical Exercise 1: Exploring Version Control Concepts

### Exercise 1.1: Understanding the Problem
1. Create a folder called `version-control-demo`
2. Create a file called `story.txt`
3. Write a short paragraph about your day
4. Save the file
5. Make a copy called `story_v2.txt`
6. Edit `story_v2.txt` to add another paragraph
7. Make another copy called `story_final.txt`
8. Edit `story_final.txt` to change the first paragraph

**Questions to consider:**
- Which version has which changes?
- How would you find out what changed between versions?
- What if you wanted to combine parts from different versions?
- How would you handle this with 10 people making changes?

### Exercise 1.2: Git Installation Check
1. Open your terminal/command prompt
2. Run: `git --version`
3. If Git is installed, you'll see a version number
4. If not installed, visit [git-scm.com](https://git-scm.com/) to install

### Exercise 1.3: Research Activity
Research and write a short paragraph (3-4 sentences) about:
1. One alternative to Git (e.g., SVN, Mercurial)
2. A company or project that uses Git
3. A real-world scenario where version control saved the day

## Practical Exercise 2: Git Concepts Quiz

Answer these questions to test your understanding:

1. **True/False**: Git and GitHub are the same thing.
2. **Multiple Choice**: What is a commit?
   - a) A way to save files
   - b) A snapshot of your project at a point in time
   - c) A type of branch
   - d) A GitHub feature

3. **Short Answer**: Explain the difference between the working directory and the repository in Git.

4. **Scenario**: You're working on a website. You want to try a new design but don't want to lose your current version. How would version control help?

## Real-World Scenarios

### Scenario 1: The Accidental Delete
You're working on a project and accidentally delete an important file. With Git, you can:
- See when the file was deleted
- Restore it from a previous commit
- Continue working without losing any history

### Scenario 2: Team Collaboration
You and three teammates are building an app:
- Each person works on different features
- Git tracks who changed what
- You can merge everyone's work together
- If there are conflicts, Git helps you resolve them

### Scenario 3: Experimentation
You want to try a risky code change:
- Create a branch for the experiment
- If it works, merge it back
- If it fails, delete the branch
- Your main code stays safe

## Homework

Before the next lesson:

1. **Install Git** if you haven't already
2. **Create a GitHub account** at [github.com](https://github.com)
3. **Read**: Browse the Git documentation at [git-scm.com/doc](https://git-scm.com/doc)
4. **Practice**: Complete all exercises in this lesson
5. **Reflect**: Think about how you currently manage different versions of your work

## Troubleshooting

### Common Issues
- **Git not found**: Make sure Git is installed and in your PATH
- **Command not recognized**: Try restarting your terminal after installation
- **Permission issues**: Make sure you have write access to your working directory

### Getting Help
- Git documentation: `git help <command>`
- Online help: [git-scm.com](https://git-scm.com/)
- Community support: Stack Overflow, Reddit r/git

## Quiz Answers
1. **False** - Git is the version control system, GitHub is a hosting platform
2. **b)** A snapshot of your project at a point in time
3. Working directory is where you edit files; repository is where Git stores the complete history of commits
4. Version control would let you create a branch for the new design, experiment safely, and either merge the changes or discard them while keeping your original version intact

## Next Steps

In Lesson 2, you'll:
- Install and configure Git
- Set up your development environment
- Learn your first Git commands
- Create your first repository

**Ready to move on?** Make sure you understand the concepts in this lesson and have completed all exercises before proceeding to Lesson 2.
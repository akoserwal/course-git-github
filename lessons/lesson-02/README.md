# Lesson 2: Git Installation and Initial Setup

## Learning Objectives
By the end of this lesson, you will:
- Have Git properly installed on your system
- Configure Git with your identity
- Understand Git configuration levels
- Set up useful Git aliases and settings
- Be ready to create your first repository

## Prerequisites
- Completed Lesson 1
- Administrator access to your computer
- Internet connection for downloading Git

## Git Installation

### Windows
1. **Download Git for Windows** from [git-scm.com](https://git-scm.com/download/win)
2. **Run the installer** with these recommended settings:
   - Select Components: Check "Git Bash Here" and "Git GUI Here"
   - Choosing the default editor: Select your preferred editor (VS Code recommended)
   - Adjusting PATH environment: "Git from the command line and also from 3rd-party software"
   - Choosing HTTPS transport backend: "Use the OpenSSL library"
   - Configuring line ending conversions: "Checkout Windows-style, commit Unix-style line endings"
   - Configuring terminal emulator: "Use MinTTY"
   - Configuring extra options: Check "Enable file system caching"

### macOS
**Option 1: Using Homebrew (Recommended)**
```bash
# Install Homebrew if you don't have it
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install Git
brew install git
```

**Option 2: Download Installer**
1. Download from [git-scm.com](https://git-scm.com/download/mac)
2. Run the installer and follow prompts

**Option 3: Xcode Command Line Tools**
```bash
xcode-select --install
```

### Linux (Ubuntu/Debian)
```bash
sudo apt update
sudo apt install git
```

### Linux (CentOS/RHEL/Fedora)
```bash
# CentOS/RHEL
sudo yum install git

# Fedora
sudo dnf install git
```

## Verifying Installation

After installation, verify Git is working:

```bash
git --version
```

You should see output like: `git version 2.x.x`

## Initial Configuration

Git needs to know who you are before you can make commits. This information is included with every commit you make.

### Essential Configuration

**Set your name and email:**
```bash
git config --global user.name "Your Full Name"
git config --global user.email "your.email@example.com"
```

**Important Notes:**
- Use the same email address you'll use for GitHub
- This information is public in your commits
- Use quotes if your name contains spaces

**Example:**
```bash
git config --global user.name "Jane Developer"
git config --global user.email "jane.developer@email.com"
```

## Configuration Levels

Git has three configuration levels:

### 1. System Level (`--system`)
- Applies to all users on the computer
- Stored in `/etc/gitconfig` (Linux/Mac) or `C:\Program Files\Git\etc\gitconfig` (Windows)
- Requires administrator privileges

### 2. Global Level (`--global`)
- Applies to all repositories for the current user
- Stored in `~/.gitconfig` or `~/.config/git/config`
- Most common for personal settings

### 3. Local Level (`--local`)
- Applies only to the current repository
- Stored in `.git/config` inside the repository
- Overrides global and system settings

**Priority Order:** Local > Global > System

## Useful Configuration Settings

### Default Branch Name
Set the default branch name for new repositories:
```bash
git config --global init.defaultBranch main
```

### Default Editor
Set your preferred text editor for commit messages:
```bash
# For VS Code
git config --global core.editor "code --wait"

# For Vim
git config --global core.editor vim

# For Nano
git config --global core.editor nano
```

### Line Ending Configuration
Handle line endings properly across different operating systems:

**Windows:**
```bash
git config --global core.autocrlf true
```

**Mac/Linux:**
```bash
git config --global core.autocrlf input
```

### Color Output
Enable colored output for better readability:
```bash
git config --global color.ui auto
```

## Git Aliases

Aliases let you create shortcuts for common Git commands:

### Basic Aliases
```bash
git config --global alias.st status
git config --global alias.co checkout
git config --global alias.br branch
git config --global alias.ci commit
```

### Advanced Aliases
```bash
# Pretty log output
git config --global alias.lg "log --oneline --decorate --all --graph"

# Show last commit
git config --global alias.last "log -1 HEAD"

# Unstage files
git config --global alias.unstage "reset HEAD --"

# Visual diff
git config --global alias.visual "!gitk"
```

### Using Aliases
After setting up aliases, you can use them like:
```bash
git st          # instead of git status
git co main     # instead of git checkout main
git lg          # pretty log output
```

## Viewing Configuration

### View All Configuration
```bash
git config --list
```

### View Specific Setting
```bash
git config user.name
git config user.email
```

### View Configuration by Level
```bash
git config --global --list
git config --local --list
git config --system --list
```

## SSH Key Setup (Preparation for GitHub)

While we'll cover GitHub in detail later, let's prepare SSH keys now:

### Generate SSH Key
```bash
ssh-keygen -t ed25519 -C "your.email@example.com"
```

**Follow the prompts:**
- Press Enter to accept default file location
- Enter a passphrase (recommended) or press Enter for no passphrase

### Start SSH Agent and Add Key
**Mac/Linux:**
```bash
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519
```

**Windows (Git Bash):**
```bash
eval $(ssh-agent -s)
ssh-add ~/.ssh/id_ed25519
```

### Display Public Key (for later GitHub setup)
```bash
cat ~/.ssh/id_ed25519.pub
```
Save this output - you'll need it when setting up GitHub.

## Practical Exercise 1: Configuration Setup

### Exercise 1.1: Basic Configuration
1. **Check current configuration:**
   ```bash
   git config --list
   ```

2. **Set your identity:**
   ```bash
   git config --global user.name "Your Name"
   git config --global user.email "your.email@example.com"
   ```

3. **Set default branch and editor:**
   ```bash
   git config --global init.defaultBranch main
   git config --global core.editor "code --wait"  # or your preferred editor
   ```

4. **Verify configuration:**
   ```bash
   git config user.name
   git config user.email
   git config init.defaultBranch
   ```

### Exercise 1.2: Aliases Setup
1. **Create basic aliases:**
   ```bash
   git config --global alias.st status
   git config --global alias.co checkout
   git config --global alias.br branch
   git config --global alias.ci commit
   git config --global alias.lg "log --oneline --decorate --all --graph"
   ```

2. **Test your aliases:**
   ```bash
   git st  # Should show "not a git repository" - that's expected for now
   ```

### Exercise 1.3: Configuration Exploration
1. **View your global config file:**
   ```bash
   cat ~/.gitconfig
   ```

2. **Try different config commands:**
   ```bash
   git config --global --list
   git config --global color.ui auto
   git config --global --list
   ```

## Practical Exercise 2: Environment Verification

### Exercise 2.1: Command Line Basics
Ensure you're comfortable with these commands:

```bash
# Navigate directories
cd ~                    # Go to home directory
pwd                     # Print current directory
ls                      # List files (Mac/Linux)
dir                     # List files (Windows)
mkdir test-folder       # Create directory
cd test-folder          # Enter directory
cd ..                   # Go up one directory
```

### Exercise 2.2: Text Editor Test
1. **Open a file in your configured editor:**
   ```bash
   # Create a test file
   echo "Hello Git!" > test.txt
   
   # Open it with your configured editor
   git config --global core.editor
   # Use the command shown to open test.txt
   ```

2. **Practice editing and saving** in your chosen editor

### Exercise 2.3: SSH Key Verification
1. **Check if SSH key was created:**
   ```bash
   ls ~/.ssh/
   ```
   You should see `id_ed25519` and `id_ed25519.pub`

2. **View your public key:**
   ```bash
   cat ~/.ssh/id_ed25519.pub
   ```

## Configuration Best Practices

### Do's ✅
- **Use consistent email**: Same email for Git and GitHub
- **Set up aliases**: For commands you use frequently
- **Use meaningful commit messages**: Configure a good editor
- **Enable color output**: Makes Git output easier to read

### Don'ts ❌
- **Don't use fake names**: Use your real name for professional work
- **Don't share private keys**: Keep `id_ed25519` secure
- **Don't skip configuration**: It's required for making commits
- **Don't use complex aliases**: Keep them intuitive

## Troubleshooting

### Common Issues

**Problem: "git: command not found"**
- **Solution**: Git isn't in your PATH. Restart terminal or check installation

**Problem: "Please tell me who you are"**
- **Solution**: Set user.name and user.email configuration

**Problem: SSH key generation fails**
- **Solution**: Make sure you have write permission to ~/.ssh/ directory

**Problem: Editor opens but can't save**
- **Solution**: Learn your editor's save command (Ctrl+S, :w in Vim, etc.)

### Getting Help
```bash
git help config          # Detailed help for git config
git config --help        # Same as above
man git-config          # Manual page (Mac/Linux)
```

## Assignment: Personal Git Configuration

Create a configuration that reflects your development preferences:

1. **Complete basic setup** (name, email, default branch)
2. **Choose and configure an editor** you're comfortable with
3. **Set up at least 5 aliases** for commands you think you'll use
4. **Generate SSH keys** for future GitHub integration
5. **Document your choices** in a text file explaining why you chose specific settings

## Knowledge Check

Before moving to Lesson 3, ensure you can:

1. ✅ Check your Git version
2. ✅ View and modify Git configuration
3. ✅ Use at least one Git alias
4. ✅ Open files in your configured editor
5. ✅ Locate your SSH public key

## Next Steps

In Lesson 3, you'll:
- Create your first Git repository
- Learn basic Git commands
- Make your first commits
- Understand the Git workflow

**Configuration File Example:**

Here's what your `~/.gitconfig` might look like after this lesson:

```ini
[user]
    name = Jane Developer
    email = jane.developer@email.com
[init]
    defaultBranch = main
[core]
    editor = code --wait
    autocrlf = input
[color]
    ui = auto
[alias]
    st = status
    co = checkout
    br = branch
    ci = commit
    lg = log --oneline --decorate --all --graph
    last = log -1 HEAD
    unstage = reset HEAD --
```

You're now ready to start using Git! Proceed to Lesson 3 when you've completed all exercises and feel comfortable with your Git setup.
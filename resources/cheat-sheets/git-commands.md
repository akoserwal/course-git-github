# Git Commands Cheat Sheet

A comprehensive reference of essential Git commands organized by category.

## Repository Setup

| Command | Description | Example |
|---------|-------------|---------|
| `git init` | Initialize new repository | `git init my-project` |
| `git clone <url>` | Clone existing repository | `git clone https://github.com/user/repo.git` |
| `git config` | Configure Git settings | `git config --global user.name "Your Name"` |

## Basic Workflow

| Command | Description | Example |
|---------|-------------|---------|
| `git status` | Show working tree status | `git status` |
| `git add <file>` | Stage changes | `git add README.md` |
| `git add .` | Stage all changes | `git add .` |
| `git commit -m "<message>"` | Commit staged changes | `git commit -m "Add feature"` |
| `git push` | Push commits to remote | `git push origin main` |
| `git pull` | Fetch and merge from remote | `git pull origin main` |

## Viewing History

| Command | Description | Example |
|---------|-------------|---------|
| `git log` | Show commit history | `git log --oneline` |
| `git show <commit>` | Show specific commit | `git show HEAD~1` |
| `git diff` | Show changes | `git diff HEAD~1..HEAD` |
| `git blame <file>` | Show line-by-line authorship | `git blame README.md` |

## Branching

| Command | Description | Example |
|---------|-------------|---------|
| `git branch` | List branches | `git branch -a` |
| `git branch <name>` | Create branch | `git branch feature-auth` |
| `git checkout <branch>` | Switch branch | `git checkout main` |
| `git checkout -b <name>` | Create and switch | `git checkout -b feature-new` |
| `git merge <branch>` | Merge branch | `git merge feature-auth` |
| `git branch -d <name>` | Delete branch | `git branch -d feature-old` |

## Remote Repositories

| Command | Description | Example |
|---------|-------------|---------|
| `git remote -v` | List remotes | `git remote -v` |
| `git remote add <name> <url>` | Add remote | `git remote add upstream <url>` |
| `git fetch` | Fetch from remote | `git fetch origin` |
| `git push -u <remote> <branch>` | Set upstream and push | `git push -u origin main` |

## Undoing Changes

| Command | Description | Example |
|---------|-------------|---------|
| `git checkout -- <file>` | Discard working changes | `git checkout -- README.md` |
| `git reset HEAD <file>` | Unstage file | `git reset HEAD README.md` |
| `git reset --soft HEAD~1` | Undo commit, keep changes | `git reset --soft HEAD~1` |
| `git reset --hard HEAD~1` | Undo commit, discard changes | `git reset --hard HEAD~1` |
| `git revert <commit>` | Create commit that undoes | `git revert HEAD` |

## Advanced Operations

| Command | Description | Example |
|---------|-------------|---------|
| `git stash` | Temporarily save changes | `git stash push -m "WIP"` |
| `git stash pop` | Apply stashed changes | `git stash pop` |
| `git cherry-pick <commit>` | Apply specific commit | `git cherry-pick abc123` |
| `git rebase <branch>` | Reapply commits on base | `git rebase main` |
| `git rebase -i HEAD~3` | Interactive rebase | `git rebase -i HEAD~3` |

## Tags

| Command | Description | Example |
|---------|-------------|---------|
| `git tag` | List tags | `git tag -l` |
| `git tag <name>` | Create lightweight tag | `git tag v1.0.0` |
| `git tag -a <name> -m "<msg>"` | Create annotated tag | `git tag -a v1.0.0 -m "Release v1.0.0"` |
| `git push --tags` | Push tags to remote | `git push --tags` |

## Searching

| Command | Description | Example |
|---------|-------------|---------|
| `git grep <pattern>` | Search in tracked files | `git grep "TODO"` |
| `git log --grep="<pattern>"` | Search commit messages | `git log --grep="fix"` |
| `git log -S "<string>"` | Search for code changes | `git log -S "function_name"` |

## Repository Maintenance

| Command | Description | Example |
|---------|-------------|---------|
| `git gc` | Garbage collection | `git gc --aggressive` |
| `git fsck` | Check repository integrity | `git fsck --full` |
| `git reflog` | Show reference log | `git reflog` |
| `git clean -f` | Remove untracked files | `git clean -fd` |

## Configuration

| Command | Description | Example |
|---------|-------------|---------|
| `git config --list` | Show all configuration | `git config --list` |
| `git config --global <key> <value>` | Set global config | `git config --global core.editor vim` |
| `git config --local <key> <value>` | Set repository config | `git config --local user.email work@email.com` |

## Common Aliases

Add these to your `.gitconfig` for shortcuts:

```ini
[alias]
    st = status
    co = checkout
    br = branch
    ci = commit
    lg = log --oneline --graph --all
    unstage = reset HEAD --
    last = log -1 HEAD
    visual = !gitk
```

## Advanced Git Flow Commands

| Command | Description | Example |
|---------|-------------|---------|
| `git flow init` | Initialize Git Flow | `git flow init` |
| `git flow feature start <name>` | Start feature | `git flow feature start auth` |
| `git flow feature finish <name>` | Finish feature | `git flow feature finish auth` |
| `git flow release start <version>` | Start release | `git flow release start 1.0.0` |
| `git flow hotfix start <version>` | Start hotfix | `git flow hotfix start 1.0.1` |

## Git LFS Commands

| Command | Description | Example |
|---------|-------------|---------|
| `git lfs install` | Install Git LFS | `git lfs install` |
| `git lfs track "<pattern>"` | Track file pattern | `git lfs track "*.psd"` |
| `git lfs ls-files` | List LFS files | `git lfs ls-files` |
| `git lfs pull` | Download LFS files | `git lfs pull` |

## Troubleshooting Commands

| Command | Description | Use Case |
|---------|-------------|----------|
| `git status --porcelain` | Machine-readable status | Scripts and automation |
| `git log --all --full-history -- <file>` | Find deleted file | Recovering lost files |
| `git fsck --unreachable` | Find unreachable objects | Recovery operations |
| `git reflog expire --expire=now --all` | Clean reflog | Repository cleanup |

## Environment Variables

| Variable | Description | Example |
|----------|-------------|---------|
| `GIT_EDITOR` | Default editor for Git | `export GIT_EDITOR=vim` |
| `GIT_PAGER` | Pager for Git output | `export GIT_PAGER=less` |
| `GIT_SSH_COMMAND` | SSH command for Git | `export GIT_SSH_COMMAND="ssh -i ~/.ssh/id_rsa"` |

## Exit Codes

| Code | Meaning |
|------|---------|
| 0 | Success |
| 1 | Generic error |
| 128 | Invalid command line |
| 129 | Not a Git repository |

## Tips and Tricks

### Useful Command Combinations

```bash
# View commits not yet pushed
git log origin/main..HEAD --oneline

# Show files changed in last commit
git diff-tree --no-commit-id --name-only -r HEAD

# Count commits by author
git shortlog -sn

# Find largest files in repository
git rev-list --objects --all | git cat-file --batch-check='%(objecttype) %(objectname) %(objectsize) %(rest)' | awk '/^blob/ {print substr($0,6)}' | sort --numeric-sort --key=2 | tail -10

# Undo last commit but keep changes
git reset --soft HEAD~1

# Show changes in staging area
git diff --staged

# Interactive patch mode
git add -p
```

### Git Hooks Locations

- **Pre-commit**: `.git/hooks/pre-commit`
- **Commit-msg**: `.git/hooks/commit-msg`
- **Pre-push**: `.git/hooks/pre-push`
- **Post-receive**: `.git/hooks/post-receive`

### Performance Tips

- Use `git clone --depth 1` for shallow clones
- Run `git gc` periodically for large repositories
- Use `.gitignore` to exclude unnecessary files
- Consider Git LFS for large binary files

Remember: This cheat sheet covers the most commonly used Git commands. For complete documentation, use `git help <command>` or visit [git-scm.com](https://git-scm.com/docs).
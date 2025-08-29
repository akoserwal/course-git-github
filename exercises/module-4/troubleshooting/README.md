# Exercise 4.2: Git Troubleshooting and Recovery

**Objective**: Master Git troubleshooting techniques, recovery from common disasters, and debugging complex repository issues.

**Estimated Time**: 75 minutes

**Prerequisites**: 
- Completed all previous exercises
- Strong understanding of Git internals
- Experience with advanced Git workflows

## Learning Goals

By completing this exercise, you will:
- Diagnose and fix common Git problems
- Recover from repository corruption and data loss
- Use Git forensics to investigate repository history
- Handle complex conflict resolution scenarios
- Understand Git internals for troubleshooting
- Master recovery techniques for critical situations

## Step-by-Step Instructions

### Step 1: Set Up Troubleshooting Environment

1. **Create a complex repository with intentional issues:**
   ```bash
   mkdir git-troubleshooting-lab
   cd git-troubleshooting-lab
   git init
   ```

2. **Set up a complex Python project with multiple contributors:**
   ```python
   # main.py - Main application with intentional issues
   """
   Git Troubleshooting Lab - Complex Application
   Demonstrates various Git problems and recovery scenarios.
   """
   
   import json
   import os
   import sqlite3
   import logging
   from datetime import datetime
   from typing import Dict, List, Optional, Union
   
   # Set up logging
   logging.basicConfig(level=logging.INFO)
   logger = logging.getLogger(__name__)
   
   class DatabaseManager:
       """Handle database operations with transaction management."""
       
       def __init__(self, db_path: str = "app.db"):
           self.db_path = db_path
           self.connection = None
           self.setup_database()
       
       def setup_database(self):
           """Initialize database with required tables."""
           try:
               self.connection = sqlite3.connect(self.db_path)
               cursor = self.connection.cursor()
               
               # Users table
               cursor.execute('''
                   CREATE TABLE IF NOT EXISTS users (
                       id INTEGER PRIMARY KEY AUTOINCREMENT,
                       username TEXT UNIQUE NOT NULL,
                       email TEXT UNIQUE NOT NULL,
                       created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                       is_active BOOLEAN DEFAULT 1
                   )
               ''')
               
               # Projects table
               cursor.execute('''
                   CREATE TABLE IF NOT EXISTS projects (
                       id INTEGER PRIMARY KEY AUTOINCREMENT,
                       name TEXT NOT NULL,
                       description TEXT,
                       owner_id INTEGER,
                       created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                       status TEXT DEFAULT 'active',
                       FOREIGN KEY (owner_id) REFERENCES users (id)
                   )
               ''')
               
               # Tasks table
               cursor.execute('''
                   CREATE TABLE IF NOT EXISTS tasks (
                       id INTEGER PRIMARY KEY AUTOINCREMENT,
                       title TEXT NOT NULL,
                       description TEXT,
                       project_id INTEGER,
                       assigned_to INTEGER,
                       status TEXT DEFAULT 'pending',
                       priority INTEGER DEFAULT 1,
                       created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                       due_date TIMESTAMP,
                       FOREIGN KEY (project_id) REFERENCES projects (id),
                       FOREIGN KEY (assigned_to) REFERENCES users (id)
                   )
               ''')
               
               self.connection.commit()
               logger.info("Database initialized successfully")
               
           except sqlite3.Error as e:
               logger.error(f"Database setup error: {e}")
               raise
       
       def create_user(self, username: str, email: str) -> int:
           """Create a new user."""
           try:
               cursor = self.connection.cursor()
               cursor.execute(
                   "INSERT INTO users (username, email) VALUES (?, ?)",
                   (username, email)
               )
               self.connection.commit()
               logger.info(f"Created user: {username}")
               return cursor.lastrowid
           except sqlite3.IntegrityError as e:
               logger.error(f"User creation failed: {e}")
               raise ValueError(f"User with username '{username}' or email '{email}' already exists")
       
       def create_project(self, name: str, description: str, owner_id: int) -> int:
           """Create a new project."""
           cursor = self.connection.cursor()
           cursor.execute(
               "INSERT INTO projects (name, description, owner_id) VALUES (?, ?, ?)",
               (name, description, owner_id)
           )
           self.connection.commit()
           logger.info(f"Created project: {name}")
           return cursor.lastrowid
       
       def create_task(self, title: str, description: str, project_id: int, 
                      assigned_to: int = None, priority: int = 1) -> int:
           """Create a new task."""
           cursor = self.connection.cursor()
           cursor.execute(
               "INSERT INTO tasks (title, description, project_id, assigned_to, priority) VALUES (?, ?, ?, ?, ?)",
               (title, description, project_id, assigned_to, priority)
           )
           self.connection.commit()
           logger.info(f"Created task: {title}")
           return cursor.lastrowid
       
       def get_user_projects(self, user_id: int) -> List[Dict]:
           """Get all projects for a user."""
           cursor = self.connection.cursor()
           cursor.execute(
               "SELECT id, name, description, status, created_at FROM projects WHERE owner_id = ?",
               (user_id,)
           )
           
           projects = []
           for row in cursor.fetchall():
               projects.append({
                   'id': row[0],
                   'name': row[1],
                   'description': row[2],
                   'status': row[3],
                   'created_at': row[4]
               })
           return projects
       
       def get_project_tasks(self, project_id: int) -> List[Dict]:
           """Get all tasks for a project."""
           cursor = self.connection.cursor()
           cursor.execute('''
               SELECT t.id, t.title, t.description, t.status, t.priority, 
                      t.created_at, t.due_date, u.username
               FROM tasks t
               LEFT JOIN users u ON t.assigned_to = u.id
               WHERE t.project_id = ?
               ORDER BY t.priority DESC, t.created_at ASC
           ''', (project_id,))
           
           tasks = []
           for row in cursor.fetchall():
               tasks.append({
                   'id': row[0],
                   'title': row[1],
                   'description': row[2],
                   'status': row[3],
                   'priority': row[4],
                   'created_at': row[5],
                   'due_date': row[6],
                   'assigned_to': row[7]
               })
           return tasks
       
       def update_task_status(self, task_id: int, status: str) -> bool:
           """Update task status."""
           cursor = self.connection.cursor()
           cursor.execute(
               "UPDATE tasks SET status = ? WHERE id = ?",
               (status, task_id)
           )
           self.connection.commit()
           
           if cursor.rowcount > 0:
               logger.info(f"Updated task {task_id} status to {status}")
               return True
           return False
       
       def close(self):
           """Close database connection."""
           if self.connection:
               self.connection.close()
               logger.info("Database connection closed")
   
   class ReportGenerator:
       """Generate various reports from the database."""
       
       def __init__(self, db_manager: DatabaseManager):
           self.db = db_manager
       
       def generate_user_summary(self, user_id: int) -> Dict:
           """Generate summary report for a user."""
           projects = self.db.get_user_projects(user_id)
           
           total_tasks = 0
           completed_tasks = 0
           
           for project in projects:
               tasks = self.db.get_project_tasks(project['id'])
               total_tasks += len(tasks)
               completed_tasks += sum(1 for task in tasks if task['status'] == 'completed')
           
           return {
               'user_id': user_id,
               'total_projects': len(projects),
               'total_tasks': total_tasks,
               'completed_tasks': completed_tasks,
               'completion_rate': completed_tasks / total_tasks if total_tasks > 0 else 0,
               'projects': projects
           }
       
       def generate_project_report(self, project_id: int) -> Dict:
           """Generate detailed project report."""
           tasks = self.db.get_project_tasks(project_id)
           
           status_counts = {}
           priority_counts = {}
           
           for task in tasks:
               status = task['status']
               priority = task['priority']
               
               status_counts[status] = status_counts.get(status, 0) + 1
               priority_counts[priority] = priority_counts.get(priority, 0) + 1
           
           return {
               'project_id': project_id,
               'total_tasks': len(tasks),
               'status_breakdown': status_counts,
               'priority_breakdown': priority_counts,
               'tasks': tasks
           }
       
       def export_to_json(self, data: Dict, filename: str):
           """Export report data to JSON file."""
           try:
               with open(filename, 'w') as f:
                   json.dump(data, f, indent=2, default=str)
               logger.info(f"Report exported to {filename}")
           except Exception as e:
               logger.error(f"Export failed: {e}")
               raise
   
   def main():
       """Main application function."""
       logger.info("Starting Git Troubleshooting Lab Application")
       
       # Initialize database
       db = DatabaseManager()
       
       try:
           # Create sample data
           user1_id = db.create_user("alice", "alice@example.com")
           user2_id = db.create_user("bob", "bob@example.com")
           
           project1_id = db.create_project("Web Application", "Frontend and backend development", user1_id)
           project2_id = db.create_project("Mobile App", "iOS and Android mobile application", user2_id)
           
           # Create tasks
           db.create_task("Setup database", "Configure PostgreSQL database", project1_id, user1_id, 3)
           db.create_task("Design UI mockups", "Create wireframes and mockups", project1_id, user2_id, 2)
           db.create_task("Implement authentication", "User login and registration", project1_id, user1_id, 3)
           
           db.create_task("Setup React Native", "Initialize mobile app project", project2_id, user2_id, 3)
           db.create_task("Design app navigation", "Create navigation structure", project2_id, user2_id, 2)
           
           # Generate reports
           report_gen = ReportGenerator(db)
           
           user1_report = report_gen.generate_user_summary(user1_id)
           project1_report = report_gen.generate_project_report(project1_id)
           
           print("User 1 Summary:")
           print(f"  Projects: {user1_report['total_projects']}")
           print(f"  Tasks: {user1_report['total_tasks']}")
           print(f"  Completion Rate: {user1_report['completion_rate']:.2%}")
           
           print(f"\nProject 1 Report:")
           print(f"  Total Tasks: {project1_report['total_tasks']}")
           print(f"  Status Breakdown: {project1_report['status_breakdown']}")
           
           # Export reports
           report_gen.export_to_json(user1_report, "user_1_report.json")
           report_gen.export_to_json(project1_report, "project_1_report.json")
           
       except Exception as e:
           logger.error(f"Application error: {e}")
           raise
       finally:
           db.close()
   
   if __name__ == "__main__":
       main()
   ```

3. **Create configuration and test files:**
   ```python
   # config.py
   """Configuration settings for the application."""
   
   import os
   
   class Config:
       """Base configuration."""
       SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key'
       DATABASE_URL = os.environ.get('DATABASE_URL') or 'sqlite:///app.db'
       
   class DevelopmentConfig(Config):
       """Development configuration."""
       DEBUG = True
       TESTING = False
       
   class ProductionConfig(Config):
       """Production configuration."""
       DEBUG = False
       TESTING = False
       
   class TestingConfig(Config):
       """Testing configuration."""
       DEBUG = True
       TESTING = True
       DATABASE_URL = 'sqlite:///:memory:'
   
   config = {
       'development': DevelopmentConfig,
       'production': ProductionConfig,
       'testing': TestingConfig,
       'default': DevelopmentConfig
   }
   ```

   ```python
   # tests/test_database.py
   """Tests for database functionality."""
   
   import pytest
   import tempfile
   import os
   from main import DatabaseManager, ReportGenerator
   
   @pytest.fixture
   def temp_db():
       """Create temporary database for testing."""
       temp_file = tempfile.NamedTemporaryFile(delete=False)
       temp_file.close()
       
       db = DatabaseManager(temp_file.name)
       yield db
       
       db.close()
       os.unlink(temp_file.name)
   
   def test_create_user(temp_db):
       """Test user creation."""
       user_id = temp_db.create_user("testuser", "test@example.com")
       assert user_id is not None
       assert user_id > 0
   
   def test_create_duplicate_user(temp_db):
       """Test that duplicate users are rejected."""
       temp_db.create_user("testuser", "test@example.com")
       
       with pytest.raises(ValueError):
           temp_db.create_user("testuser", "different@example.com")
   
   def test_create_project(temp_db):
       """Test project creation."""
       user_id = temp_db.create_user("owner", "owner@example.com")
       project_id = temp_db.create_project("Test Project", "A test project", user_id)
       
       assert project_id is not None
       assert project_id > 0
   
   def test_create_task(temp_db):
       """Test task creation."""
       user_id = temp_db.create_user("owner", "owner@example.com")
       project_id = temp_db.create_project("Test Project", "A test project", user_id)
       task_id = temp_db.create_task("Test Task", "A test task", project_id, user_id, 2)
       
       assert task_id is not None
       assert task_id > 0
   
   def test_report_generation(temp_db):
       """Test report generation."""
       user_id = temp_db.create_user("reporter", "reporter@example.com")
       project_id = temp_db.create_project("Report Project", "For testing reports", user_id)
       temp_db.create_task("Task 1", "First task", project_id, user_id, 1)
       temp_db.create_task("Task 2", "Second task", project_id, user_id, 2)
       
       report_gen = ReportGenerator(temp_db)
       user_report = report_gen.generate_user_summary(user_id)
       
       assert user_report['total_projects'] == 1
       assert user_report['total_tasks'] == 2
   ```

4. **Initial commit and create problematic history:**
   ```bash
   mkdir tests
   
   git add .
   git commit -m "Initial commit: project management application"
   
   # Create several more commits with various issues
   echo "SECRET_KEY=production-key-123" > .env
   git add .env
   git commit -m "Add production secrets (SECURITY ISSUE)"
   
   # Large file commit
   dd if=/dev/zero of=large_file.bin bs=1M count=10 2>/dev/null
   git add large_file.bin
   git commit -m "Add large binary file (BAD PRACTICE)"
   
   # Commit with wrong author
   git -c user.name="Wrong Author" -c user.email="wrong@email.com" commit --allow-empty -m "Commit with wrong author info"
   
   # More commits to make history complex
   echo "# Debug mode" >> config.py
   git add config.py
   git commit -m "Enable debug mode"
   
   git commit --allow-empty -m "Empty commit for testing"
   ```

### Step 2: Simulating Common Git Problems

1. **Create repository corruption scenario:**
   ```bash
   # Simulate corrupted object
   find .git/objects -name "*.tmp" -delete 2>/dev/null || true
   
   # Create broken references
   echo "invalid-sha" > .git/refs/heads/broken-branch
   
   # Simulate interrupted operation
   mkdir .git/rebase-apply
   echo "am" > .git/rebase-apply/applying
   touch .git/rebase-apply/patch
   ```

2. **Create merge conflict scenarios:**
   ```bash
   git checkout -b feature/database-optimization
   
   # Modify database code on feature branch
   sed -i.bak 's/sqlite3.connect/sqlite3.connect/' main.py  # Intentional no-change for conflict
   
   # Make actual changes that will conflict
   cat >> main.py << 'EOF'
   
   # Database optimization methods
   def optimize_database(db_path: str):
       """Optimize database performance."""
       connection = sqlite3.connect(db_path)
       cursor = connection.cursor()
       
       # Analyze and optimize
       cursor.execute("ANALYZE")
       cursor.execute("VACUUM")
       
       connection.close()
       print("Database optimized successfully")
   EOF
   
   git add main.py
   git commit -m "Add database optimization functionality"
   
   # Switch to main and make conflicting changes
   git checkout main
   
   cat >> main.py << 'EOF'
   
   # Database backup methods  
   def backup_database(db_path: str, backup_path: str):
       """Create database backup."""
       import shutil
       shutil.copy2(db_path, backup_path)
       print(f"Database backed up to {backup_path}")
   EOF
   
   git add main.py
   git commit -m "Add database backup functionality"
   ```

3. **Create detached HEAD scenario:**
   ```bash
   # Create detached HEAD state
   git checkout HEAD~3
   
   # Make commits in detached state
   echo "# Experimental feature" > experiment.py
   git add experiment.py
   git commit -m "Experimental feature (will be lost)"
   
   echo "# More experimental code" >> experiment.py
   git add experiment.py
   git commit -m "More experimental work (also will be lost)"
   
   # Record the commit SHA for later recovery
   DETACHED_COMMIT=$(git rev-parse HEAD)
   echo "Detached commit: $DETACHED_COMMIT" >> recovery_notes.txt
   ```

### Step 3: Git Forensics and Investigation

1. **Investigate repository problems:**
   ```bash
   # Return to main branch (will show detached HEAD warning)
   git checkout main
   
   # Use git fsck to find problems
   git fsck --full
   
   # Check for dangling commits
   git fsck --dangling
   
   # Find large objects
   git rev-list --objects --all | git cat-file --batch-check='%(objecttype) %(objectname) %(objectsize) %(rest)' | awk '/^blob/ {print substr($0,6)}' | sort -n -k2
   
   # Investigate commit history
   git log --oneline --graph --all
   
   # Find commits by specific author
   git log --author="Wrong Author" --oneline
   
   # Check for sensitive data
   git log --all --grep="SECRET"
   
   # Search for specific content in history
   git log -S "SECRET_KEY" --source --all
   ```

2. **Use git reflog for forensics:**
   ```bash
   # View reflog to see all recent operations
   git reflog
   
   # Find the detached commits
   git reflog --all | grep "experimental"
   
   # Search reflog for specific operations
   git reflog --grep="commit"
   ```

3. **Analyze repository statistics:**
   ```bash
   # Get repository size information
   git count-objects -v
   
   # Find largest files in history
   git rev-list --objects --all | git cat-file --batch-check='%(objecttype) %(objectname) %(objectsize) %(rest)' | awk '$1 == "blob" {print $3, $4}' | sort -n | tail -10
   
   # Check branch structure
   git show-branch --all
   
   # List all branches with last commit info
   git for-each-ref --format='%(refname:short) %(objectname:short) %(committerdate)' refs/heads/
   ```

### Step 4: Recovering Lost Commits and Data

1. **Recover the lost detached commits:**
   ```bash
   # Use reflog to find the detached commits
   LOST_COMMIT=$(git reflog --all | grep "experimental work" | awk '{print $1}')
   
   if [ -n "$LOST_COMMIT" ]; then
       echo "Found lost commit: $LOST_COMMIT"
       
       # Create a branch to preserve the lost work
       git branch recovered-experiment $LOST_COMMIT
       
       # Verify recovery
       git log recovered-experiment --oneline
   else
       echo "Could not find lost commit in reflog"
       # Alternative: use the SHA we saved earlier
       if [ -f recovery_notes.txt ]; then
           SAVED_SHA=$(grep "Detached commit:" recovery_notes.txt | cut -d' ' -f3)
           git branch recovered-experiment $SAVED_SHA
       fi
   fi
   ```

2. **Clean up security issues:**
   ```bash
   # Remove secrets from history using filter-branch
   git filter-branch --force --index-filter \
       'git rm --cached --ignore-unmatch .env' \
       --prune-empty --tag-name-filter cat -- --all
   
   # Alternative: use git filter-repo (if available)
   # git filter-repo --path .env --invert-paths
   
   # Clean up backup refs
   git for-each-ref --format='delete %(refname)' refs/original | git update-ref --stdin
   git reflog expire --expire=now --all
   git gc --prune=now --aggressive
   ```

3. **Remove large files from history:**
   ```bash
   # Remove the large binary file from all history
   git filter-branch --force --index-filter \
       'git rm --cached --ignore-unmatch large_file.bin' \
       --prune-empty --tag-name-filter cat -- --all
   
   # Clean up
   git for-each-ref --format='delete %(refname)' refs/original | git update-ref --stdin
   git reflog expire --expire=now --all
   git gc --prune=now --aggressive
   ```

4. **Fix author information:**
   ```bash
   # Fix commits with wrong author
   git filter-branch --env-filter '
   if [ "$GIT_AUTHOR_EMAIL" = "wrong@email.com" ]; then
       export GIT_AUTHOR_NAME="Correct Author"
       export GIT_AUTHOR_EMAIL="correct@example.com"
       export GIT_COMMITTER_NAME="Correct Author"
       export GIT_COMMITTER_EMAIL="correct@example.com"
   fi
   ' --tag-name-filter cat -- --all
   
   # Clean up
   git for-each-ref --format='delete %(refname)' refs/original | git update-ref --stdin
   git reflog expire --expire=now --all
   git gc --prune=now
   ```

### Step 5: Resolving Complex Merge Conflicts

1. **Attempt the problematic merge:**
   ```bash
   # Try to merge the feature branch
   git merge feature/database-optimization
   # This should create conflicts
   ```

2. **Analyze the conflict in detail:**
   ```bash
   # View conflict status
   git status
   
   # Show conflict diff with more context
   git diff --name-only --diff-filter=U
   
   # View the actual conflicts
   git diff main.py
   
   # Show both sides of the conflict
   git show :1:main.py > main.py.base
   git show :2:main.py > main.py.ours
   git show :3:main.py > main.py.theirs
   
   echo "Base version (common ancestor):"
   tail main.py.base
   echo -e "\nOur version (main branch):"
   tail main.py.ours  
   echo -e "\nTheir version (feature branch):"
   tail main.py.theirs
   ```

3. **Resolve conflicts using different strategies:**
   ```bash
   # Strategy 1: Manual resolution
   cat > main.py.resolved << 'EOF'
   # Add the content from both sides
   
   # Database backup methods  
   def backup_database(db_path: str, backup_path: str):
       """Create database backup."""
       import shutil
       shutil.copy2(db_path, backup_path)
       print(f"Database backed up to {backup_path}")
   
   # Database optimization methods
   def optimize_database(db_path: str):
       """Optimize database performance."""
       connection = sqlite3.connect(db_path)
       cursor = connection.cursor()
       
       # Analyze and optimize
       cursor.execute("ANALYZE")
       cursor.execute("VACUUM")
       
       connection.close()
       print("Database optimized successfully")
   EOF
   
   # Apply the resolution
   cat main.py.resolved >> main.py
   
   # Clean up temporary files
   rm main.py.base main.py.ours main.py.theirs main.py.resolved
   
   # Stage the resolved file
   git add main.py
   
   # Complete the merge
   git commit -m "Merge feature/database-optimization: combine backup and optimization functionality"
   ```

4. **Handle more complex conflict scenarios:**
   ```bash
   # Create another conflicting branch
   git checkout -b feature/advanced-reporting
   
   # Modify the same functions in a different way
   sed -i.bak 's/def generate_user_summary/def generate_detailed_user_summary/' main.py
   sed -i.bak 's/generate_user_summary/generate_detailed_user_summary/g' main.py
   
   git add main.py
   git commit -m "Enhance user reporting with detailed summary"
   
   git checkout main
   
   # Make incompatible changes
   sed -i.bak 's/def generate_user_summary/def generate_summary_report/' main.py
   sed -i.bak 's/generate_user_summary/generate_summary_report/g' main.py
   
   git add main.py
   git commit -m "Rename user summary function for clarity"
   
   # Attempt merge (will conflict)
   git merge feature/advanced-reporting
   
   # This time, abort and try different strategy
   git merge --abort
   
   # Use rebase instead of merge to avoid complex conflicts
   git checkout feature/advanced-reporting
   git rebase main
   
   # Resolve conflicts during rebase
   # Edit main.py to resolve conflicts, then:
   git add main.py
   git rebase --continue
   
   # Now merge should be clean
   git checkout main
   git merge feature/advanced-reporting
   ```

### Step 6: Repository Repair and Maintenance

1. **Repair corrupted repository:**
   ```bash
   # Clean up the simulated corruption we created earlier
   rm -rf .git/rebase-apply
   rm -f .git/refs/heads/broken-branch
   
   # Run comprehensive repository check
   git fsck --full --strict
   
   # If there are issues, try to repair
   # git fsck --full 2>&1 | grep "dangling commit" | awk '{print $3}' | xargs -I {} git show {}
   
   # Cleanup unreachable objects
   git gc --prune=now --aggressive
   
   # Repack repository for better performance
   git repack -a -d --depth=250 --window=250
   ```

2. **Create repository backup and recovery procedures:**
   ```bash
   # Create backup script
   cat > backup_repo.sh << 'EOF'
   #!/bin/bash
   
   REPO_PATH=$(pwd)
   BACKUP_PATH="backups/$(date +%Y%m%d_%H%M%S)"
   
   echo "Creating repository backup..."
   mkdir -p "$BACKUP_PATH"
   
   # Backup the entire .git directory
   cp -r .git "$BACKUP_PATH/"
   
   # Backup current working tree
   tar czf "$BACKUP_PATH/working_tree.tar.gz" --exclude='.git' --exclude='backups' .
   
   # Create metadata
   cat > "$BACKUP_PATH/backup_info.txt" << INFO
   Backup created: $(date)
   Repository path: $REPO_PATH
   Current branch: $(git branch --show-current)
   Latest commit: $(git rev-parse HEAD)
   Repository size: $(du -sh .git | cut -f1)
   INFO
   
   echo "Backup created at: $BACKUP_PATH"
   EOF
   
   chmod +x backup_repo.sh
   
   # Create backup
   ./backup_repo.sh
   ```

3. **Implement repository health monitoring:**
   ```bash
   cat > check_repo_health.sh << 'EOF'
   #!/bin/bash
   
   echo "Repository Health Check"
   echo "======================="
   echo "Date: $(date)"
   echo
   
   # Check for corruption
   echo "1. Checking for corruption..."
   if git fsck --quiet 2>/dev/null; then
       echo "   ✓ No corruption detected"
   else
       echo "   ✗ Corruption detected!"
       git fsck 2>&1 | head -10
   fi
   echo
   
   # Check repository size
   echo "2. Repository size analysis..."
   echo "   Total size: $(du -sh .git | cut -f1)"
   echo "   Object count: $(git count-objects | grep 'count' | cut -d' ' -f2)"
   echo "   Pack size: $(git count-objects -v | grep 'size-pack' | cut -d' ' -f2) KB"
   echo
   
   # Check for large files
   echo "3. Large files check..."
   LARGE_FILES=$(git rev-list --objects --all | git cat-file --batch-check='%(objecttype) %(objectname) %(objectsize) %(rest)' | awk '$1 == "blob" && $3 > 1048576 {print $4, $3}')
   if [ -n "$LARGE_FILES" ]; then
       echo "   ⚠ Large files found:"
       echo "$LARGE_FILES" | while read file size; do
           echo "     $file ($(($size / 1048576)) MB)"
       done
   else
       echo "   ✓ No large files detected"
   fi
   echo
   
   # Check branch status
   echo "4. Branch analysis..."
   echo "   Total branches: $(git branch -a | wc -l)"
   echo "   Merged branches: $(git branch --merged | grep -v '\*' | wc -l)"
   echo "   Unmerged branches: $(git branch --no-merged | wc -l)"
   echo
   
   # Check for potential issues
   echo "5. Potential issues..."
   
   # Check for secrets in history
   if git log --all -S "SECRET_KEY" --oneline | grep -q .; then
       echo "   ⚠ Potential secrets found in history"
   else
       echo "   ✓ No obvious secrets in history"
   fi
   
   # Check for very large commits
   LARGE_COMMITS=$(git rev-list --all --pretty=format:"%H %s" | grep -v "^commit" | while read commit; do
       size=$(git cat-file -s $(echo $commit | cut -d' ' -f1) 2>/dev/null || echo 0)
       if [ $size -gt 100000 ]; then
           echo $commit
       fi
   done)
   
   if [ -n "$LARGE_COMMITS" ]; then
       echo "   ⚠ Large commits detected"
   else
       echo "   ✓ No unusually large commits"
   fi
   
   echo
   echo "Health check completed."
   EOF
   
   chmod +x check_repo_health.sh
   
   # Run health check
   ./check_repo_health.sh
   ```

### Step 7: Advanced Recovery Scenarios

1. **Simulate and recover from refs corruption:**
   ```bash
   # Backup current refs
   cp -r .git/refs .git/refs.backup
   
   # Simulate refs corruption
   echo "corrupted" > .git/refs/heads/main
   
   # Try to use git (will fail)
   git log --oneline 2>&1 || echo "Repository appears corrupted"
   
   # Recover using reflog
   MAIN_SHA=$(git reflog --all | grep "refs/heads/main" | head -1 | awk '{print $1}')
   if [ -n "$MAIN_SHA" ]; then
       echo $MAIN_SHA > .git/refs/heads/main
       echo "Recovered main branch reference"
   fi
   
   # Verify recovery
   git log --oneline -5
   ```

2. **Recover from index corruption:**
   ```bash
   # Simulate index corruption
   dd if=/dev/random of=.git/index bs=1024 count=1 2>/dev/null
   
   # Try git command (will fail)
   git status 2>&1 || echo "Index corrupted"
   
   # Recover by resetting index
   git read-tree HEAD
   
   # Verify recovery
   git status
   ```

3. **Recover commits from loose objects:**
   ```bash
   # Find all loose objects
   find .git/objects -type f -name "*.tmp" -delete 2>/dev/null || true
   find .git/objects -type f -not -path "*pack*" | while read obj; do
       sha=$(echo $obj | sed 's|.git/objects/||' | sed 's|/||')
       if [ ${#sha} -eq 40 ]; then
           type=$(git cat-file -t $sha 2>/dev/null || echo "invalid")
           if [ "$type" = "commit" ]; then
               echo "Found loose commit: $sha"
               git log --oneline $sha -1 2>/dev/null || echo "  (unreachable)"
           fi
       fi
   done
   ```

## Verification Steps

1. **Verify all recovery operations:**
   ```bash
   # Check repository integrity
   git fsck --full
   
   # Verify cleaned history
   git log --oneline --graph
   
   # Check that secrets are removed
   git log --all --grep="SECRET" | wc -l
   
   # Verify large files are removed
   git rev-list --objects --all | git cat-file --batch-check='%(objecttype) %(objectname) %(objectsize) %(rest)' | awk '$1 == "blob" && $3 > 1048576' | wc -l
   
   # Test application still works
   python main.py
   ```

2. **Run final health check:**
   ```bash
   ./check_repo_health.sh
   ```

3. **Document recovery procedures:**
   ```bash
   cat > RECOVERY_PROCEDURES.md << 'EOF'
   # Git Recovery Procedures
   
   ## Quick Recovery Commands
   
   ### Find Lost Commits
   ```bash
   git reflog --all
   git fsck --dangling
   ```
   
   ### Recover Deleted Branch
   ```bash
   git reflog | grep "branch-name"
   git branch recovered-branch <sha>
   ```
   
   ### Remove Large Files from History
   ```bash
   git filter-branch --index-filter 'git rm --cached --ignore-unmatch large-file' HEAD
   ```
   
   ### Fix Corrupted Index
   ```bash
   rm .git/index
   git read-tree HEAD
   git checkout -- .
   ```
   
   ### Repository Health Check
   ```bash
   git fsck --full
   git gc --aggressive --prune=now
   ```
   
   ## Emergency Contacts
   - Git Expert: expert@company.com
   - Backup Location: /backups/git-repositories/
   - Documentation: https://git-scm.com/docs
   EOF
   
   git add RECOVERY_PROCEDURES.md backup_repo.sh check_repo_health.sh
   git commit -m "docs: add comprehensive Git recovery procedures and tools"
   ```

## Expected Results

After completing this exercise, you should have:

- ✅ Skills to diagnose and fix Git repository corruption
- ✅ Experience recovering lost commits and branches
- ✅ Knowledge of cleaning sensitive data from Git history
- ✅ Ability to resolve complex merge conflicts
- ✅ Understanding of Git internals for troubleshooting
- ✅ Tools and procedures for repository maintenance
- ✅ Recovery procedures documented for team use

## Common Git Disasters and Solutions

### Disaster: Accidentally deleted important branch
**Solution**: 
```bash
git reflog | grep "branch-name"
git branch recovered-branch <sha-from-reflog>
```

### Disaster: Pushed sensitive data to repository
**Solution**:
```bash
git filter-branch --index-filter 'git rm --cached --ignore-unmatch sensitive-file' --all
# Force push to update remote (dangerous!)
git push --force-with-lease
```

### Disaster: Repository won't accept pushes (refs corruption)
**Solution**:
```bash
git remote prune origin
git gc --aggressive
git push --force-with-lease
```

### Disaster: Merge created broken state
**Solution**:
```bash
git reflog
git reset --hard HEAD@{n}  # where n is before the bad merge
```

### Disaster: Lost work due to hard reset
**Solution**:
```bash
git reflog
git cherry-pick <lost-commit-sha>
```

## Git Forensics Techniques

### Investigate Security Breaches
1. **Find who introduced specific changes:**
   ```bash
   git log -S "suspicious-code" --source --all
   git blame file.txt
   ```

2. **Track file history across renames:**
   ```bash
   git log --follow --patch -- file.txt
   ```

3. **Find when files were deleted:**
   ```bash
   git log --diff-filter=D --summary
   ```

### Performance Investigation
1. **Find repository bottlenecks:**
   ```bash
   git count-objects -v
   git verify-pack -v .git/objects/pack/*.idx | sort -k 3 -n | tail -10
   ```

2. **Analyze commit patterns:**
   ```bash
   git log --format="%an" | sort | uniq -c | sort -rn
   git log --since="1 month ago" --oneline | wc -l
   ```

## Repository Maintenance Best Practices

### Regular Maintenance
1. **Weekly maintenance routine:**
   ```bash
   git gc --auto
   git prune --expire="2 weeks ago"
   git repack -a -d
   ```

2. **Monthly health checks:**
   ```bash
   git fsck --full
   ./check_repo_health.sh
   git remote prune origin
   ```

3. **Quarterly cleanup:**
   ```bash
   git reflog expire --expire=90.days.ago --all
   git gc --aggressive --prune=now
   ```

### Prevention Strategies
1. **Use pre-commit hooks** to prevent problems
2. **Regular backups** of critical repositories
3. **Monitor repository size** and file additions
4. **Train team** on Git best practices
5. **Document procedures** for common scenarios

## Extension Challenges

1. **Advanced Recovery Scripts**: Create automated recovery tools
2. **Custom Git Commands**: Build specialized Git aliases for common operations  
3. **Repository Analytics**: Create detailed repository analysis tools
4. **Disaster Simulation**: Practice with more complex corruption scenarios

## Assessment Checklist

- [ ] Can diagnose repository corruption using Git tools
- [ ] Successfully recovered lost commits from reflog
- [ ] Cleaned sensitive data from repository history
- [ ] Resolved complex multi-file merge conflicts
- [ ] Fixed corrupted Git references and index
- [ ] Created comprehensive backup and recovery procedures
- [ ] Understands Git internals enough to troubleshoot effectively
- [ ] Can perform repository forensics and investigation
- [ ] Has documented recovery procedures for team use
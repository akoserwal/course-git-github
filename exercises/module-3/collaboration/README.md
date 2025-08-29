# Exercise 3.2: Collaboration Workflows

**Objective**: Master team collaboration patterns, conflict resolution, and distributed development workflows.

**Estimated Time**: 70 minutes

**Prerequisites**: 
- Completed Exercise 3.1 (Remote Repositories)
- Understanding of push/pull workflows
- GitHub account with repository access

## Learning Goals

By completing this exercise, you will:
- Practice realistic team collaboration scenarios
- Handle multiple contributor workflows
- Resolve complex merge conflicts from different developers
- Understand code review processes
- Experience distributed development challenges
- Learn collaboration best practices

## Step-by-Step Instructions

### Step 1: Set Up Team Collaboration Project

1. **Create a Python web service project:**
   ```bash
   mkdir task-manager-api
   cd task-manager-api
   git init
   ```

2. **Set up the initial project structure:**
   ```python
   # app.py - Main Flask application
   """
   Task Manager API - Collaboration Exercise
   Demonstrates Git workflows in team development.
   """
   
   from flask import Flask, request, jsonify
   from datetime import datetime
   import uuid
   import json
   import os
   
   app = Flask(__name__)
   
   class TaskManager:
       """Core task management functionality."""
       
       def __init__(self):
           self.tasks = []
           self.load_tasks()
       
       def load_tasks(self):
           """Load tasks from JSON file if it exists."""
           if os.path.exists('tasks.json'):
               try:
                   with open('tasks.json', 'r') as f:
                       self.tasks = json.load(f)
               except (json.JSONDecodeError, FileNotFoundError):
                   self.tasks = []
       
       def save_tasks(self):
           """Save tasks to JSON file."""
           try:
               with open('tasks.json', 'w') as f:
                   json.dump(self.tasks, f, indent=2)
           except Exception as e:
               print(f"Error saving tasks: {e}")
       
       def create_task(self, title, description="", priority="medium"):
           """Create a new task."""
           task = {
               'id': str(uuid.uuid4()),
               'title': title,
               'description': description,
               'priority': priority,
               'status': 'pending',
               'created_at': datetime.now().isoformat(),
               'updated_at': datetime.now().isoformat()
           }
           self.tasks.append(task)
           self.save_tasks()
           return task
       
       def get_tasks(self, status=None):
           """Get all tasks or filter by status."""
           if status:
               return [task for task in self.tasks if task['status'] == status]
           return self.tasks
       
       def get_task(self, task_id):
           """Get a specific task by ID."""
           for task in self.tasks:
               if task['id'] == task_id:
                   return task
           return None
       
       def update_task(self, task_id, **kwargs):
           """Update a task."""
           task = self.get_task(task_id)
           if task:
               for key, value in kwargs.items():
                   if key in ['title', 'description', 'priority', 'status']:
                       task[key] = value
               task['updated_at'] = datetime.now().isoformat()
               self.save_tasks()
               return task
           return None
       
       def delete_task(self, task_id):
           """Delete a task."""
           task = self.get_task(task_id)
           if task:
               self.tasks.remove(task)
               self.save_tasks()
               return True
           return False
   
   # Global task manager instance
   task_manager = TaskManager()
   
   @app.route('/health')
   def health_check():
       """Health check endpoint."""
       return jsonify({
           'status': 'healthy',
           'service': 'Task Manager API',
           'version': '1.0.0',
           'timestamp': datetime.now().isoformat()
       })
   
   @app.route('/api/tasks', methods=['GET'])
   def get_tasks():
       """Get all tasks or filter by status."""
       status = request.args.get('status')
       tasks = task_manager.get_tasks(status)
       return jsonify({
           'tasks': tasks,
           'count': len(tasks),
           'timestamp': datetime.now().isoformat()
       })
   
   @app.route('/api/tasks', methods=['POST'])
   def create_task():
       """Create a new task."""
       try:
           data = request.get_json()
           title = data.get('title')
           description = data.get('description', '')
           priority = data.get('priority', 'medium')
           
           if not title:
               return jsonify({'error': 'Title is required'}), 400
           
           task = task_manager.create_task(title, description, priority)
           return jsonify({
               'message': 'Task created successfully',
               'task': task
           }), 201
           
       except Exception as e:
           return jsonify({'error': str(e)}), 400
   
   @app.route('/api/tasks/<task_id>', methods=['GET'])
   def get_task(task_id):
       """Get a specific task."""
       task = task_manager.get_task(task_id)
       if task:
           return jsonify({'task': task})
       return jsonify({'error': 'Task not found'}), 404
   
   @app.route('/api/tasks/<task_id>', methods=['PUT'])
   def update_task(task_id):
       """Update a task."""
       try:
           data = request.get_json()
           task = task_manager.update_task(task_id, **data)
           
           if task:
               return jsonify({
                   'message': 'Task updated successfully',
                   'task': task
               })
           return jsonify({'error': 'Task not found'}), 404
           
       except Exception as e:
           return jsonify({'error': str(e)}), 400
   
   @app.route('/api/tasks/<task_id>', methods=['DELETE'])
   def delete_task(task_id):
       """Delete a task."""
       if task_manager.delete_task(task_id):
           return jsonify({'message': 'Task deleted successfully'})
       return jsonify({'error': 'Task not found'}), 404
   
   if __name__ == '__main__':
       app.run(debug=True, host='0.0.0.0', port=5000)
   ```

3. **Create supporting files:**
   ```python
   # models.py
   """
   Data models for task manager.
   """
   
   from datetime import datetime
   from enum import Enum
   
   class TaskStatus(Enum):
       PENDING = "pending"
       IN_PROGRESS = "in_progress"
       COMPLETED = "completed"
       CANCELLED = "cancelled"
   
   class TaskPriority(Enum):
       LOW = "low"
       MEDIUM = "medium"
       HIGH = "high"
       URGENT = "urgent"
   
   class Task:
       """Task model with validation."""
       
       def __init__(self, title, description="", priority=TaskPriority.MEDIUM):
           self.title = title
           self.description = description
           self.priority = priority
           self.status = TaskStatus.PENDING
           self.created_at = datetime.now()
           self.updated_at = datetime.now()
       
       def to_dict(self):
           """Convert task to dictionary."""
           return {
               'title': self.title,
               'description': self.description,
               'priority': self.priority.value,
               'status': self.status.value,
               'created_at': self.created_at.isoformat(),
               'updated_at': self.updated_at.isoformat()
           }
       
       def update(self, **kwargs):
           """Update task fields."""
           for key, value in kwargs.items():
               if hasattr(self, key):
                   setattr(self, key, value)
           self.updated_at = datetime.now()
   ```

   ```python
   # requirements.txt
   Flask==2.3.3
   pytest==7.4.2
   requests==2.31.0
   python-dotenv==1.0.0
   ```

   ```python
   # config.py
   """
   Configuration for task manager API.
   """
   
   import os
   
   class Config:
       SECRET_KEY = os.environ.get('SECRET_KEY') or 'task-manager-secret'
       DEBUG = False
       TESTING = False
       
       # Database settings
       DATABASE_URL = os.environ.get('DATABASE_URL') or 'tasks.json'
       
       # API settings
       API_VERSION = '1.0'
       MAX_TASKS_PER_USER = 1000
       
   class DevelopmentConfig(Config):
       DEBUG = True
       
   class TestingConfig(Config):
       TESTING = True
       DATABASE_URL = 'test_tasks.json'
       
   class ProductionConfig(Config):
       DEBUG = False
   
   config = {
       'development': DevelopmentConfig,
       'testing': TestingConfig,
       'production': ProductionConfig,
       'default': DevelopmentConfig
   }
   ```

   ```bash
   # .gitignore
   __pycache__/
   *.pyc
   *.pyo
   .env
   venv/
   env/
   .pytest_cache/
   instance/
   .coverage
   htmlcov/
   tasks.json
   test_tasks.json
   *.log
   .DS_Store
   ```

4. **Initial commit and GitHub setup:**
   ```bash
   git add .
   git commit -m "Initial task manager API with basic CRUD operations"
   
   # Create GitHub repository and push
   # (Replace with your actual GitHub username)
   git remote add origin git@github.com:yourusername/task-manager-api.git
   git branch -M main
   git push -u origin main
   ```

### Step 2: Simulate Team Member 1 - Authentication Feature

1. **Clone as first team member:**
   ```bash
   cd ..
   git clone git@github.com:yourusername/task-manager-api.git team-member-1
   cd team-member-1
   ```

2. **Create feature branch for authentication:**
   ```bash
   git checkout -b feature/user-authentication
   ```

3. **Add authentication system:**
   ```python
   # auth.py
   """
   Authentication system for task manager.
   """
   
   import jwt
   import hashlib
   from datetime import datetime, timedelta
   from functools import wraps
   from flask import request, jsonify
   
   class UserManager:
       """Simple user management system."""
       
       def __init__(self):
           self.users = {}
           self.sessions = {}
       
       def create_user(self, username, password, email):
           """Create a new user."""
           if username in self.users:
               raise ValueError("Username already exists")
           
           password_hash = hashlib.sha256(password.encode()).hexdigest()
           user = {
               'id': len(self.users) + 1,
               'username': username,
               'password_hash': password_hash,
               'email': email,
               'created_at': datetime.now().isoformat(),
               'is_active': True
           }
           self.users[username] = user
           return user
       
       def authenticate(self, username, password):
           """Authenticate a user."""
           user = self.users.get(username)
           if not user or not user['is_active']:
               return None
           
           password_hash = hashlib.sha256(password.encode()).hexdigest()
           if user['password_hash'] == password_hash:
               return user
           return None
       
       def generate_token(self, user):
           """Generate JWT token for user."""
           payload = {
               'user_id': user['id'],
               'username': user['username'],
               'exp': datetime.utcnow() + timedelta(hours=24)
           }
           return jwt.encode(payload, 'secret-key', algorithm='HS256')
       
       def verify_token(self, token):
           """Verify JWT token."""
           try:
               payload = jwt.decode(token, 'secret-key', algorithms=['HS256'])
               username = payload['username']
               return self.users.get(username)
           except jwt.ExpiredSignatureError:
               return None
           except jwt.InvalidTokenError:
               return None
   
   # Global user manager
   user_manager = UserManager()
   
   def require_auth(f):
       """Decorator to require authentication."""
       @wraps(f)
       def decorated(*args, **kwargs):
           token = request.headers.get('Authorization')
           if not token:
               return jsonify({'error': 'No token provided'}), 401
           
           if token.startswith('Bearer '):
               token = token[7:]
           
           user = user_manager.verify_token(token)
           if not user:
               return jsonify({'error': 'Invalid token'}), 401
           
           request.current_user = user
           return f(*args, **kwargs)
       
       return decorated
   ```

4. **Update main app with authentication:**
   ```python
   # Add to app.py imports:
   from auth import user_manager, require_auth
   
   # Add authentication routes:
   @app.route('/api/auth/register', methods=['POST'])
   def register():
       """Register a new user."""
       try:
           data = request.get_json()
           username = data.get('username')
           password = data.get('password')
           email = data.get('email')
           
           if not all([username, password, email]):
               return jsonify({'error': 'Username, password, and email required'}), 400
           
           user = user_manager.create_user(username, password, email)
           token = user_manager.generate_token(user)
           
           return jsonify({
               'message': 'User created successfully',
               'user': {
                   'id': user['id'],
                   'username': user['username'],
                   'email': user['email']
               },
               'token': token
           }), 201
           
       except ValueError as e:
           return jsonify({'error': str(e)}), 400
       except Exception as e:
           return jsonify({'error': 'Registration failed'}), 500
   
   @app.route('/api/auth/login', methods=['POST'])
   def login():
       """Login user."""
       try:
           data = request.get_json()
           username = data.get('username')
           password = data.get('password')
           
           if not username or not password:
               return jsonify({'error': 'Username and password required'}), 400
           
           user = user_manager.authenticate(username, password)
           if not user:
               return jsonify({'error': 'Invalid credentials'}), 401
           
           token = user_manager.generate_token(user)
           
           return jsonify({
               'message': 'Login successful',
               'user': {
                   'id': user['id'],
                   'username': user['username'],
                   'email': user['email']
               },
               'token': token
           })
           
       except Exception as e:
           return jsonify({'error': 'Login failed'}), 500
   
   # Update existing routes to require authentication
   # Add @require_auth decorator to task routes
   ```

5. **Add authentication to task routes:**
   ```python
   # Update task routes in app.py:
   @app.route('/api/tasks', methods=['GET'])
   @require_auth
   def get_tasks():
       # existing code...
   
   @app.route('/api/tasks', methods=['POST'])
   @require_auth
   def create_task():
       # existing code...
   
   # etc. for other task routes
   ```

6. **Commit and push authentication feature:**
   ```bash
   git add .
   git commit -m "Add user authentication system with JWT tokens"
   git push origin feature/user-authentication
   ```

### Step 3: Simulate Team Member 2 - Task Categories

1. **Clone as second team member:**
   ```bash
   cd ..
   git clone git@github.com:yourusername/task-manager-api.git team-member-2
   cd team-member-2
   ```

2. **Create feature branch for categories:**
   ```bash
   git checkout -b feature/task-categories
   ```

3. **Add category management:**
   ```python
   # categories.py
   """
   Task category management system.
   """
   
   import json
   import os
   from datetime import datetime
   
   class CategoryManager:
       """Manage task categories."""
       
       def __init__(self):
           self.categories = []
           self.load_categories()
       
       def load_categories(self):
           """Load categories from JSON file."""
           if os.path.exists('categories.json'):
               try:
                   with open('categories.json', 'r') as f:
                       self.categories = json.load(f)
               except (json.JSONDecodeError, FileNotFoundError):
                   self.categories = self._get_default_categories()
           else:
               self.categories = self._get_default_categories()
               self.save_categories()
       
       def _get_default_categories(self):
           """Get default categories."""
           return [
               {
                   'id': 'work',
                   'name': 'Work',
                   'description': 'Work-related tasks',
                   'color': '#007bff',
                   'created_at': datetime.now().isoformat()
               },
               {
                   'id': 'personal',
                   'name': 'Personal',
                   'description': 'Personal tasks and reminders',
                   'color': '#28a745',
                   'created_at': datetime.now().isoformat()
               },
               {
                   'id': 'urgent',
                   'name': 'Urgent',
                   'description': 'High priority urgent tasks',
                   'color': '#dc3545',
                   'created_at': datetime.now().isoformat()
               }
           ]
       
       def save_categories(self):
           """Save categories to JSON file."""
           try:
               with open('categories.json', 'w') as f:
                   json.dump(self.categories, f, indent=2)
           except Exception as e:
               print(f"Error saving categories: {e}")
       
       def get_categories(self):
           """Get all categories."""
           return self.categories
       
       def get_category(self, category_id):
           """Get category by ID."""
           for category in self.categories:
               if category['id'] == category_id:
                   return category
           return None
       
       def create_category(self, category_id, name, description="", color="#6c757d"):
           """Create a new category."""
           if self.get_category(category_id):
               raise ValueError("Category ID already exists")
           
           category = {
               'id': category_id,
               'name': name,
               'description': description,
               'color': color,
               'created_at': datetime.now().isoformat()
           }
           self.categories.append(category)
           self.save_categories()
           return category
       
       def update_category(self, category_id, **kwargs):
           """Update a category."""
           category = self.get_category(category_id)
           if category:
               for key, value in kwargs.items():
                   if key in ['name', 'description', 'color']:
                       category[key] = value
               category['updated_at'] = datetime.now().isoformat()
               self.save_categories()
               return category
           return None
       
       def delete_category(self, category_id):
           """Delete a category."""
           category = self.get_category(category_id)
           if category:
               self.categories.remove(category)
               self.save_categories()
               return True
           return False
   
   # Global category manager
   category_manager = CategoryManager()
   ```

4. **Update task model to support categories:**
   ```python
   # Update TaskManager class in app.py to include categories
   def create_task(self, title, description="", priority="medium", category_id=None):
       """Create a new task with category support."""
       task = {
           'id': str(uuid.uuid4()),
           'title': title,
           'description': description,
           'priority': priority,
           'category_id': category_id,
           'status': 'pending',
           'created_at': datetime.now().isoformat(),
           'updated_at': datetime.now().isoformat()
       }
       self.tasks.append(task)
       self.save_tasks()
       return task
   
   def get_tasks_by_category(self, category_id):
       """Get tasks by category."""
       return [task for task in self.tasks if task.get('category_id') == category_id]
   ```

5. **Add category API routes:**
   ```python
   # Add to app.py:
   from categories import category_manager
   
   @app.route('/api/categories', methods=['GET'])
   def get_categories():
       """Get all categories."""
       categories = category_manager.get_categories()
       return jsonify({
           'categories': categories,
           'count': len(categories)
       })
   
   @app.route('/api/categories', methods=['POST'])
   def create_category():
       """Create a new category."""
       try:
           data = request.get_json()
           category_id = data.get('id')
           name = data.get('name')
           description = data.get('description', '')
           color = data.get('color', '#6c757d')
           
           if not category_id or not name:
               return jsonify({'error': 'Category ID and name are required'}), 400
           
           category = category_manager.create_category(category_id, name, description, color)
           return jsonify({
               'message': 'Category created successfully',
               'category': category
           }), 201
           
       except ValueError as e:
           return jsonify({'error': str(e)}), 400
       except Exception as e:
           return jsonify({'error': str(e)}), 500
   
   @app.route('/api/categories/<category_id>/tasks', methods=['GET'])
   def get_category_tasks(category_id):
       """Get tasks for a specific category."""
       tasks = task_manager.get_tasks_by_category(category_id)
       category = category_manager.get_category(category_id)
       
       return jsonify({
           'category': category,
           'tasks': tasks,
           'count': len(tasks)
       })
   ```

6. **Update .gitignore for categories:**
   ```bash
   # Add to .gitignore
   categories.json
   ```

7. **Commit and push categories feature:**
   ```bash
   git add .
   git commit -m "Add task categories system with color coding and management"
   git push origin feature/task-categories
   ```

### Step 4: Create Merge Conflicts

1. **Both team members modify the same files:**
   ```bash
   # In team-member-1 directory, make conflicting changes to app.py
   cd ../team-member-1
   git checkout feature/user-authentication
   
   # Modify the health check endpoint
   ```

   ```python
   # In app.py, update health_check function:
   @app.route('/health')
   def health_check():
       """Enhanced health check with authentication status."""
       return jsonify({
           'status': 'healthy',
           'service': 'Task Manager API with Authentication',
           'version': '2.0.0',
           'features': ['authentication', 'jwt_tokens', 'user_management'],
           'auth_enabled': True,
           'timestamp': datetime.now().isoformat()
       })
   ```

2. **Meanwhile, team member 2 also modifies health check:**
   ```bash
   cd ../team-member-2
   git checkout feature/task-categories
   
   # Make different changes to the same function
   ```

   ```python
   # In app.py, update health_check function differently:
   @app.route('/health')
   def health_check():
       """Enhanced health check with category information."""
       return jsonify({
           'status': 'healthy',
           'service': 'Task Manager API with Categories',
           'version': '1.5.0',
           'features': ['task_categories', 'color_coding', 'category_management'],
           'categories_enabled': True,
           'default_categories': len(category_manager.get_categories()),
           'timestamp': datetime.now().isoformat()
       })
   ```

3. **Commit conflicting changes:**
   ```bash
   # Team member 1
   cd ../team-member-1
   git add app.py
   git commit -m "Update health check with authentication features"
   git push origin feature/user-authentication
   
   # Team member 2
   cd ../team-member-2
   git add app.py
   git commit -m "Update health check with category features"
   git push origin feature/task-categories
   ```

### Step 5: Merge and Resolve Conflicts

1. **Create pull requests and attempt merge:**
   ```bash
   # In original repository
   cd ../task-manager-api
   git fetch origin
   
   # Merge first feature
   git checkout main
   git merge origin/feature/user-authentication
   ```

2. **Attempt to merge second feature (will create conflicts):**
   ```bash
   git merge origin/feature/task-categories
   # This will create merge conflicts
   ```

3. **Examine and resolve conflicts:**
   ```bash
   git status
   # Shows conflicted files
   
   git diff
   # Shows conflict details
   ```

4. **Resolve conflicts by combining both features:**
   ```python
   # Edit app.py to resolve conflicts:
   @app.route('/health')
   def health_check():
       """Comprehensive health check with all features."""
       return jsonify({
           'status': 'healthy',
           'service': 'Task Manager API',
           'version': '2.0.0',
           'features': [
               'authentication', 
               'jwt_tokens', 
               'user_management',
               'task_categories', 
               'color_coding', 
               'category_management'
           ],
           'auth_enabled': True,
           'categories_enabled': True,
           'default_categories': len(category_manager.get_categories()) if 'category_manager' in globals() else 0,
           'timestamp': datetime.now().isoformat()
       })
   ```

5. **Test the resolution and complete merge:**
   ```bash
   # Test the application
   python app.py
   # Verify both authentication and categories work
   
   git add .
   git commit -m "Merge authentication and categories features
   
   Resolved conflicts by:
   - Combining health check information from both features
   - Integrating authentication and category systems
   - Maintaining compatibility between all components"
   
   git push origin main
   ```

### Step 6: Advanced Collaboration Scenarios

1. **Simulate urgent hotfix while features are in development:**
   ```bash
   # Create hotfix branch from main
   git checkout main
   git checkout -b hotfix/security-patch
   ```

2. **Add security improvements:**
   ```python
   # Add security validation to auth.py
   import re
   
   def validate_password(password):
       """Validate password strength."""
       if len(password) < 8:
           return False, "Password must be at least 8 characters"
       if not re.search(r'[A-Z]', password):
           return False, "Password must contain uppercase letter"
       if not re.search(r'[a-z]', password):
           return False, "Password must contain lowercase letter"
       if not re.search(r'[0-9]', password):
           return False, "Password must contain number"
       return True, "Password is valid"
   
   # Update create_user method in UserManager:
   def create_user(self, username, password, email):
       """Create a new user with password validation."""
       if username in self.users:
           raise ValueError("Username already exists")
       
       # Validate email format
       email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
       if not re.match(email_pattern, email):
           raise ValueError("Invalid email format")
       
       # Validate password
       is_valid, message = validate_password(password)
       if not is_valid:
           raise ValueError(message)
       
       password_hash = hashlib.sha256(password.encode()).hexdigest()
       user = {
           'id': len(self.users) + 1,
           'username': username,
           'password_hash': password_hash,
           'email': email,
           'created_at': datetime.now().isoformat(),
           'is_active': True
       }
       self.users[username] = user
       return user
   ```

3. **Apply hotfix to all active branches:**
   ```bash
   git add .
   git commit -m "Hotfix: Add password validation and email verification"
   
   # Merge hotfix to main
   git checkout main
   git merge --no-ff hotfix/security-patch
   git tag v2.0.1
   
   # Apply hotfix to active feature branches
   cd ../team-member-1
   git fetch origin
   git checkout feature/user-authentication
   git merge origin/main
   # Resolve any conflicts
   
   cd ../team-member-2
   git fetch origin
   git checkout feature/task-categories
   git merge origin/main
   # Resolve any conflicts
   ```

### Step 7: Team Synchronization

1. **Practice team synchronization workflow:**
   ```bash
   # All team members pull latest changes
   cd ../task-manager-api
   git pull origin main
   
   cd ../team-member-1
   git checkout main
   git pull origin main
   
   cd ../team-member-2
   git checkout main
   git pull origin main
   ```

2. **Create comprehensive integration tests:**
   ```python
   # tests/test_integration.py
   """
   Integration tests for task manager API.
   """
   
   import pytest
   import json
   from app import app, task_manager, user_manager, category_manager
   
   @pytest.fixture
   def client():
       app.config['TESTING'] = True
       with app.test_client() as client:
           yield client
   
   @pytest.fixture
   def auth_token(client):
       """Get authentication token for testing."""
       # Register test user
       response = client.post('/api/auth/register', 
           json={
               'username': 'testuser',
               'password': 'TestPass123',
               'email': 'test@example.com'
           })
       data = json.loads(response.data)
       return data['token']
   
   def test_full_workflow(client, auth_token):
       """Test complete task management workflow."""
       headers = {'Authorization': f'Bearer {auth_token}'}
       
       # Create category
       response = client.post('/api/categories',
           json={
               'id': 'test_category',
               'name': 'Test Category',
               'description': 'Testing purposes',
               'color': '#ff0000'
           },
           headers=headers)
       assert response.status_code == 201
       
       # Create task with category
       response = client.post('/api/tasks',
           json={
               'title': 'Test Task',
               'description': 'Test task description',
               'priority': 'high',
               'category_id': 'test_category'
           },
           headers=headers)
       assert response.status_code == 201
       task_data = json.loads(response.data)
       task_id = task_data['task']['id']
       
       # Get tasks by category
       response = client.get('/api/categories/test_category/tasks',
           headers=headers)
       assert response.status_code == 200
       category_tasks = json.loads(response.data)
       assert len(category_tasks['tasks']) == 1
       
       # Update task status
       response = client.put(f'/api/tasks/{task_id}',
           json={'status': 'completed'},
           headers=headers)
       assert response.status_code == 200
       
       # Verify task is completed
       response = client.get(f'/api/tasks/{task_id}',
           headers=headers)
       task_data = json.loads(response.data)
       assert task_data['task']['status'] == 'completed'
   ```

3. **Run comprehensive tests:**
   ```bash
   pip install pytest pytest-flask
   python -m pytest tests/ -v
   ```

## Verification Steps

1. **Test all integrated features:**
   ```bash
   python app.py
   # Test authentication, task management, and categories
   ```

2. **Verify collaboration history:**
   ```bash
   git log --oneline --graph --all
   # Should show merge history from multiple contributors
   ```

3. **Check branch cleanliness:**
   ```bash
   git branch -a
   # Should show proper branch management
   ```

## Expected Results

After completing this exercise, you should have:

- ✅ Experience with realistic team collaboration workflows
- ✅ Skills in handling merge conflicts from multiple contributors
- ✅ Understanding of feature branch integration
- ✅ Knowledge of hotfix deployment in collaborative environments
- ✅ Working task manager API with authentication and categories
- ✅ Comprehensive testing and integration practices

## Common Collaboration Issues and Solutions

### Issue: Merge conflicts in multiple files
**Solution**: Resolve conflicts systematically, test thoroughly after each resolution

### Issue: Feature branches getting out of sync
**Solution**: Regularly merge or rebase with main branch, communicate with team

### Issue: Conflicting design decisions
**Solution**: Establish coding standards and review processes early

### Issue: Lost changes during conflict resolution
**Solution**: Use `git stash` to save work, create backup branches

## Collaboration Best Practices

1. **Communication**: Keep team informed of changes and conflicts
2. **Small Commits**: Make focused commits that are easy to merge
3. **Regular Sync**: Pull from main frequently to avoid large conflicts
4. **Testing**: Run tests before pushing to catch integration issues
5. **Code Review**: Review each other's changes before merging

## Extension Challenges

1. **Automated Testing**: Set up CI/CD pipeline for automatic testing
2. **Code Review Process**: Practice pull request reviews
3. **Branch Protection**: Implement branch protection rules
4. **Conflict Prevention**: Establish file ownership and communication protocols

## Assessment Checklist

- [ ] Can handle merge conflicts from multiple contributors
- [ ] Understands team collaboration workflows
- [ ] Can integrate features from different developers
- [ ] Knows how to apply hotfixes across branches
- [ ] Maintains code quality during collaboration
- [ ] Has working integrated application with all features
- [ ] Demonstrates effective team communication practices
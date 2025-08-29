# Exercise 4.1: Advanced Git Workflows

**Objective**: Master advanced Git techniques including interactive rebase, cherry-picking, submodules, and complex merge strategies.

**Estimated Time**: 90 minutes

**Prerequisites**: 
- Completed all Module 1-3 exercises
- Strong understanding of branching and merging
- Experience with collaboration workflows

## Learning Goals

By completing this exercise, you will:
- Use interactive rebase to clean up commit history
- Practice cherry-picking commits between branches
- Understand Git submodules for managing dependencies
- Work with Git hooks for automation
- Handle complex merge scenarios and strategies
- Experience advanced Git configurations and optimizations

## Step-by-Step Instructions

### Step 1: Set Up Advanced Workflow Project

1. **Create a microservices project structure:**
   ```bash
   mkdir microservices-platform
   cd microservices-platform
   git init
   ```

2. **Set up the main platform repository:**
   ```python
   # platform.py - Main orchestration service
   """
   Microservices Platform - Advanced Git Workflows
   Demonstrates complex Git operations and best practices.
   """
   
   import json
   import subprocess
   import os
   import yaml
   from datetime import datetime
   from typing import Dict, List, Optional
   
   class ServiceManager:
       """Manage microservices lifecycle."""
       
       def __init__(self, config_file='services.yaml'):
           self.config_file = config_file
           self.services = self.load_services()
       
       def load_services(self) -> Dict:
           """Load service configuration."""
           if os.path.exists(self.config_file):
               with open(self.config_file, 'r') as f:
                   return yaml.safe_load(f) or {}
           return {}
       
       def save_services(self):
           """Save service configuration."""
           with open(self.config_file, 'w') as f:
               yaml.dump(self.services, f, indent=2)
       
       def register_service(self, name: str, config: Dict):
           """Register a new service."""
           self.services[name] = {
               **config,
               'registered_at': datetime.now().isoformat(),
               'status': 'registered'
           }
           self.save_services()
           print(f"Service {name} registered successfully")
       
       def start_service(self, name: str) -> bool:
           """Start a service."""
           if name not in self.services:
               print(f"Service {name} not found")
               return False
           
           service = self.services[name]
           try:
               # Simulate service startup
               print(f"Starting service {name} on port {service.get('port', 'unknown')}")
               service['status'] = 'running'
               service['started_at'] = datetime.now().isoformat()
               self.save_services()
               return True
           except Exception as e:
               print(f"Failed to start service {name}: {e}")
               return False
       
       def stop_service(self, name: str) -> bool:
           """Stop a service."""
           if name not in self.services:
               print(f"Service {name} not found")
               return False
           
           service = self.services[name]
           service['status'] = 'stopped'
           service['stopped_at'] = datetime.now().isoformat()
           self.save_services()
           print(f"Service {name} stopped")
           return True
       
       def get_service_status(self, name: str) -> Optional[Dict]:
           """Get service status."""
           return self.services.get(name)
       
       def list_services(self) -> List[Dict]:
           """List all services."""
           return [
               {
                   'name': name,
                   **config
               }
               for name, config in self.services.items()
           ]
       
       def health_check(self) -> Dict:
           """Perform health check on all services."""
           results = {}
           for name, service in self.services.items():
               if service.get('status') == 'running':
                   # Simulate health check
                   results[name] = {
                       'status': 'healthy',
                       'response_time': 50,  # ms
                       'last_check': datetime.now().isoformat()
                   }
               else:
                   results[name] = {
                       'status': 'unavailable',
                       'last_check': datetime.now().isoformat()
                   }
           return results
   
   class DeploymentManager:
       """Handle service deployments."""
       
       def __init__(self):
           self.deployment_history = []
       
       def deploy_service(self, service_name: str, version: str, environment: str):
           """Deploy a service to an environment."""
           deployment = {
               'service': service_name,
               'version': version,
               'environment': environment,
               'deployed_at': datetime.now().isoformat(),
               'status': 'deployed'
           }
           
           self.deployment_history.append(deployment)
           print(f"Deployed {service_name} v{version} to {environment}")
           return deployment
       
       def rollback_service(self, service_name: str, environment: str):
           """Rollback service to previous version."""
           # Find previous deployment
           deployments = [d for d in self.deployment_history 
                         if d['service'] == service_name and d['environment'] == environment]
           
           if len(deployments) < 2:
               print(f"No previous deployment found for {service_name} in {environment}")
               return None
           
           previous = deployments[-2]
           rollback = {
               'service': service_name,
               'version': previous['version'],
               'environment': environment,
               'deployed_at': datetime.now().isoformat(),
               'status': 'rollback',
               'rolled_back_from': deployments[-1]['version']
           }
           
           self.deployment_history.append(rollback)
           print(f"Rolled back {service_name} to v{previous['version']} in {environment}")
           return rollback
       
       def get_deployment_history(self, service_name: str = None) -> List[Dict]:
           """Get deployment history."""
           if service_name:
               return [d for d in self.deployment_history if d['service'] == service_name]
           return self.deployment_history
   
   if __name__ == '__main__':
       # Demo the platform
       service_manager = ServiceManager()
       deployment_manager = DeploymentManager()
       
       # Register sample services
       service_manager.register_service('user-service', {
           'port': 3001,
           'repository': 'git@github.com:company/user-service.git',
           'framework': 'flask'
       })
       
       service_manager.register_service('order-service', {
           'port': 3002,
           'repository': 'git@github.com:company/order-service.git',
           'framework': 'fastapi'
       })
       
       # Start services
       service_manager.start_service('user-service')
       service_manager.start_service('order-service')
       
       # Deploy services
       deployment_manager.deploy_service('user-service', '1.0.0', 'staging')
       deployment_manager.deploy_service('order-service', '1.0.0', 'staging')
       
       # Health check
       health = service_manager.health_check()
       print("Health Check Results:")
       for service, status in health.items():
           print(f"  {service}: {status['status']}")
   ```

3. **Create configuration files:**
   ```yaml
   # services.yaml
   user-service:
     port: 3001
     repository: "git@github.com:company/user-service.git"
     framework: "flask"
     registered_at: "2024-01-15T10:00:00"
     status: "registered"
   
   order-service:
     port: 3002
     repository: "git@github.com:company/order-service.git"
     framework: "fastapi"
     registered_at: "2024-01-15T10:00:00"
     status: "registered"
   ```

   ```python
   # requirements.txt
   PyYAML==6.0.1
   click==8.1.7
   pytest==7.4.2
   black==23.9.1
   flake8==6.1.0
   pre-commit==3.5.0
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
   .coverage
   htmlcov/
   *.log
   .DS_Store
   node_modules/
   .idea/
   .vscode/
   services.yaml
   deployment_history.json
   ```

4. **Initial commits with messy history (we'll clean this up):**
   ```bash
   git add platform.py requirements.txt .gitignore
   git commit -m "initial commit"
   
   echo "# Platform docs" > README.md
   git add README.md
   git commit -m "add readme"
   
   echo "TODO: implement logging" >> platform.py
   git add platform.py
   git commit -m "WIP: logging"
   
   echo "# More docs" >> README.md
   git add README.md
   git commit -m "update readme again"
   
   echo "# Fix typo" > CHANGELOG.md
   git add CHANGELOG.md
   git commit -m "fix typo in changelog"
   
   echo "import logging" >> platform.py
   git add platform.py
   git commit -m "actually add logging import"
   ```

### Step 2: Interactive Rebase to Clean History

1. **View the messy commit history:**
   ```bash
   git log --oneline
   # Should show 6 commits with poor commit messages and organization
   ```

2. **Use interactive rebase to clean up the last 5 commits:**
   ```bash
   git rebase -i HEAD~5
   ```

3. **In the interactive rebase editor, reorganize commits:**
   ```bash
   # Change the rebase file to:
   pick <commit1> initial commit
   squash <commit2> add readme
   squash <commit3> WIP: logging
   squash <commit4> update readme again
   reword <commit5> fix typo in changelog
   edit <commit6> actually add logging import
   ```

4. **During the rebase process:**
   ```bash
   # For the squash commits, create a clean commit message:
   # "Initial platform setup with documentation and logging foundation"
   
   # For the reword commit, change to:
   # "Add initial changelog for project tracking"
   
   # For the edit commit, add proper logging implementation:
   ```

   ```python
   # Update platform.py during the edit:
   import logging
   
   # Add at the beginning of the file after imports:
   logging.basicConfig(
       level=logging.INFO,
       format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
   )
   logger = logging.getLogger(__name__)
   
   # Update ServiceManager methods to use logging:
   def register_service(self, name: str, config: Dict):
       """Register a new service."""
       self.services[name] = {
           **config,
           'registered_at': datetime.now().isoformat(),
           'status': 'registered'
       }
       self.save_services()
       logger.info(f"Service {name} registered successfully")
       print(f"Service {name} registered successfully")
   ```

   ```bash
   git add platform.py
   git commit --amend -m "Add comprehensive logging system to platform services"
   git rebase --continue
   ```

5. **Verify the cleaned history:**
   ```bash
   git log --oneline
   # Should now show clean, logical commits
   ```

### Step 3: Cherry-Picking Between Branches

1. **Create experimental branches with different features:**
   ```bash
   git checkout -b feature/monitoring
   ```

2. **Add monitoring capability:**
   ```python
   # monitoring.py
   """
   Monitoring system for microservices platform.
   """
   
   import time
   import psutil
   from datetime import datetime
   from typing import Dict, List
   
   class SystemMonitor:
       """Monitor system resources and service performance."""
       
       def __init__(self):
           self.metrics_history = []
       
       def collect_system_metrics(self) -> Dict:
           """Collect current system metrics."""
           metrics = {
               'timestamp': datetime.now().isoformat(),
               'cpu_usage': psutil.cpu_percent(interval=1),
               'memory_usage': psutil.virtual_memory().percent,
               'disk_usage': psutil.disk_usage('/').percent,
               'network_connections': len(psutil.net_connections())
           }
           
           self.metrics_history.append(metrics)
           return metrics
       
       def get_service_metrics(self, service_name: str) -> Dict:
           """Get metrics for a specific service."""
           # Simulate service-specific metrics
           return {
               'service': service_name,
               'response_time': 45.2,
               'requests_per_minute': 120,
               'error_rate': 0.02,
               'timestamp': datetime.now().isoformat()
           }
       
       def check_alerts(self, metrics: Dict) -> List[Dict]:
           """Check for alert conditions."""
           alerts = []
           
           if metrics['cpu_usage'] > 80:
               alerts.append({
                   'type': 'high_cpu',
                   'severity': 'warning',
                   'value': metrics['cpu_usage'],
                   'threshold': 80
               })
           
           if metrics['memory_usage'] > 90:
               alerts.append({
                   'type': 'high_memory',
                   'severity': 'critical',
                   'value': metrics['memory_usage'],
                   'threshold': 90
               })
           
           return alerts
       
       def generate_report(self) -> Dict:
           """Generate monitoring report."""
           if not self.metrics_history:
               return {'error': 'No metrics collected'}
           
           recent_metrics = self.metrics_history[-10:]  # Last 10 entries
           
           return {
               'report_generated': datetime.now().isoformat(),
               'period': f"Last {len(recent_metrics)} measurements",
               'average_cpu': sum(m['cpu_usage'] for m in recent_metrics) / len(recent_metrics),
               'average_memory': sum(m['memory_usage'] for m in recent_metrics) / len(recent_metrics),
               'peak_cpu': max(m['cpu_usage'] for m in recent_metrics),
               'peak_memory': max(m['memory_usage'] for m in recent_metrics)
           }
   ```

3. **Commit monitoring feature:**
   ```bash
   git add monitoring.py
   git commit -m "Add system monitoring with metrics collection and alerting"
   ```

4. **Add configuration management on another branch:**
   ```bash
   git checkout main
   git checkout -b feature/config-management
   ```

   ```python
   # config_manager.py
   """
   Configuration management for microservices.
   """
   
   import json
   import os
   from typing import Dict, Any, Optional
   from datetime import datetime
   
   class ConfigManager:
       """Manage service configurations with versioning."""
       
       def __init__(self, config_dir='configs'):
           self.config_dir = config_dir
           os.makedirs(config_dir, exist_ok=True)
       
       def set_config(self, service_name: str, config: Dict[str, Any], version: str = None):
           """Set configuration for a service."""
           if version is None:
               version = datetime.now().strftime('%Y%m%d_%H%M%S')
           
           config_with_meta = {
               'version': version,
               'created_at': datetime.now().isoformat(),
               'service': service_name,
               'config': config
           }
           
           config_file = os.path.join(self.config_dir, f"{service_name}_{version}.json")
           with open(config_file, 'w') as f:
               json.dump(config_with_meta, f, indent=2)
           
           # Create/update latest symlink
           latest_file = os.path.join(self.config_dir, f"{service_name}_latest.json")
           if os.path.exists(latest_file):
               os.remove(latest_file)
           os.symlink(f"{service_name}_{version}.json", latest_file)
           
           return version
       
       def get_config(self, service_name: str, version: str = 'latest') -> Optional[Dict]:
           """Get configuration for a service."""
           if version == 'latest':
               config_file = os.path.join(self.config_dir, f"{service_name}_latest.json")
           else:
               config_file = os.path.join(self.config_dir, f"{service_name}_{version}.json")
           
           if not os.path.exists(config_file):
               return None
           
           with open(config_file, 'r') as f:
               return json.load(f)
       
       def list_versions(self, service_name: str) -> List[str]:
           """List all versions for a service."""
           versions = []
           for filename in os.listdir(self.config_dir):
               if filename.startswith(f"{service_name}_") and filename.endswith('.json'):
                   if not filename.endswith('_latest.json'):
                       version = filename[len(service_name)+1:-5]  # Remove prefix and .json
                       versions.append(version)
           return sorted(versions, reverse=True)
       
       def rollback_config(self, service_name: str, target_version: str):
           """Rollback configuration to a specific version."""
           config_data = self.get_config(service_name, target_version)
           if not config_data:
               raise ValueError(f"Version {target_version} not found for {service_name}")
           
           # Create new version with rollback info
           new_version = datetime.now().strftime('%Y%m%d_%H%M%S') + '_rollback'
           config_data['rollback_info'] = {
               'rolled_back_from': self.get_config(service_name, 'latest')['version'],
               'rolled_back_to': target_version,
               'rollback_time': datetime.now().isoformat()
           }
           
           return self.set_config(service_name, config_data['config'], new_version)
   ```

5. **Commit configuration management:**
   ```bash
   git add config_manager.py
   git commit -m "Add configuration management with versioning and rollback"
   
   # Add additional improvement
   echo "# Configuration docs" > docs/config.md
   git add docs/config.md
   git commit -m "Add configuration documentation"
   ```

6. **Cherry-pick specific commits to main:**
   ```bash
   git checkout main
   
   # Cherry-pick only the monitoring commit (not any others)
   git cherry-pick feature/monitoring
   
   # Cherry-pick only the config management commit (not the docs)
   git cherry-pick feature/config-management~1  # The commit before the docs
   ```

7. **Resolve any conflicts and verify:**
   ```bash
   git log --oneline
   # Should show the cherry-picked commits on main
   ```

### Step 4: Working with Git Submodules

1. **Create shared utility library as submodule:**
   ```bash
   # Create a separate repository for shared utilities
   cd ..
   mkdir platform-utils
   cd platform-utils
   git init
   ```

   ```python
   # utils.py
   """
   Shared utility functions for microservices platform.
   """
   
   import hashlib
   import uuid
   from datetime import datetime
   from typing import Any, Dict
   
   def generate_service_id(service_name: str) -> str:
       """Generate unique service ID."""
       timestamp = datetime.now().isoformat()
       content = f"{service_name}_{timestamp}_{uuid.uuid4()}"
       return hashlib.sha256(content.encode()).hexdigest()[:16]
   
   def validate_service_config(config: Dict[str, Any]) -> bool:
       """Validate service configuration."""
       required_fields = ['port', 'repository', 'framework']
       return all(field in config for field in required_fields)
   
   def format_metrics(metrics: Dict[str, Any]) -> str:
       """Format metrics for display."""
       lines = []
       for key, value in metrics.items():
           if isinstance(value, float):
               lines.append(f"{key}: {value:.2f}")
           else:
               lines.append(f"{key}: {value}")
       return "\n".join(lines)
   
   def calculate_service_hash(service_config: Dict[str, Any]) -> str:
       """Calculate hash of service configuration."""
       config_str = str(sorted(service_config.items()))
       return hashlib.md5(config_str.encode()).hexdigest()
   ```

   ```bash
   git add utils.py
   git commit -m "Add shared utility functions for platform services"
   
   # Create GitHub repository for utils
   gh repo create platform-utils --public --source=. --remote=origin --push
   ```

2. **Add utils as submodule to main project:**
   ```bash
   cd ../microservices-platform
   
   # Add submodule
   git submodule add git@github.com:yourusername/platform-utils.git shared/utils
   
   git commit -m "Add platform-utils as submodule for shared functionality"
   ```

3. **Update main platform to use submodule:**
   ```python
   # Update platform.py to use shared utilities
   import sys
   import os
   sys.path.append(os.path.join(os.path.dirname(__file__), 'shared', 'utils'))
   
   from utils import generate_service_id, validate_service_config, calculate_service_hash
   
   # Update ServiceManager.register_service method:
   def register_service(self, name: str, config: Dict):
       """Register a new service with validation."""
       if not validate_service_config(config):
           raise ValueError("Invalid service configuration")
       
       service_id = generate_service_id(name)
       config_hash = calculate_service_hash(config)
       
       self.services[name] = {
           'id': service_id,
           'config_hash': config_hash,
           **config,
           'registered_at': datetime.now().isoformat(),
           'status': 'registered'
       }
       self.save_services()
       logger.info(f"Service {name} registered with ID {service_id}")
       print(f"Service {name} registered successfully")
   ```

4. **Commit submodule integration:**
   ```bash
   git add platform.py
   git commit -m "Integrate shared utilities via submodule for service validation"
   ```

5. **Update submodule with new functionality:**
   ```bash
   cd shared/utils
   ```

   ```python
   # Add new function to utils.py
   def parse_service_logs(log_content: str) -> Dict[str, int]:
       """Parse service logs and extract metrics."""
       lines = log_content.split('\n')
       metrics = {
           'total_lines': len(lines),
           'error_count': sum(1 for line in lines if 'ERROR' in line),
           'warning_count': sum(1 for line in lines if 'WARNING' in line),
           'info_count': sum(1 for line in lines if 'INFO' in line)
       }
       return metrics
   ```

   ```bash
   git add utils.py
   git commit -m "Add log parsing utility for service metrics"
   git push origin main
   ```

6. **Update main project to use new submodule version:**
   ```bash
   cd ../../  # Back to main project root
   cd shared/utils
   git pull origin main
   cd ../../
   
   git add shared/utils
   git commit -m "Update utils submodule to include log parsing functionality"
   ```

### Step 5: Git Hooks for Automation

1. **Create pre-commit hook for code quality:**
   ```bash
   # Install pre-commit
   pip install pre-commit
   
   # Create .pre-commit-config.yaml
   cat > .pre-commit-config.yaml << 'EOF'
   repos:
     - repo: https://github.com/pre-commit/pre-commit-hooks
       rev: v4.4.0
       hooks:
         - id: trailing-whitespace
         - id: end-of-file-fixer
         - id: check-yaml
         - id: check-added-large-files
         - id: check-json
     
     - repo: https://github.com/psf/black
       rev: 23.9.1
       hooks:
         - id: black
           language_version: python3
     
     - repo: https://github.com/pycqa/flake8
       rev: 6.1.0
       hooks:
         - id: flake8
           args: [--max-line-length=100]
     
     - repo: local
       hooks:
         - id: pytest
           name: pytest
           entry: python -m pytest
           language: python
           types: [python]
           pass_filenames: false
           always_run: true
   EOF
   
   # Install the hooks
   pre-commit install
   ```

2. **Create custom post-commit hook:**
   ```bash
   cat > .git/hooks/post-commit << 'EOF'
   #!/bin/bash
   
   # Post-commit hook to log commit information
   echo "$(date): Commit $(git rev-parse HEAD) made by $(git config user.name)" >> .git/commit.log
   
   # Check if this is a merge commit
   if git rev-parse --verify HEAD^2 >/dev/null 2>&1; then
       echo "Merge commit detected - running additional checks"
       # Could trigger additional automation here
   fi
   
   # Notify about large files
   git show --name-only --pretty=format: HEAD | while read file; do
       if [ -f "$file" ]; then
           size=$(stat -f%z "$file" 2>/dev/null || stat -c%s "$file" 2>/dev/null)
           if [ "$size" -gt 1048576 ]; then  # 1MB
               echo "Warning: Large file committed: $file ($size bytes)"
           fi
       fi
   done
   EOF
   
   chmod +x .git/hooks/post-commit
   ```

3. **Create prepare-commit-msg hook for conventional commits:**
   ```bash
   cat > .git/hooks/prepare-commit-msg << 'EOF'
   #!/bin/bash
   
   # Prepare commit message hook to enforce conventional commit format
   
   COMMIT_MSG_FILE=$1
   COMMIT_SOURCE=$2
   
   # Skip if this is a merge commit
   if [ "$COMMIT_SOURCE" = "merge" ]; then
       exit 0
   fi
   
   # Skip if message already exists (amend, etc.)
   if [ -n "$COMMIT_SOURCE" ]; then
       exit 0
   fi
   
   # Add template if message is empty
   if [ ! -s "$COMMIT_MSG_FILE" ]; then
       cat > "$COMMIT_MSG_FILE" << 'TEMPLATE'
   # <type>(<scope>): <subject>
   #
   # <body>
   #
   # <footer>
   #
   # Type should be one of:
   # feat: A new feature
   # fix: A bug fix
   # docs: Documentation only changes
   # style: Changes that do not affect the meaning of the code
   # refactor: A code change that neither fixes a bug nor adds a feature
   # perf: A code change that improves performance
   # test: Adding missing tests or correcting existing tests
   # chore: Changes to the build process or auxiliary tools
   #
   # Subject should be imperative, lowercase, and no period at the end
   # Body should explain what and why (not how)
   # Footer should contain any breaking changes or closed issues
   TEMPLATE
   fi
   EOF
   
   chmod +x .git/hooks/prepare-commit-msg
   ```

4. **Test the hooks:**
   ```bash
   # Make a small change to test hooks
   echo "# Testing hooks" >> README.md
   git add README.md
   git commit -m "test: verify git hooks functionality"
   
   # Check that post-commit hook ran
   cat .git/commit.log
   ```

### Step 6: Advanced Merge Strategies

1. **Create complex merge scenario:**
   ```bash
   git checkout -b feature/complex-deployment
   ```

   ```python
   # deployment_strategies.py
   """
   Advanced deployment strategies for microservices.
   """
   
   import time
   from typing import List, Dict, Callable
   from datetime import datetime
   
   class DeploymentStrategy:
       """Base class for deployment strategies."""
       
       def deploy(self, service_name: str, version: str, replicas: int = 1):
           raise NotImplementedError
   
   class BlueGreenDeployment(DeploymentStrategy):
       """Blue-green deployment strategy."""
       
       def __init__(self):
           self.environments = {'blue': {}, 'green': {}}
           self.active_env = 'blue'
       
       def deploy(self, service_name: str, version: str, replicas: int = 1):
           """Deploy using blue-green strategy."""
           inactive_env = 'green' if self.active_env == 'blue' else 'blue'
           
           print(f"Deploying {service_name} v{version} to {inactive_env} environment")
           
           # Deploy to inactive environment
           self.environments[inactive_env][service_name] = {
               'version': version,
               'replicas': replicas,
               'deployed_at': datetime.now().isoformat(),
               'status': 'deploying'
           }
           
           # Simulate deployment
           time.sleep(1)
           self.environments[inactive_env][service_name]['status'] = 'healthy'
           
           # Switch traffic
           self.active_env = inactive_env
           print(f"Switched traffic to {inactive_env} environment")
           
           return self.environments[inactive_env][service_name]
   
   class CanaryDeployment(DeploymentStrategy):
       """Canary deployment strategy."""
       
       def __init__(self):
           self.deployments = {}
       
       def deploy(self, service_name: str, version: str, replicas: int = 1, canary_percent: int = 10):
           """Deploy using canary strategy."""
           print(f"Starting canary deployment of {service_name} v{version}")
           
           deployment = {
               'service': service_name,
               'version': version,
               'canary_percent': canary_percent,
               'canary_replicas': max(1, int(replicas * canary_percent / 100)),
               'stable_replicas': replicas - max(1, int(replicas * canary_percent / 100)),
               'started_at': datetime.now().isoformat(),
               'status': 'canary'
           }
           
           self.deployments[service_name] = deployment
           print(f"Canary deployment: {deployment['canary_replicas']} replicas with new version")
           
           return deployment
       
       def promote_canary(self, service_name: str):
           """Promote canary to full deployment."""
           if service_name not in self.deployments:
               raise ValueError(f"No canary deployment found for {service_name}")
           
           deployment = self.deployments[service_name]
           deployment['status'] = 'promoted'
           deployment['promoted_at'] = datetime.now().isoformat()
           
           print(f"Promoted canary deployment of {service_name} to full deployment")
           return deployment
   
   class RollingDeployment(DeploymentStrategy):
       """Rolling deployment strategy."""
       
       def deploy(self, service_name: str, version: str, replicas: int = 1, batch_size: int = 1):
           """Deploy using rolling update strategy."""
           print(f"Starting rolling deployment of {service_name} v{version}")
           
           batches = []
           for i in range(0, replicas, batch_size):
               batch = {
                   'batch_number': i // batch_size + 1,
                   'replicas': min(batch_size, replicas - i),
                   'status': 'pending'
               }
               batches.append(batch)
           
           deployment = {
               'service': service_name,
               'version': version,
               'total_replicas': replicas,
               'batch_size': batch_size,
               'batches': batches,
               'started_at': datetime.now().isoformat(),
               'status': 'rolling'
           }
           
           # Simulate rolling deployment
           for batch in batches:
               print(f"Deploying batch {batch['batch_number']} ({batch['replicas']} replicas)")
               time.sleep(0.5)
               batch['status'] = 'deployed'
           
           deployment['status'] = 'completed'
           deployment['completed_at'] = datetime.now().isoformat()
           
           return deployment
   ```

2. **Meanwhile, create conflicting changes on main:**
   ```bash
   git checkout main
   ```

   ```python
   # Add deployment webhook to platform.py
   class DeploymentWebhook:
       """Handle deployment webhooks."""
       
       def __init__(self):
           self.webhooks = []
       
       def register_webhook(self, url: str, events: List[str]):
           """Register a webhook for deployment events."""
           webhook = {
               'url': url,
               'events': events,
               'registered_at': datetime.now().isoformat()
           }
           self.webhooks.append(webhook)
           return webhook
       
       def trigger_webhook(self, event: str, payload: Dict):
           """Trigger webhooks for an event."""
           for webhook in self.webhooks:
               if event in webhook['events']:
                   print(f"Triggering webhook {webhook['url']} for event {event}")
                   # In real implementation, would make HTTP request
   ```

   ```bash
   git add platform.py
   git commit -m "feat(platform): add deployment webhook system for external integrations"
   ```

3. **Merge with strategy specification:**
   ```bash
   # Try different merge strategies
   git merge feature/complex-deployment
   # Will likely have conflicts
   
   # Resolve conflicts by combining both approaches
   # Edit platform.py to include both webhook and deployment strategies
   
   git add .
   git commit -m "merge: integrate deployment strategies with webhook system
   
   Combines advanced deployment patterns (blue-green, canary, rolling)
   with webhook notification system for comprehensive deployment automation."
   ```

4. **Use merge strategy for specific cases:**
   ```bash
   # Create another feature to demonstrate strategy options
   git checkout -b feature/metrics-export
   ```

   ```python
   # metrics_export.py
   """Export metrics to external systems."""
   
   def export_to_prometheus(metrics):
       """Export metrics to Prometheus format."""
       prometheus_format = ""
       for key, value in metrics.items():
           prometheus_format += f"platform_{key} {value}\n"
       return prometheus_format
   
   def export_to_grafana(metrics):
       """Export metrics to Grafana."""
       return {"metrics": metrics, "timestamp": datetime.now().isoformat()}
   ```

   ```bash
   git add metrics_export.py
   git commit -m "feat(metrics): add export functionality for monitoring systems"
   
   git checkout main
   
   # Use recursive strategy with specific options
   git merge -X theirs feature/metrics-export
   # This automatically resolves conflicts in favor of the incoming branch
   ```

### Step 7: Advanced Git Configuration

1. **Set up advanced Git configuration:**
   ```bash
   # Configure advanced merge tools
   git config merge.tool vimdiff
   git config mergetool.prompt false
   
   # Set up custom aliases for complex operations
   git config alias.lg "log --color --graph --pretty=format:'%Cred%h%Creset -%C(yellow)%d%Creset %s %Cgreen(%cr) %C(bold blue)<%an>%Creset' --abbrev-commit"
   git config alias.unstage "reset HEAD --"
   git config alias.last "log -1 HEAD"
   git config alias.visual "!gitk"
   
   # Configure push behavior
   git config push.default current
   git config push.autoSetupRemote true
   
   # Set up rerere (reuse recorded resolution)
   git config rerere.enabled true
   
   # Configure diff and merge drivers
   git config diff.tool vimdiff
   git config difftool.prompt false
   ```

2. **Create custom Git attributes:**
   ```bash
   cat > .gitattributes << 'EOF'
   # Git attributes for better handling of different file types
   
   # Python files
   *.py diff=python
   
   # JSON files - pretty print diffs
   *.json diff=json
   
   # YAML files
   *.yaml diff=yaml
   *.yml diff=yaml
   
   # Documentation
   *.md diff=markdown
   
   # Binary files
   *.jpg binary
   *.png binary
   *.gif binary
   *.ico binary
   *.pdf binary
   
   # Archives
   *.zip binary
   *.tar.gz binary
   *.tgz binary
   
   # Lock files - don't diff these
   package-lock.json -diff
   poetry.lock -diff
   Pipfile.lock -diff
   EOF
   ```

3. **Configure advanced logging:**
   ```bash
   # Set up detailed commit template
   cat > .gitmessage << 'EOF'
   # <type>(<scope>): <subject>
   #
   # <body>
   #
   # <footer>
   
   # Type: feat, fix, docs, style, refactor, perf, test, chore
   # Scope: component affected by the change
   # Subject: imperative, present tense, lowercase, no period
   # Body: what and why, not how
   # Footer: breaking changes, issues closed
   EOF
   
   git config commit.template .gitmessage
   ```

## Verification Steps

1. **Test all advanced features:**
   ```bash
   # Verify submodule works
   cd shared/utils
   git log --oneline
   cd ../../
   
   # Test hooks
   echo "test" > test_file.txt
   git add test_file.txt
   git commit -m "test: verify advanced workflow setup"
   
   # Check commit log from hook
   cat .git/commit.log
   
   # Verify aliases
   git lg -5
   ```

2. **Test deployment strategies:**
   ```bash
   python platform.py
   # Should run without errors using all integrated components
   ```

3. **Verify clean history:**
   ```bash
   git log --oneline --graph
   # Should show clean, logical progression
   ```

## Expected Results

After completing this exercise, you should have:

- ✅ Clean commit history using interactive rebase
- ✅ Experience with cherry-picking selective commits
- ✅ Working Git submodule integration
- ✅ Automated code quality with Git hooks
- ✅ Knowledge of advanced merge strategies
- ✅ Optimized Git configuration for workflow efficiency
- ✅ Complex microservices platform with deployment strategies

## Advanced Workflow Best Practices

### Interactive Rebase Guidelines
1. **Never rebase public commits** - only rebase local/private branches
2. **Keep commits atomic** - each commit should represent one logical change
3. **Write clear commit messages** - follow conventional commit format
4. **Test after rebasing** - ensure functionality still works

### Cherry-Picking Best Practices
1. **Use for hotfixes** - cherry-pick fixes to release branches
2. **Avoid for features** - merge entire feature branches instead
3. **Test cherry-picked commits** - ensure they work in new context
4. **Document cherry-picks** - note why commits were cherry-picked

### Submodule Management
1. **Pin to specific commits** - don't use latest/HEAD
2. **Update carefully** - test submodule updates thoroughly
3. **Document dependencies** - keep track of submodule purposes
4. **Consider alternatives** - subtrees, package managers might be better

### Git Hooks Strategy
1. **Keep hooks lightweight** - don't slow down development
2. **Make hooks optional** - provide way to bypass for emergencies
3. **Version control hooks** - share hooks across team
4. **Test hooks thoroughly** - broken hooks break workflow

## Common Advanced Issues and Solutions

### Issue: Interactive rebase conflicts
**Solution**: Resolve conflicts at each step, use `git status` to track progress

### Issue: Submodule out of sync
**Solution**: Use `git submodule update --remote` and commit changes

### Issue: Cherry-pick creates duplicates
**Solution**: Use `git log --cherry-pick --oneline A...B` to find duplicates

### Issue: Hooks prevent commits
**Solution**: Use `git commit --no-verify` for emergencies, fix hooks later

## Extension Challenges

1. **Custom Merge Drivers**: Create specialized merge logic for specific file types
2. **Advanced Hook Scripts**: Implement pre-push hooks for deployment validation
3. **Submodule Automation**: Script submodule updates and testing
4. **Workflow Optimization**: Create custom Git commands for common operations

## Assessment Checklist

- [ ] Can clean commit history with interactive rebase
- [ ] Understands when and how to cherry-pick commits
- [ ] Can manage Git submodules effectively
- [ ] Has working Git hooks for automation
- [ ] Knows advanced merge strategies and when to use them
- [ ] Has optimized Git configuration for workflow
- [ ] Can handle complex merge scenarios professionally
- [ ] Understands the trade-offs of different advanced techniques
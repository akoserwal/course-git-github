# Lesson 11: Git Workflows and Best Practices

## Learning Objectives
By the end of this lesson, you will:
- Implement professional Git workflows in team environments
- Design branching strategies for different project types
- Understand release management and versioning
- Master Git hooks and automation
- Apply security and compliance best practices

## Prerequisites
- Completed Lessons 1-10
- Experience with collaborative development
- Understanding of pull requests and code review
- Familiarity with professional development environments

## Professional Git Workflows

### Workflow Selection Criteria

#### Project Factors
- **Team size**: Small (1-3), Medium (4-10), Large (10+)
- **Release frequency**: Continuous, Weekly, Monthly, Quarterly
- **Quality requirements**: Startup, Enterprise, Safety-critical
- **Compliance needs**: Open source, Corporate, Regulated industries

#### Team Factors
- **Experience level**: Junior, Mixed, Senior
- **Geographic distribution**: Co-located, Distributed, Remote
- **Development methodology**: Agile, Waterfall, DevOps
- **Tool preferences**: Command line, GUI, Integrated

### Workflow Comparison Matrix

| Workflow | Team Size | Release Cycle | Complexity | Best For |
|----------|-----------|---------------|------------|----------|
| **GitHub Flow** | Small-Medium | Continuous | Low | Web apps, SaaS |
| **Git Flow** | Medium-Large | Scheduled | High | Enterprise, Mobile |
| **GitLab Flow** | Any | Flexible | Medium | Mixed environments |
| **Trunk-based** | Large | Continuous | Low | Microservices |
| **Forking** | Any | Any | Medium | Open source |

## Advanced Git Flow Implementation

### Complete Git Flow Setup

#### Branch Structure
```
main (production)
├── develop (integration)
├── feature/* (new features)
├── release/* (release preparation)
├── hotfix/* (production fixes)
└── support/* (maintenance)
```

#### Practical Exercise 1: Complete Git Flow Implementation

##### Exercise 1.1: Production-Ready Git Flow Setup
1. **Initialize comprehensive Git Flow repository:**
   ```bash
   # Create a new project repository
   mkdir enterprise-web-app
   cd enterprise-web-app
   git init
   
   # Set up initial project structure
   mkdir -p src/{components,services,utils} tests/{unit,integration,e2e} docs/{api,user,developer} config/{development,staging,production}
   
   # Create comprehensive README
   cat > README.md << 'EOF'
   # Enterprise Web Application
   
   A scalable web application demonstrating professional Git Flow workflow.
   
   ## Project Structure
   
   ```
   enterprise-web-app/
   ├── src/                    # Source code
   │   ├── components/         # Reusable UI components
   │   ├── services/          # Business logic services
   │   └── utils/             # Utility functions
   ├── tests/                 # Test suites
   │   ├── unit/              # Unit tests
   │   ├── integration/       # Integration tests
   │   └── e2e/               # End-to-end tests
   ├── docs/                  # Documentation
   │   ├── api/               # API documentation
   │   ├── user/              # User guides
   │   └── developer/         # Developer guides
   ├── config/                # Configuration files
   │   ├── development/       # Development config
   │   ├── staging/           # Staging config
   │   └── production/        # Production config
   └── scripts/               # Build and deployment scripts
   ```
   
   ## Workflow
   
   This project follows Git Flow methodology:
   - `main` branch: Production-ready code
   - `develop` branch: Integration branch for features
   - `feature/*` branches: Individual features
   - `release/*` branches: Release preparation
   - `hotfix/*` branches: Critical production fixes
   
   ## Getting Started
   
   1. Clone the repository
   2. Install dependencies
   3. Run development server
   4. Follow contribution guidelines
   
   ## Development Workflow
   
   1. Create feature branch from develop
   2. Implement feature with tests
   3. Create pull request to develop
   4. Code review and approval
   5. Merge to develop
   6. Create release branch when ready
   7. Deploy to staging for testing
   8. Merge release to main and develop
   9. Tag release and deploy to production
   EOF
   
   # Create development configuration
   cat > config/development/app.config.js << 'EOF'
   module.exports = {
     environment: 'development',
     apiUrl: 'http://localhost:3001/api',
     databaseUrl: 'mongodb://localhost:27017/app_dev',
     logLevel: 'debug',
     features: {
       newUI: true,
       analytics: false,
       betaFeatures: true
     }
   };
   EOF
   
   # Create staging configuration
   cat > config/staging/app.config.js << 'EOF'
   module.exports = {
     environment: 'staging',
     apiUrl: 'https://staging-api.company.com/api',
     databaseUrl: process.env.STAGING_DATABASE_URL,
     logLevel: 'info',
     features: {
       newUI: true,
       analytics: true,
       betaFeatures: true
     }
   };
   EOF
   
   # Create production configuration
   cat > config/production/app.config.js << 'EOF'
   module.exports = {
     environment: 'production',
     apiUrl: 'https://api.company.com/api',
     databaseUrl: process.env.PRODUCTION_DATABASE_URL,
     logLevel: 'error',
     features: {
       newUI: false,
       analytics: true,
       betaFeatures: false
     }
   };
   EOF
   
   # Add initial commit
   git add .
   git commit -m "Initial project setup with Git Flow structure
   
   - Comprehensive project directory structure
   - Environment-specific configurations
   - Git Flow workflow documentation
   - Production-ready foundation"
   
   # Create develop branch
   git checkout -b develop
   git push origin main develop
   ```

##### Exercise 1.2: Feature Development Workflow
1. **Implement user authentication feature:**
   ```bash
   # Start feature from develop
   git checkout develop
   git checkout -b feature/user-authentication
   
   # Create authentication service
   cat > src/services/authService.js << 'EOF'
   /**
    * Authentication Service
    * Handles user login, logout, and token management
    */
   class AuthService {
     constructor(apiUrl) {
       this.apiUrl = apiUrl;
       this.token = localStorage.getItem('authToken');
     }
   
     async login(email, password) {
       try {
         const response = await fetch(`${this.apiUrl}/auth/login`, {
           method: 'POST',
           headers: {
             'Content-Type': 'application/json',
           },
           body: JSON.stringify({ email, password }),
         });
   
         if (!response.ok) {
           throw new Error('Authentication failed');
         }
   
         const data = await response.json();
         this.token = data.token;
         localStorage.setItem('authToken', this.token);
         
         return data.user;
       } catch (error) {
         console.error('Login error:', error);
         throw error;
       }
     }
   
     logout() {
       this.token = null;
       localStorage.removeItem('authToken');
     }
   
     isAuthenticated() {
       return !!this.token && !this.isTokenExpired();
     }
   
     isTokenExpired() {
       if (!this.token) return true;
       
       try {
         const payload = JSON.parse(atob(this.token.split('.')[1]));
         return payload.exp * 1000 < Date.now();
       } catch {
         return true;
       }
     }
   
     getAuthHeaders() {
       return this.isAuthenticated() 
         ? { 'Authorization': `Bearer ${this.token}` }
         : {};
     }
   }
   
   export default AuthService;
   EOF
   
   # Create login component
   cat > src/components/LoginForm.js << 'EOF'
   /**
    * Login Form Component
    * Provides user interface for authentication
    */
   import AuthService from '../services/authService.js';
   
   class LoginForm {
     constructor(containerId, authService) {
       this.container = document.getElementById(containerId);
       this.authService = authService;
       this.render();
       this.attachEventListeners();
     }
   
     render() {
       this.container.innerHTML = `
         <form id="loginForm" class="login-form">
           <h2>Login</h2>
           <div class="form-group">
             <label for="email">Email:</label>
             <input type="email" id="email" name="email" required>
           </div>
           <div class="form-group">
             <label for="password">Password:</label>
             <input type="password" id="password" name="password" required>
           </div>
           <button type="submit">Login</button>
           <div id="errorMessage" class="error-message" style="display: none;"></div>
         </form>
       `;
     }
   
     attachEventListeners() {
       const form = this.container.querySelector('#loginForm');
       form.addEventListener('submit', this.handleSubmit.bind(this));
     }
   
     async handleSubmit(event) {
       event.preventDefault();
       
       const email = event.target.email.value;
       const password = event.target.password.value;
       const errorDiv = this.container.querySelector('#errorMessage');
   
       try {
         errorDiv.style.display = 'none';
         const user = await this.authService.login(email, password);
         this.onLoginSuccess(user);
       } catch (error) {
         errorDiv.textContent = error.message;
         errorDiv.style.display = 'block';
       }
     }
   
     onLoginSuccess(user) {
       // Dispatch custom event for other components to handle
       window.dispatchEvent(new CustomEvent('userLoggedIn', { detail: user }));
     }
   }
   
   export default LoginForm;
   EOF
   
   # Create comprehensive tests
   cat > tests/unit/authService.test.js << 'EOF'
   /**
    * Authentication Service Unit Tests
    */
   import AuthService from '../../src/services/authService.js';
   
   describe('AuthService', () => {
     let authService;
     const mockApiUrl = 'http://localhost:3001/api';
   
     beforeEach(() => {
       authService = new AuthService(mockApiUrl);
       localStorage.clear();
       global.fetch = jest.fn();
     });
   
     afterEach(() => {
       jest.restoreAllMocks();
     });
   
     describe('login', () => {
       it('should successfully log in with valid credentials', async () => {
         const mockResponse = {
           token: 'mock.jwt.token',
           user: { id: 1, email: 'test@example.com', name: 'Test User' }
         };
   
         global.fetch.mockResolvedValueOnce({
           ok: true,
           json: async () => mockResponse
         });
   
         const user = await authService.login('test@example.com', 'password');
   
         expect(fetch).toHaveBeenCalledWith(
           `${mockApiUrl}/auth/login`,
           expect.objectContaining({
             method: 'POST',
             headers: { 'Content-Type': 'application/json' },
             body: JSON.stringify({ email: 'test@example.com', password: 'password' })
           })
         );
   
         expect(user).toEqual(mockResponse.user);
         expect(localStorage.getItem('authToken')).toBe('mock.jwt.token');
       });
   
       it('should throw error for invalid credentials', async () => {
         global.fetch.mockResolvedValueOnce({
           ok: false,
           status: 401
         });
   
         await expect(authService.login('invalid@example.com', 'wrongpassword'))
           .rejects.toThrow('Authentication failed');
       });
     });
   
     describe('logout', () => {
       it('should clear token and localStorage', () => {
         localStorage.setItem('authToken', 'test-token');
         authService.token = 'test-token';
   
         authService.logout();
   
         expect(authService.token).toBeNull();
         expect(localStorage.getItem('authToken')).toBeNull();
       });
     });
   
     describe('isAuthenticated', () => {
       it('should return false when no token exists', () => {
         expect(authService.isAuthenticated()).toBe(false);
       });
   
       it('should return true when valid token exists', () => {
         // Mock a valid JWT token (simplified)
         const futureTime = Math.floor(Date.now() / 1000) + 3600; // 1 hour from now
         const mockToken = `header.${btoa(JSON.stringify({ exp: futureTime }))}.signature`;
         
         authService.token = mockToken;
         expect(authService.isAuthenticated()).toBe(true);
       });
     });
   });
   EOF
   
   git add .
   git commit -m "Implement user authentication feature
   
   Features:
   - AuthService class with login/logout functionality
   - JWT token management and validation
   - LoginForm component with error handling
   - Comprehensive unit tests with mocking
   - Event-driven architecture for user state
   
   Security considerations:
   - Token expiration validation
   - Secure token storage
   - Error handling for failed authentication
   - Input validation and sanitization"
   ```

2. **Complete feature with documentation:**
   ```bash
   # Add API documentation
   cat > docs/api/authentication.md << 'EOF'
   # Authentication API
   
   ## Overview
   The authentication system provides secure user login and token management.
   
   ## Endpoints
   
   ### POST /auth/login
   Authenticate user with email and password.
   
   **Request:**
   ```json
   {
     "email": "user@example.com",
     "password": "securepassword"
   }
   ```
   
   **Response (Success):**
   ```json
   {
     "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
     "user": {
       "id": 123,
       "email": "user@example.com",
       "name": "John Doe",
       "role": "user"
     }
   }
   ```
   
   **Response (Error):**
   ```json
   {
     "error": "Invalid credentials",
     "code": "AUTH_FAILED"
   }
   ```
   
   ## Token Management
   
   - Tokens are JWT format with 24-hour expiration
   - Include token in Authorization header: `Bearer <token>`
   - Tokens are automatically validated on each request
   - Refresh tokens available for long-term sessions
   
   ## Security Features
   
   - Password hashing with bcrypt
   - Rate limiting on login attempts
   - Account lockout after failed attempts
   - Secure token generation and validation
   EOF
   
   # Add user documentation
   cat > docs/user/authentication.md << 'EOF'
   # User Authentication Guide
   
   ## Logging In
   
   1. Navigate to the login page
   2. Enter your email address
   3. Enter your password
   4. Click "Login" button
   
   ## Troubleshooting
   
   ### "Invalid credentials" error
   - Verify your email address is correct
   - Check your password (case-sensitive)
   - Ensure your account is not locked
   
   ### "Account locked" error
   - Contact system administrator
   - Wait for automatic unlock (30 minutes)
   - Use password reset if available
   
   ### "Session expired" error
   - Your login session has expired
   - Log in again to continue
   - Consider enabling "Remember me" for longer sessions
   
   ## Password Requirements
   
   - Minimum 8 characters
   - At least one uppercase letter
   - At least one lowercase letter
   - At least one number
   - At least one special character
   
   ## Security Tips
   
   - Never share your login credentials
   - Log out when using shared computers
   - Use a unique password for this application
   - Enable two-factor authentication if available
   EOF
   
   git add .
   git commit -m "Add comprehensive authentication documentation
   
   Documentation includes:
   - Complete API specification with examples
   - User guide with troubleshooting steps
   - Security requirements and best practices
   - Error handling and recovery procedures"
   
   # Push feature branch
   git push origin feature/user-authentication
   ```

##### Exercise 1.3: Release Management Process
1. **Create release branch:**
   ```bash
   # Switch to develop and ensure it's up to date
   git checkout develop
   git merge feature/user-authentication
   
   # Create release branch
   git checkout -b release/v1.1.0
   
   # Update version information
   cat > VERSION << 'EOF'
   1.1.0
   EOF
   
   # Create changelog
   cat > CHANGELOG.md << 'EOF'
   # Changelog
   
   All notable changes to this project will be documented in this file.
   
   The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
   and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).
   
   ## [1.1.0] - 2024-01-15
   
   ### Added
   - User authentication system with JWT tokens
   - Login form component with error handling
   - Comprehensive API documentation
   - User authentication guide
   - Unit tests for authentication service
   
   ### Security
   - JWT token validation and expiration
   - Secure password handling
   - Rate limiting protection
   - Session management
   
   ## [1.0.0] - 2024-01-01
   
   ### Added
   - Initial project structure
   - Git Flow workflow implementation
   - Environment configuration system
   - Basic documentation framework
   EOF
   
   # Update package.json version (if it exists)
   cat > package.json << 'EOF'
   {
     "name": "enterprise-web-app",
     "version": "1.1.0",
     "description": "A scalable web application demonstrating professional Git Flow workflow",
     "main": "src/index.js",
     "scripts": {
       "start": "node src/index.js",
       "test": "jest",
       "test:watch": "jest --watch",
       "test:coverage": "jest --coverage",
       "build": "webpack --mode production",
       "dev": "webpack-dev-server --mode development"
     },
     "keywords": ["git-flow", "enterprise", "web-app", "authentication"],
     "author": "Development Team",
     "license": "MIT",
     "dependencies": {
       "express": "^4.18.0",
       "jsonwebtoken": "^9.0.0",
       "bcrypt": "^5.1.0"
     },
     "devDependencies": {
       "jest": "^29.0.0",
       "webpack": "^5.75.0",
       "webpack-dev-server": "^4.11.0"
     }
   }
   EOF
   
   git add .
   git commit -m "Prepare release v1.1.0
   
   Release highlights:
   - User authentication system
   - Comprehensive documentation
   - Security enhancements
   - Testing framework
   
   Version: 1.1.0
   Release date: 2024-01-15"
   
   git push origin release/v1.1.0
   ```

2. **Complete release process:**
   ```bash
   # Merge release to main
   git checkout main
   git merge --no-ff release/v1.1.0
   git tag -a v1.1.0 -m "Release version 1.1.0
   
   Features:
   - User authentication system
   - JWT token management
   - Comprehensive documentation
   - Unit testing framework
   
   Security improvements:
   - Token validation
   - Password security
   - Session management"
   
   # Merge release back to develop
   git checkout develop
   git merge --no-ff release/v1.1.0
   
   # Clean up release branch
   git branch -d release/v1.1.0
   git push origin --delete release/v1.1.0
   
   # Push main and develop
   git push origin main develop --tags
   ```

## Trunk-Based Development

### When to Use Trunk-Based Development
- **Large teams** with experienced developers
- **Continuous integration/deployment**
- **Microservices architecture**
- **High deployment frequency**
- **Strong testing automation**

### Implementation Strategy
```bash
# Main branch only approach
main (always deployable)
├── short-lived feature branches (< 2 days)
├── feature flags for incomplete features
└── automated testing and deployment
```

### Practical Exercise 2: Trunk-Based Development Setup

#### Exercise 2.1: Feature Flags Implementation
1. **Set up feature flag system:**
   ```bash
   # Create feature flags service
   cat > src/services/featureFlags.js << 'EOF'
   /**
    * Feature Flags Service
    * Manages feature toggles for trunk-based development
    */
   class FeatureFlags {
     constructor(environment = 'development') {
       this.environment = environment;
       this.flags = this.loadFlags();
     }
   
     loadFlags() {
       const defaultFlags = {
         newDashboard: false,
         enhancedSearch: false,
         darkMode: true,
         betaFeatures: false,
         newUserFlow: false
       };
   
       const environmentFlags = {
         development: {
           newDashboard: true,
           enhancedSearch: true,
           betaFeatures: true,
           newUserFlow: true
         },
         staging: {
           newDashboard: true,
           enhancedSearch: true,
           betaFeatures: false,
           newUserFlow: false
         },
         production: {
           newDashboard: false,
           enhancedSearch: false,
           betaFeatures: false,
           newUserFlow: false
         }
       };
   
       return {
         ...defaultFlags,
         ...(environmentFlags[this.environment] || {})
       };
     }
   
     isEnabled(flagName) {
       return this.flags[flagName] || false;
     }
   
     enable(flagName) {
       this.flags[flagName] = true;
     }
   
     disable(flagName) {
       this.flags[flagName] = false;
     }
   
     getAllFlags() {
       return { ...this.flags };
     }
   
     // Advanced: User-specific flags
     isEnabledForUser(flagName, userId, userGroup = 'default') {
       const baseFlag = this.isEnabled(flagName);
       
       // Beta users get access to beta features
       if (flagName.includes('beta') && userGroup === 'beta') {
         return true;
       }
       
       // A/B testing: enable for 50% of users
       if (flagName.includes('ab_test')) {
         return (userId % 2) === 0;
       }
       
       return baseFlag;
     }
   }
   
   export default FeatureFlags;
   EOF
   
   # Create feature flag component wrapper
   cat > src/components/FeatureGate.js << 'EOF'
   /**
    * Feature Gate Component
    * Conditionally renders components based on feature flags
    */
   import FeatureFlags from '../services/featureFlags.js';
   
   class FeatureGate {
     constructor(featureFlags) {
       this.featureFlags = featureFlags;
     }
   
     render(flagName, enabledContent, disabledContent = '', userId = null, userGroup = 'default') {
       const isEnabled = userId 
         ? this.featureFlags.isEnabledForUser(flagName, userId, userGroup)
         : this.featureFlags.isEnabled(flagName);
   
       return isEnabled ? enabledContent : disabledContent;
     }
   
     // React-style conditional rendering helper
     when(flagName, callback, userId = null, userGroup = 'default') {
       const isEnabled = userId 
         ? this.featureFlags.isEnabledForUser(flagName, userId, userGroup)
         : this.featureFlags.isEnabled(flagName);
   
       return isEnabled ? callback() : null;
     }
   }
   
   export default FeatureGate;
   EOF
   
   git add .
   git commit -m "Implement feature flags system for trunk-based development
   
   Features:
   - Environment-specific feature flags
   - User-specific and group-based flags
   - A/B testing support
   - Feature gate component for conditional rendering
   - Centralized feature toggle management
   
   This enables safe deployment of incomplete features to production."
   ```

#### Exercise 2.2: Short-Lived Feature Branch
1. **Implement quick feature with flags:**
   ```bash
   git checkout main
   git checkout -b feature/enhanced-search-ui
   
   # Add search component behind feature flag
   cat > src/components/EnhancedSearch.js << 'EOF'
   /**
    * Enhanced Search Component
    * New search interface with advanced filtering
    */
   class EnhancedSearch {
     constructor(containerId, featureFlags) {
       this.container = document.getElementById(containerId);
       this.featureFlags = featureFlags;
       this.render();
     }
   
     render() {
       // Only render if feature flag is enabled
       if (!this.featureFlags.isEnabled('enhancedSearch')) {
         this.renderBasicSearch();
         return;
       }
   
       this.container.innerHTML = `
         <div class="enhanced-search">
           <h3>Enhanced Search</h3>
           <div class="search-form">
             <input type="text" id="searchQuery" placeholder="Search everything...">
             <div class="search-filters">
               <label>
                 <input type="checkbox" id="searchDocs"> Documentation
               </label>
               <label>
                 <input type="checkbox" id="searchCode"> Code
               </label>
               <label>
                 <input type="checkbox" id="searchIssues"> Issues
               </label>
             </div>
             <button id="searchButton">Search</button>
           </div>
           <div class="search-results" id="searchResults"></div>
         </div>
       `;
   
       this.attachEventListeners();
     }
   
     renderBasicSearch() {
       this.container.innerHTML = `
         <div class="basic-search">
           <input type="text" id="basicSearchQuery" placeholder="Search...">
           <button id="basicSearchButton">Search</button>
           <div class="search-results" id="basicSearchResults"></div>
         </div>
       `;
     }
   
     attachEventListeners() {
       const searchButton = this.container.querySelector('#searchButton');
       if (searchButton) {
         searchButton.addEventListener('click', this.handleEnhancedSearch.bind(this));
       }
   
       const basicSearchButton = this.container.querySelector('#basicSearchButton');
       if (basicSearchButton) {
         basicSearchButton.addEventListener('click', this.handleBasicSearch.bind(this));
       }
     }
   
     handleEnhancedSearch() {
       const query = this.container.querySelector('#searchQuery').value;
       const searchDocs = this.container.querySelector('#searchDocs').checked;
       const searchCode = this.container.querySelector('#searchCode').checked;
       const searchIssues = this.container.querySelector('#searchIssues').checked;
   
       console.log('Enhanced search:', { query, searchDocs, searchCode, searchIssues });
       
       // Simulate search results
       const resultsDiv = this.container.querySelector('#searchResults');
       resultsDiv.innerHTML = `
         <h4>Search Results for "${query}"</h4>
         <p>Enhanced search with filters is working!</p>
       `;
     }
   
     handleBasicSearch() {
       const query = this.container.querySelector('#basicSearchQuery').value;
       console.log('Basic search:', query);
       
       const resultsDiv = this.container.querySelector('#basicSearchResults');
       resultsDiv.innerHTML = `
         <h4>Search Results for "${query}"</h4>
         <p>Basic search is working!</p>
       `;
     }
   }
   
   export default EnhancedSearch;
   EOF
   
   # Add CSS for the component
   cat > src/styles/enhanced-search.css << 'EOF'
   .enhanced-search {
     max-width: 600px;
     margin: 20px auto;
     padding: 20px;
     border: 1px solid #ddd;
     border-radius: 8px;
   }
   
   .search-form {
     display: flex;
     flex-direction: column;
     gap: 15px;
   }
   
   .search-form input[type="text"] {
     padding: 10px;
     border: 1px solid #ccc;
     border-radius: 4px;
     font-size: 16px;
   }
   
   .search-filters {
     display: flex;
     gap: 15px;
     flex-wrap: wrap;
   }
   
   .search-filters label {
     display: flex;
     align-items: center;
     gap: 5px;
   }
   
   button {
     padding: 10px 20px;
     background: #007bff;
     color: white;
     border: none;
     border-radius: 4px;
     cursor: pointer;
   }
   
   button:hover {
     background: #0056b3;
   }
   
   .search-results {
     margin-top: 20px;
     padding: 15px;
     background: #f8f9fa;
     border-radius: 4px;
   }
   
   .basic-search {
     max-width: 400px;
     margin: 20px auto;
     padding: 15px;
   }
   
   .basic-search input {
     width: 70%;
     padding: 8px;
     margin-right: 10px;
   }
   
   .basic-search button {
     width: 25%;
     padding: 8px;
   }
   EOF
   
   # Add tests for feature flag behavior
   cat > tests/unit/enhancedSearch.test.js << 'EOF'
   import EnhancedSearch from '../../src/components/EnhancedSearch.js';
   import FeatureFlags from '../../src/services/featureFlags.js';
   
   describe('EnhancedSearch', () => {
     let mockContainer;
     let featureFlags;
   
     beforeEach(() => {
       mockContainer = document.createElement('div');
       mockContainer.id = 'search-container';
       document.body.appendChild(mockContainer);
       
       global.document.getElementById = jest.fn().mockReturnValue(mockContainer);
     });
   
     afterEach(() => {
       if (mockContainer.parentNode) {
         mockContainer.parentNode.removeChild(mockContainer);
       }
     });
   
     it('should render enhanced search when feature flag is enabled', () => {
       featureFlags = new FeatureFlags('development'); // enhanced search enabled
       
       const searchComponent = new EnhancedSearch('search-container', featureFlags);
       
       expect(mockContainer.innerHTML).toContain('Enhanced Search');
       expect(mockContainer.innerHTML).toContain('search-filters');
     });
   
     it('should render basic search when feature flag is disabled', () => {
       featureFlags = new FeatureFlags('production'); // enhanced search disabled
       
       const searchComponent = new EnhancedSearch('search-container', featureFlags);
       
       expect(mockContainer.innerHTML).toContain('basic-search');
       expect(mockContainer.innerHTML).not.toContain('Enhanced Search');
     });
   });
   EOF
   
   git add .
   git commit -m "Add enhanced search component with feature flag protection
   
   Implementation:
   - Enhanced search UI with filtering options
   - Graceful fallback to basic search when flag disabled
   - Complete CSS styling for both modes
   - Unit tests for feature flag behavior
   - Safe deployment to production (flag disabled)
   
   This demonstrates trunk-based development with feature flags."
   
   # Quick merge to main (short-lived branch)
   git checkout main
   git merge --no-ff feature/enhanced-search-ui
   git branch -d feature/enhanced-search-ui
   git push origin main
   ```

## Automation and Hooks

### Git Hooks Overview
Git hooks are scripts that run automatically at specific Git events:

#### Client-Side Hooks
- **pre-commit**: Before creating commit
- **prepare-commit-msg**: Before commit message editor
- **commit-msg**: Validate commit messages
- **post-commit**: After commit is created
- **pre-push**: Before pushing to remote

#### Server-Side Hooks
- **pre-receive**: Before accepting push
- **post-receive**: After accepting push
- **update**: Before updating branch

### Practical Exercise 3: Git Hooks Implementation

#### Exercise 3.1: Code Quality Hooks
1. **Set up pre-commit hooks:**
   ```bash
   # Create hooks directory
   mkdir -p .git/hooks
   
   # Create pre-commit hook for code quality
   cat > .git/hooks/pre-commit << 'EOF'
   #!/bin/bash
   
   echo "Running pre-commit checks..."
   
   # Check for console.log statements in JavaScript files
   echo "Checking for console.log statements..."
   if git diff --cached --name-only | grep -E '\.(js|jsx|ts|tsx)$' | xargs grep -l 'console\.log' > /dev/null 2>&1; then
       echo "❌ Error: console.log statements found. Please remove them before committing."
       echo "Files with console.log:"
       git diff --cached --name-only | grep -E '\.(js|jsx|ts|tsx)$' | xargs grep -l 'console\.log'
       exit 1
   fi
   
   # Check for TODO comments
   echo "Checking for TODO comments..."
   TODO_COUNT=$(git diff --cached --name-only | xargs grep -c "TODO\|FIXME\|HACK" | wc -l)
   if [ $TODO_COUNT -gt 0 ]; then
       echo "⚠️  Warning: Found TODO/FIXME/HACK comments. Consider addressing them."
       git diff --cached --name-only | xargs grep -n "TODO\|FIXME\|HACK"
   fi
   
   # Check file sizes
   echo "Checking file sizes..."
   for file in $(git diff --cached --name-only); do
       if [ -f "$file" ]; then
           size=$(wc -c < "$file")
           if [ $size -gt 1048576 ]; then  # 1MB
               echo "❌ Error: File $file is larger than 1MB ($size bytes)"
               echo "Large files should be tracked with Git LFS"
               exit 1
           fi
       fi
   done
   
   # Run tests if test script exists
   if [ -f "package.json" ] && grep -q '"test"' package.json; then
       echo "Running tests..."
       npm test
       if [ $? -ne 0 ]; then
           echo "❌ Error: Tests failed. Fix tests before committing."
           exit 1
       fi
   fi
   
   echo "✅ Pre-commit checks passed!"
   EOF
   
   chmod +x .git/hooks/pre-commit
   
   # Create commit message hook
   cat > .git/hooks/commit-msg << 'EOF'
   #!/bin/bash
   
   commit_regex='^(feat|fix|docs|style|refactor|test|chore)(\(.+\))?: .{1,50}'
   
   error_msg="Invalid commit message format. 
   Format: type(scope): description
   
   Types: feat, fix, docs, style, refactor, test, chore
   Example: feat(auth): add user login functionality"
   
   if ! grep -qE "$commit_regex" "$1"; then
       echo "$error_msg" >&2
       exit 1
   fi
   
   # Check commit message length
   if [ $(head -n1 "$1" | wc -c) -gt 72 ]; then
       echo "❌ Error: Commit message first line too long (max 72 characters)" >&2
       exit 1
   fi
   
   echo "✅ Commit message format is valid!"
   EOF
   
   chmod +x .git/hooks/commit-msg
   ```

#### Exercise 3.2: Automated Testing and Deployment
1. **Create GitHub Actions workflow:**
   ```bash
   mkdir -p .github/workflows
   
   cat > .github/workflows/ci-cd.yml << 'EOF'
   name: CI/CD Pipeline
   
   on:
     push:
       branches: [ main, develop ]
     pull_request:
       branches: [ main, develop ]
   
   jobs:
     test:
       runs-on: ubuntu-latest
       
       strategy:
         matrix:
           node-version: [16.x, 18.x, 20.x]
       
       steps:
       - uses: actions/checkout@v3
       
       - name: Use Node.js ${{ matrix.node-version }}
         uses: actions/setup-node@v3
         with:
           node-version: ${{ matrix.node-version }}
           cache: 'npm'
       
       - name: Install dependencies
         run: npm ci
       
       - name: Run linting
         run: npm run lint
       
       - name: Run tests
         run: npm run test:coverage
       
       - name: Upload coverage to Codecov
         uses: codecov/codecov-action@v3
         with:
           token: ${{ secrets.CODECOV_TOKEN }}
   
     security:
       runs-on: ubuntu-latest
       steps:
       - uses: actions/checkout@v3
       
       - name: Run security audit
         run: npm audit
       
       - name: Check for vulnerabilities
         run: npm audit --audit-level high
   
     build:
       needs: [test, security]
       runs-on: ubuntu-latest
       
       steps:
       - uses: actions/checkout@v3
       
       - name: Setup Node.js
         uses: actions/setup-node@v3
         with:
           node-version: '18.x'
           cache: 'npm'
       
       - name: Install dependencies
         run: npm ci
       
       - name: Build application
         run: npm run build
       
       - name: Upload build artifacts
         uses: actions/upload-artifact@v3
         with:
           name: build-files
           path: dist/
   
     deploy-staging:
       needs: build
       runs-on: ubuntu-latest
       if: github.ref == 'refs/heads/develop'
       
       steps:
       - name: Deploy to staging
         run: |
           echo "Deploying to staging environment..."
           # Add actual deployment commands here
   
     deploy-production:
       needs: build
       runs-on: ubuntu-latest
       if: github.ref == 'refs/heads/main'
       
       steps:
       - name: Deploy to production
         run: |
           echo "Deploying to production environment..."
           # Add actual deployment commands here
   
     notify:
       needs: [deploy-staging, deploy-production]
       runs-on: ubuntu-latest
       if: always()
       
       steps:
       - name: Notify team
         run: |
           echo "Sending notification to team..."
           # Add notification logic (Slack, email, etc.)
   EOF
   
   # Create package.json scripts for CI/CD
   cat > package.json << 'EOF'
   {
     "name": "enterprise-web-app",
     "version": "1.1.0",
     "description": "A scalable web application demonstrating professional Git Flow workflow",
     "main": "src/index.js",
     "scripts": {
       "start": "node src/index.js",
       "dev": "nodemon src/index.js",
       "test": "jest",
       "test:watch": "jest --watch",
       "test:coverage": "jest --coverage",
       "lint": "eslint src/ tests/",
       "lint:fix": "eslint src/ tests/ --fix",
       "build": "webpack --mode production",
       "build:dev": "webpack --mode development",
       "serve": "webpack serve --mode development"
     },
     "husky": {
       "hooks": {
         "pre-commit": "lint-staged",
         "commit-msg": "commitlint -E HUSKY_GIT_PARAMS"
       }
     },
     "lint-staged": {
       "*.{js,jsx,ts,tsx}": [
         "eslint --fix",
         "prettier --write"
       ],
       "*.{css,scss,md}": [
         "prettier --write"
       ]
     },
     "keywords": ["git-flow", "enterprise", "web-app", "authentication"],
     "author": "Development Team",
     "license": "MIT",
     "dependencies": {
       "express": "^4.18.0",
       "jsonwebtoken": "^9.0.0",
       "bcrypt": "^5.1.0"
     },
     "devDependencies": {
       "jest": "^29.0.0",
       "eslint": "^8.45.0",
       "prettier": "^3.0.0",
       "husky": "^8.0.0",
       "lint-staged": "^13.2.0",
       "@commitlint/cli": "^17.6.0",
       "@commitlint/config-conventional": "^17.6.0",
       "webpack": "^5.75.0",
       "webpack-dev-server": "^4.11.0"
     }
   }
   EOF
   
   git add .
   git commit -m "feat(ci): add comprehensive CI/CD pipeline with hooks
   
   Features:
   - Pre-commit hooks for code quality and testing
   - Commit message validation with conventional format
   - GitHub Actions workflow for automated testing
   - Security scanning and vulnerability checks
   - Automated deployment to staging and production
   - Build artifact management and notifications
   
   This ensures code quality and automates the deployment process."
   ```

## Assignment: Complete Workflow Implementation

Design and implement a complete professional workflow:

1. **Choose a workflow strategy** appropriate for a specific project type
2. **Implement all necessary automation** (hooks, CI/CD, testing)
3. **Create comprehensive documentation** for team onboarding
4. **Design branching strategy** with clear naming conventions
5. **Set up quality gates** and review processes
6. **Plan release management** and versioning strategy
7. **Create emergency procedures** for hotfixes and rollbacks

## Knowledge Check

Before moving to Lesson 12, ensure you can:

1. ✅ Design appropriate Git workflows for different team sizes and project types
2. ✅ Implement Git Flow with proper release management
3. ✅ Set up trunk-based development with feature flags
4. ✅ Create and configure Git hooks for automation
5. ✅ Design CI/CD pipelines for quality assurance
6. ✅ Implement security and compliance best practices
7. ✅ Document workflows for team adoption

## Next Steps

In Lesson 12, you'll learn:
- Advanced Git troubleshooting and recovery
- Performance optimization for large repositories
- Git administration and maintenance
- Enterprise Git considerations

**Professional Workflow Summary:**

| Workflow | Team Size | Release Cycle | Automation Level | Best For |
|----------|-----------|---------------|------------------|-----------|
| **Git Flow** | Large | Scheduled | Medium | Enterprise, Complex |
| **GitHub Flow** | Small-Medium | Continuous | High | Startups, Web Apps |
| **Trunk-based** | Large | Continuous | Very High | Microservices, DevOps |

You now have the expertise to design and implement professional Git workflows that scale with your team and project requirements!
# Python Calculator Project

A comprehensive Python project designed to demonstrate Git and GitHub workflows with real code.

## Project Overview

This project involves building a command-line calculator application in Python while practicing Git version control and GitHub collaboration. You'll implement features incrementally, using branches for development and following professional Git workflows.

## Learning Objectives

- Apply Git workflows to a real Python codebase
- Practice branching strategies with actual code changes
- Experience merge conflicts in a realistic development scenario
- Implement CI/CD with Python testing frameworks
- Document Python projects professionally

## Project Structure

```
python-calculator/
├── calculator/
│   ├── __init__.py
│   ├── basic_operations.py
│   ├── advanced_operations.py
│   ├── calculator.py
│   └── utils.py
├── tests/
│   ├── __init__.py
│   ├── test_basic_operations.py
│   ├── test_advanced_operations.py
│   └── test_calculator.py
├── docs/
│   ├── user_guide.md
│   ├── api_reference.md
│   └── development.md
├── .gitignore
├── requirements.txt
├── setup.py
├── README.md
└── main.py
```

## Phase 1: Basic Calculator (Lessons 1-4)

### Initial Setup
Create a basic calculator with fundamental operations.

**Skills Practiced:**
- Repository initialization
- Python project structure
- Basic commit workflow
- File tracking and .gitignore

### Features to Implement
- Addition, subtraction, multiplication, division
- Error handling for division by zero
- Command-line interface
- Basic unit tests

## Phase 2: Feature Development (Lessons 5-7)

### Branching Strategy
Use feature branches for each new capability.

**Skills Practiced:**
- Feature branch creation
- Merge conflict resolution
- Code integration workflows
- Release management

### Features to Add
- Advanced operations (power, square root, factorial)
- Memory functions (store, recall, clear)
- History tracking
- Multiple number formats (binary, hexadecimal)

## Phase 3: Collaboration (Lessons 8-10)

### GitHub Integration
Set up remote repository and collaborative development.

**Skills Practiced:**
- Remote repository management
- Pull request workflows
- Code review processes
- Issue tracking

### Collaborative Features
- Plugin system for custom operations
- Configuration system
- Improved error handling
- Documentation generation

## Phase 4: Advanced Workflows (Lessons 11-12)

### Professional Practices
Implement enterprise-level development practices.

**Skills Practiced:**
- CI/CD pipeline setup
- Automated testing
- Code quality tools
- Performance optimization

### Advanced Features
- REST API interface
- Web interface
- Performance optimization
- Comprehensive test suite

## Getting Started

### Prerequisites
- Python 3.8 or higher
- Git installed and configured
- GitHub account
- Code editor (VS Code recommended)

### Initial Setup
```bash
# Clone the starter repository
git clone https://github.com/yourusername/python-calculator.git
cd python-calculator

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run tests
python -m pytest tests/

# Run calculator
python main.py
```

## Development Workflow

### Feature Development Process
1. **Create feature branch** from main
2. **Implement feature** with tests
3. **Run test suite** to ensure quality
4. **Create pull request** with documentation
5. **Code review** and feedback incorporation
6. **Merge to main** after approval

### Git Workflow Example
```bash
# Start new feature
git checkout main
git pull origin main
git checkout -b feature/advanced-operations

# Develop and test
# ... make changes ...
python -m pytest tests/
git add .
git commit -m "feat: add power and square root operations"

# Push and create PR
git push origin feature/advanced-operations
# Create pull request on GitHub
```

## Assessment Criteria

### Code Quality (30%)
- Clean, readable Python code
- Proper error handling
- Comprehensive docstrings
- PEP 8 compliance

### Git Proficiency (40%)
- Meaningful commit messages
- Appropriate branching strategy
- Clean merge history
- Proper conflict resolution

### Testing (20%)
- Unit test coverage
- Test quality and completeness
- CI/CD pipeline functionality
- Performance testing

### Documentation (10%)
- Clear README and setup instructions
- API documentation
- User guide
- Development documentation

## Project Phases and Milestones

### Milestone 1: Basic Calculator (Week 1)
- [x] Project setup and structure
- [x] Basic arithmetic operations
- [x] Command-line interface
- [x] Initial test suite
- [x] Git repository initialization

### Milestone 2: Advanced Features (Week 2)
- [ ] Advanced mathematical operations
- [ ] Memory functions
- [ ] History tracking
- [ ] Feature branch workflow

### Milestone 3: Collaboration Setup (Week 3)
- [ ] GitHub repository creation
- [ ] Pull request workflow
- [ ] Code review process
- [ ] Issue tracking setup

### Milestone 4: Professional Polish (Week 4)
- [ ] CI/CD pipeline
- [ ] Comprehensive documentation
- [ ] Performance optimization
- [ ] Final project presentation

## Extension Opportunities

### Beginner Extensions
- Add more mathematical functions (sin, cos, tan)
- Implement calculator themes/skins
- Add keyboard shortcuts
- Create user preferences system

### Intermediate Extensions
- Build GUI interface with tkinter
- Add expression parsing for complex equations
- Implement calculator scripting language
- Create plugin architecture

### Advanced Extensions
- Build web API with Flask/FastAPI
- Add real-time collaboration features
- Implement calculator as a service
- Create mobile app interface

## Common Git Scenarios You'll Practice

### Scenario 1: Feature Development
Implementing new calculator functions while maintaining clean Git history.

### Scenario 2: Bug Fixes
Discovering and fixing bugs in existing calculator operations using Git bisect and proper hotfix workflows.

### Scenario 3: Merge Conflicts
Multiple developers working on overlapping calculator features, requiring conflict resolution skills.

### Scenario 4: Release Management
Preparing calculator releases with proper versioning and changelog management.

### Scenario 5: Code Review
Reviewing pull requests for new calculator features and providing constructive feedback.

## Resources

### Python Development
- [Python Official Documentation](https://docs.python.org/)
- [PEP 8 Style Guide](https://pep8.org/)
- [pytest Documentation](https://docs.pytest.org/)

### Git and GitHub
- Course lesson materials
- [Git Documentation](https://git-scm.com/doc)
- [GitHub Guides](https://guides.github.com/)

### Testing and Quality
- [Python Testing 101](https://realpython.com/python-testing/)
- [Code Coverage with pytest-cov](https://pytest-cov.readthedocs.io/)
- [Black Code Formatter](https://black.readthedocs.io/)

## Support

If you encounter issues:
1. Check the troubleshooting section in relevant lessons
2. Review Python and Git documentation
3. Ask questions in course discussion forums
4. Create issues in the project repository

Remember: This project is designed to be challenging but achievable. Take your time to understand each concept before moving to the next phase.
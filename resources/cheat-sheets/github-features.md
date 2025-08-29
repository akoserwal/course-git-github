# GitHub Features Reference Guide

A comprehensive overview of GitHub's collaboration and project management features.

## Repository Management

### Repository Creation
- **Public repositories**: Visible to everyone
- **Private repositories**: Restricted access
- **Templates**: Create repositories from templates
- **Import**: Import from other version control systems

### Repository Settings
- **Collaborators**: Manage user access
- **Teams**: Organize collaborators into teams
- **Branch protection**: Protect important branches
- **Webhooks**: Trigger external services on events

## Code Collaboration

### Pull Requests
| Feature | Description | Use Case |
|---------|-------------|----------|
| **Draft PRs** | Work-in-progress pull requests | Early feedback, collaboration |
| **Reviewers** | Request specific people to review | Code quality, knowledge sharing |
| **Assignees** | Assign responsibility for PR | Task management |
| **Labels** | Categorize pull requests | Organization, filtering |
| **Milestones** | Associate with project milestones | Release planning |

### Code Review
- **Line comments**: Comment on specific code lines
- **Suggestions**: Propose code changes directly
- **Review status**: Approve, request changes, or comment
- **Required reviews**: Enforce review requirements
- **CODEOWNERS**: Automatic review assignment

### Branches
- **Default branch**: Main development branch
- **Branch protection rules**: Prevent unwanted changes
- **Auto-delete head branches**: Clean up after merges
- **Branch comparisons**: Compare any two branches

## Issue Tracking

### Issue Management
| Feature | Description | Best Practice |
|---------|-------------|---------------|
| **Issue templates** | Standardized issue formats | Bug reports, feature requests |
| **Labels** | Categorize and prioritize | bug, enhancement, documentation |
| **Milestones** | Group issues by goals | Version releases, sprints |
| **Assignees** | Assign responsibility | Task ownership |
| **Projects** | Kanban-style boards | Project management |

### Issue Features
- **Linked pull requests**: Connect issues to PRs
- **Closing keywords**: Auto-close issues with commits
- **Issue references**: Cross-reference between issues
- **Saved replies**: Quick responses to common questions

## Project Management

### GitHub Projects
- **Classic projects**: Board-based project management
- **Projects (beta)**: Advanced project management with custom fields
- **Views**: Multiple ways to view project data
- **Automation**: Automated workflows for project boards

### Milestones
- **Progress tracking**: Visual progress indicators
- **Due dates**: Set milestone deadlines
- **Issue grouping**: Organize related issues
- **Release planning**: Plan version releases

## GitHub Actions (CI/CD)

### Workflow Features
```yaml
# Example workflow structure
name: CI/CD Pipeline
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Run tests
        run: npm test
```

### Common Actions
| Action | Purpose | Usage |
|--------|---------|-------|
| `actions/checkout` | Check out repository | Access code in workflow |
| `actions/setup-node` | Set up Node.js | JavaScript/TypeScript projects |
| `actions/upload-artifact` | Save build outputs | Share files between jobs |
| `actions/deploy-pages` | Deploy to GitHub Pages | Static site deployment |

### Workflow Triggers
- **Push**: When code is pushed
- **Pull request**: On PR creation/update
- **Schedule**: Run on schedule (cron)
- **Manual**: Manually triggered workflows
- **Release**: When releases are created

## Security Features

### Security Scanning
- **Dependabot**: Automatic dependency updates
- **Security advisories**: Vulnerability notifications
- **Code scanning**: Static analysis security testing
- **Secret scanning**: Detect committed secrets

### Access Control
- **Personal access tokens**: API authentication
- **Deploy keys**: Repository-specific SSH keys
- **SSH keys**: Account-level authentication
- **Two-factor authentication**: Enhanced security

## GitHub Pages

### Deployment Options
- **Source branch**: Deploy from specific branch
- **GitHub Actions**: Custom deployment workflows
- **Custom domains**: Use your own domain
- **HTTPS enforcement**: Secure connections

### Supported Technologies
- **Static sites**: HTML, CSS, JavaScript
- **Jekyll**: Built-in Jekyll support
- **Custom generators**: Hugo, Gatsby, Next.js
- **SPA frameworks**: React, Vue, Angular

## Documentation

### Repository Documentation
| File | Purpose | Location |
|------|---------|----------|
| `README.md` | Project overview | Repository root |
| `CONTRIBUTING.md` | Contribution guidelines | Repository root |
| `CODE_OF_CONDUCT.md` | Community standards | Repository root |
| `LICENSE` | License information | Repository root |
| `SECURITY.md` | Security policy | Repository root |

### GitHub Wiki
- **Collaborative documentation**: Team-editable wiki
- **Markdown support**: Rich formatting
- **Version history**: Track documentation changes
- **Search**: Find information quickly

## Releases and Packaging

### Releases
- **Release notes**: Document changes
- **Binary attachments**: Include compiled assets
- **Pre-releases**: Mark unstable versions
- **Automatic notes**: Generate from PRs and issues

### GitHub Packages
- **Package registry**: Host packages
- **Multiple formats**: npm, Docker, Maven, etc.
- **Private packages**: Secure package hosting
- **Integration**: Seamless CI/CD integration

## Notifications and Communication

### Notification Settings
- **Watch levels**: Choose notification frequency
- **Custom routing**: Direct notifications to email/web
- **Thread subscriptions**: Follow specific conversations
- **Mentions**: Get notified when mentioned

### Discussion Features
- **Issue comments**: Threaded discussions
- **PR reviews**: Structured code feedback
- **Discussions**: Forum-style conversations
- **Reactions**: Express sentiment quickly

## GitHub CLI

### Common Commands
```bash
# Repository operations
gh repo create my-project
gh repo clone owner/repo
gh repo view

# Issue management
gh issue create --title "Bug report" --body "Description"
gh issue list --assignee @me
gh issue close 123

# Pull request workflow
gh pr create --title "Feature" --body "Description"
gh pr list
gh pr checkout 456
gh pr merge 456

# Release management
gh release create v1.0.0 --notes "Release notes"
gh release list
```

## Advanced Features

### GitHub Apps
- **Custom integrations**: Build custom GitHub integrations
- **Fine-grained permissions**: Specific access control
- **Installation**: Install on specific repositories
- **Webhooks**: Real-time event notifications

### GitHub API
- **REST API**: Traditional API access
- **GraphQL API**: Flexible data queries
- **Rate limiting**: Request limitations
- **Authentication**: Token-based access

### Enterprise Features
- **SAML SSO**: Single sign-on integration
- **LDAP sync**: Directory integration
- **Audit log**: Track organization activity
- **Advanced security**: Enhanced security features

## Marketplace

### GitHub Marketplace
- **Actions**: Pre-built workflow components
- **Apps**: Third-party integrations
- **Free and paid**: Various pricing models
- **Categories**: Development, monitoring, security

### Popular Categories
- **CI/CD**: Continuous integration and deployment
- **Code quality**: Linting, testing, analysis
- **Security**: Vulnerability scanning, compliance
- **Project management**: Planning, tracking tools

## Mobile App

### GitHub Mobile Features
- **Repository browsing**: View code on mobile
- **Issue management**: Create and manage issues
- **Pull request reviews**: Review code on the go
- **Notifications**: Stay updated anywhere

## Best Practices

### Repository Organization
- Use clear, descriptive repository names
- Include comprehensive README files
- Set up proper branch protection rules
- Configure automated security scanning

### Collaboration Workflow
- Create detailed pull request descriptions
- Use meaningful commit messages
- Respond promptly to code reviews
- Keep pull requests focused and small

### Project Management
- Use labels consistently across repositories
- Set up milestones for release planning
- Create issue templates for standardization
- Regularly clean up closed issues and PRs

### Security Practices
- Enable two-factor authentication
- Use personal access tokens instead of passwords
- Regularly review repository access
- Keep dependencies updated with Dependabot

Remember: GitHub continuously adds new features. Check the [GitHub Blog](https://github.blog) and [GitHub Docs](https://docs.github.com) for the latest updates and detailed documentation.
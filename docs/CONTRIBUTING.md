# Contributing Guide

## Getting Started

1. **Fork the repository** on GitHub
2. **Clone your fork** locally
3. **Create a feature branch** (`git checkout -b feature/amazing-feature`)
4. **Make your changes** and commit
5. **Push to your fork** and create a Pull Request

## Development Setup

### Backend

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run linting
flake8 app --max-line-length=100

# Format code
black app

# Run tests
pytest tests/ --cov=app
```

### Frontend

```bash
cd frontend

# Install dependencies
npm install

# Run linting
npm run lint

# Format code
npm run format

# Run tests
npm run test

# Build
npm run build
```

## Code Standards

### Python (Backend)

- **Style Guide**: PEP 8
- **Linting**: flake8, pylint
- **Formatting**: black
- **Type hints**: Required for all functions
- **Docstrings**: Google style for all modules and public functions
- **Max line length**: 100 characters

Example:
```python
def detect_faces(image_path: str, confidence_threshold: float = 0.5) -> List[Face]:
    """
    Detect faces in an image.
    
    Args:
        image_path: Path to the image file
        confidence_threshold: Minimum confidence score (0-1)
    
    Returns:
        List of detected Face objects
    
    Raises:
        FileNotFoundError: If image file doesn't exist
        ValueError: If confidence_threshold is invalid
    """
    pass
```

### TypeScript/JavaScript (Frontend)

- **Style Guide**: Prettier + ESLint
- **Formatting**: 2-space indentation
- **Naming**: camelCase for variables/functions, PascalCase for components
- **Imports**: Organized and no unused imports
- **Comments**: JSDoc style for reusable functions

Example:
```typescript
/**
 * Fetch user data from API
 * @param userId - The user ID
 * @returns User data or null if not found
 */
async function fetchUser(userId: number): Promise<User | null> {
  // Implementation
}
```

## Commit Messages

Use conventional commits format:

```
<type>(<scope>): <subject>

<body>

<footer>
```

Types:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation
- `style`: Code style (no logic change)
- `refactor`: Code refactoring
- `perf`: Performance improvement
- `test`: Test addition/modification
- `chore`: Build/dependency/config changes

Example:
```
feat(search): add vector similarity scoring

Implement cosine similarity for face embeddings
to improve search accuracy.

Fixes #42
```

## Pull Request Process

1. **Update documentation** if needed
2. **Add tests** for new functionality (aim for >80% coverage)
3. **Ensure all tests pass** locally
4. **Follow code standards** (lint, format)
5. **Provide clear PR description**:
   - What problem does this solve?
   - How was it tested?
   - Any breaking changes?
6. **Respond to feedback** promptly
7. **Squash commits** if requested

## Testing Requirements

### Backend

```bash
# Run all tests
pytest tests/

# With coverage
pytest tests/ --cov=app --cov-report=html

# Specific test file
pytest tests/test_auth.py

# Specific test
pytest tests/test_auth.py::test_login_success
```

### Frontend

```bash
# Run tests
npm run test

# Watch mode
npm run test -- --watch

# With coverage
npm run test:coverage

# E2E tests
npm run test:e2e
```

Minimum requirements:
- **Unit tests**: All utility functions and business logic
- **Integration tests**: API endpoints and services
- **Coverage**: >80% for critical paths
- **E2E tests**: Key user flows

## Database Migrations

When modifying models:

```bash
# Generate migration
alembic revision --autogenerate -m "Add new field to users"

# Review generated migration in migrations/versions/

# Apply migration
alembic upgrade head

# Rollback if needed
alembic downgrade -1
```

## Documentation

- **Code comments**: Explain the "why", not the "what"
- **Function docstrings**: Describe parameters, return values, and exceptions
- **README updates**: For significant changes
- **API docs**: Update OpenAPI/Swagger docs
- **Architecture**: Major changes to structure

## Performance Considerations

- **Database queries**: Use indexes, avoid N+1 queries
- **Caching**: Cache expensive operations
- **API responses**: Minimize payload size
- **Frontend**: Lazy load components, optimize images
- **Async operations**: Use Celery for long-running tasks

## Security

- **Authentication**: Use secure methods (JWT, OAuth)
- **Authorization**: Implement proper access control
- **Input validation**: Validate all user inputs
- **SQL Injection**: Use parameterized queries
- **XSS Prevention**: Sanitize user content
- **CSRF**: Use CSRF tokens for state-changing operations
- **Secrets**: Never commit API keys or passwords

## Reporting Issues

### Bug Reports

Include:
- Detailed description of the issue
- Steps to reproduce
- Expected behavior
- Actual behavior
- Environment (OS, browser, versions)
- Screenshots/logs if applicable

### Feature Requests

Include:
- Clear description of desired feature
- Use cases/scenarios
- Mockups/wireframes if applicable
- Potential alternatives

## Review Process

Code reviews focus on:

1. **Functionality**: Does it work as intended?
2. **Tests**: Are tests adequate and passing?
3. **Code quality**: Is it readable, maintainable, following standards?
4. **Performance**: Are there any performance concerns?
5. **Security**: Are there security vulnerabilities?
6. **Documentation**: Is it properly documented?

## Community

- Be respectful and inclusive
- No harassment or discrimination
- Help others when possible
- Share knowledge and best practices
- Provide constructive feedback

## Resources

- [GitHub Flow Guide](https://guides.github.com/introduction/flow/)
- [Conventional Commits](https://www.conventionalcommits.org/)
- [Google Python Style Guide](https://google.github.io/styleguide/pyguide.html)
- [PEP 8](https://pep8.org/)
- [TypeScript Handbook](https://www.typescriptlang.org/docs/)

---

**Thank you for contributing to FaceSearch Pro! 🙏**

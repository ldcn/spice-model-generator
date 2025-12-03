# Contributing to SPICE Model Generator

Thank you for your interest in contributing!  This document provides guidelines for contributing to the project.

## Getting Started

1. Fork the repository
2. Clone your fork:
   ```bash
   git clone https://github.com/YOUR_USERNAME/spice-model-generator.git
   cd spice-model-generator
   ```

3. Create a virtual environment and install dependencies:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -e ".[dev]"
   ```

4. Install pre-commit hooks:
   ```bash
   pre-commit install
   ```

## Development Workflow

1. Create a new branch for your feature or bugfix:
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. Make your changes and ensure tests pass:
   ```bash
   pytest
   ```

3. Format and lint your code:
   ```bash
   black src tests examples
   flake8 src tests examples
   mypy src
   ```

4.  Commit your changes:
   ```bash
   git add .
   git commit -m "Description of your changes"
   ```

5. Push to your fork and create a pull request

## Code Standards

### Style Guide
- Follow PEP 8
- Use Black for formatting (line length: 100)
- Use type hints for all function signatures
- Write docstrings for all public functions and classes

### Documentation
- Update README. md if adding new features
- Add docstrings in Google or NumPy style
- Include examples for new functionality
- Update CHANGELOG.md

### Testing
- Write tests for new features
- Maintain or improve code coverage
- Run the full test suite before submitting PR
- Include both success and failure test cases

### Commit Messages
- Use clear, descriptive commit messages
- Start with a verb in present tense (Add, Fix, Update, etc.)
- Reference issue numbers when applicable

## Types of Contributions

### Bug Reports
- Use the issue tracker
- Include Python version, OS, and error messages
- Provide minimal reproducible example

### Feature Requests
- Describe the use case
- Explain why it would be useful
- Consider if it fits the project scope

### Code Contributions
- New IC models (transistors, voltage regulators, etc.)
- Improved SPICE generation
- Better validation and error handling
- Documentation improvements
- Test coverage improvements

## Testing

Run tests with:
```bash
pytest                          # Run all tests
pytest tests/test_opamp.py     # Run specific test file
pytest -v                       # Verbose output
pytest --cov                    # With coverage report
```

## Questions?

Feel free to open an issue for questions or clarifications. 

Thank you for contributing!  🎉
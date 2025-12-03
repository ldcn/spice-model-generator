#!/bin/bash

# Setup script for SPICE Model Generator repository
# Run this in your cloned repository directory

echo "Setting up SPICE Model Generator repository..."

# Create directory structure
mkdir -p src/spice_model_generator/{models,generators,parsers,utils}
mkdir -p tests
mkdir -p examples
mkdir -p docs
mkdir -p .github/workflows

# Create all __init__.py files
touch src/spice_model_generator/__init__.py
touch src/spice_model_generator/models/__init__.py
touch src/spice_model_generator/generators/__init__.py
touch src/spice_model_generator/parsers/__init__.py
touch src/spice_model_generator/utils/__init__.py
touch tests/__init__.py

echo "✅ Directory structure created"
echo "📁 Created: src/spice_model_generator/ with submodules"
echo "📁 Created: tests/, examples/, docs/"
echo "📁 Created: .  github/workflows/"
echo ""
echo "Next steps:"
echo "1. Copy all the provided file contents into their respective locations"
echo "2. Run: pip install -e '.[dev]'"
echo "3. Run: pre-commit install"
echo "4. Run: pytest to verify tests pass"
echo "5.  Commit and push to GitHub"
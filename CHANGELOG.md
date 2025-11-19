# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added - 2025-11-19

#### Task 1: Git and GitHub Setup
- **Folder Structure**: Created complete project folder structure as per requirements
  - `.vscode/` - VS Code configuration settings
  - `.github/workflows/` - CI/CD pipeline configuration (unittests.yml)
  - `src/` - Source code directory with `__init__.py`
  - `notebooks/` - Jupyter notebooks directory with `__init__.py` and README
  - `tests/` - Unit tests directory with `__init__.py`
  - `scripts/` - Utility scripts directory with `__init__.py` and README

- **Configuration Files**:
  - `.gitignore` - Comprehensive Python and project-specific ignore patterns (configured to track .vscode/settings.json)
  - `requirements.txt` - Initial dependencies including:
    - Core data science libraries (pandas, numpy)
    - Visualization tools (matplotlib, seaborn, plotly)
    - NLP and sentiment analysis libraries (nltk, textblob, vaderSentiment, transformers)
    - Financial analysis tools (yfinance, ta-lib, pandas-ta)
    - Statistical analysis libraries (scipy, statsmodels)
    - Testing framework (pytest, pytest-cov)
    - Code quality tools (black, flake8, pylint)
  
- **VS Code Settings**:
  - Python interpreter configuration
  - Linting and formatting settings (pylint, black)
  - Format on save enabled
  - Exclude patterns for `__pycache__` and `.pyc` files

- **CI/CD Pipeline**:
  - GitHub Actions workflow for unit tests
  - Automated testing on push and pull requests to main/develop branches
  - Python 3.9 setup with dependency installation

- **Documentation**:
  - `README.md` - Comprehensive project documentation including:
    - Project overview and business objectives
    - Dataset structure description
    - Setup instructions
    - Key dates and learning objectives
    - Team and communication information
  - `CHANGELOG.md` - This file to track all project changes
  - README files in `notebooks/` and `scripts/` directories

### Next Steps
- [ ] Initialize Git repository
- [ ] Create initial commit
- [ ] Set up remote repository on GitHub
- [ ] Configure GitHub Actions secrets if needed
- [ ] Begin Task 2: Data Understanding and EDA


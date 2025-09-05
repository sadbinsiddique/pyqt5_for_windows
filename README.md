# PyQt5 MVVM Project Template for Windows

A professional PyQt5 desktop application template implementing the MVVM (Model-View-ViewModel) architecture pattern. This template provides a clean, organized project structure with UI files, resource management, and modern Python development tools for efficient Windows GUI development.

## Prerequisites

- Python 3.11 or higher
- UV package manager
- Visual Studio Code (recommended)

## Project Structure

```text
pyqt5_for_windows
|
├── .gitignore
├── .python-version
├── main.py
├── pyproject.toml
├── README.md
├── requirements.txt
├── .vscode/
│   ├── launch.json
│   ├── settings.json
│   └── tasks.json
├── view/
│   ├── dashboard.ui
│   └── qrc/
│       ├── logo.png
│       ├── main.qrc
│       └── main_rc.py
└── viewmodel/
    ├── __init__.py
    └── dashboard.py
```

### Generate Project Tree

```bash
# Display tree structure
tree /F /A

# Save to file
tree /F /A > project-tree.txt
```

## Quick Start

### 1. Install UV Package Manager

```bash
pip install uv
```

### 2. Clone Repository

```bash
git clone https://github.com/sadbinsiddique/pyqt5_for_windows.git
cd pyqt5_for_windows
```

### 3. Setup Environment

```bash
# Create virtual environment
uv venv

# Install dependencies
uv pip install -r requirements.txt

# Alternative: Install PyQt5 directly
uv pip install PyQt5 PyQt5-tools
```

### 4. Run Application

```bash
python main.py
```

Or press `F5` in Visual Studio Code.

## System Requirements

- Windows 7/8/10/11
- 2GB RAM minimum
- 100MB disk space

## Code Quality with Ruff (Recommended)

Ruff is a high-performance Python linter and formatter that catches errors and enforces code style.

### Installation

```bash
uv tool install ruff
uv tool install ruff-lsp
```

Verify installation:
```bash
ruff --version
ruff-lsp --version
```

### Basic Usage

```bash
# Check code for issues
ruff check .

# Auto-fix common problems
ruff check --fix .

# Format code
ruff format .
```

### VS Code Integration

1. **Install Extensions**
   - Ruff (by Astral Software)
   - Python (by Microsoft)

2. **Select Python Interpreter**
   - Press `Ctrl+Shift+P`
   - Type "Python: Select Interpreter"
   - Choose your UV virtual environment

3. **Configure Settings**

Add to your VS Code `settings.json`:

```json
{
    "python.linting.enabled": true,
    "python.analysis.typeCheckingMode": "basic",
    "python.analysis.autoImportCompletions": true,
    
    "ruff.enable": true,
    "ruff.organizeImports": true,
    
    "editor.defaultFormatter": "charliermarsh.ruff",
    "[python]": 
    {
        "editor.defaultFormatter": "charliermarsh.ruff",
        "editor.formatOnSave": true
    },
    
    "python.languageServer": "Pylance",
    "python.linting.ruffEnabled": true,
    "python.linting.ruffArgs": ["--fix"]
}
```

### Ruff Configuration

The project includes a `pyproject.toml` with Ruff settings:

```toml
[tool.ruff]
line-length = 100
target-version = "py311"
select = [
    "E",   # pycodestyle errors
    "W",   # pycodestyle warnings
    "F",   # pyflakes
    "N",   # pep8-naming
    "B",   # flake8-bugbear
    "C90", # complexity
    "SIM", # simplify
    "UP",  # pyupgrade
    "I",   # isort
]

ignore = [
    "E501",  # line too long (handled by formatter)
]

[tool.ruff.lint.per-file-ignores]
"__init__.py" = ["F401"]
"ui_*.py" = ["E501", "N", "D", "ANN"]
```

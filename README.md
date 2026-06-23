# Edutech Solution Python Development Internship
## Task 16: Project Deployment & Documentation

This repository contains the finalized code structure, professional packaging, test suites, and documentation for the Python Flask REST API built as part of the internship curriculum.

---

## 📂 Project Structure

To adhere to industry-standard Python development guidelines, the application has been refactored from a single-file script into an **Application Factory** pattern.

```text
Python_Task16/
│
├── app/                      # Application Package
│   ├── __init__.py           # Application Factory initialization
│   ├── config.py             # Configuration classes (Dev, Test, Prod)
│   └── routes.py             # Route Blueprints and handler logic
│
├── tests/                    # Unit Testing Suite
│   ├── __init__.py           # Package marker for tests
│   └── test_routes.py        # End-to-end endpoint tests
│
├── .gitignore                # Git untracked files manager
├── pyproject.toml            # Declarative package metadata (PEP 621)
├── requirements.txt          # Pinned runtime dependencies
├── run.py                    # Entry point script
└── README.md                 # Complete project documentation
```

---

## 🛠️ Installation & Setup

Follow these steps to set up the repository locally on a Windows machine.

### 1. Clone & Initialize Git Repository
To initialize a Git repository and commit the code:
```bash
# Initialize a new Git repository
git init

# Add all files to staging area
git add .

# Create an initial commit
git commit -m "feat: initial commit of professionally structured Flask REST API"
```

### 2. Create and Activate a Virtual Environment
```powershell
# Create virtual environment
python -m venv venv

# Activate virtual environment (PowerShell)
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies
```bash
# Install required dependencies
pip install -r requirements.txt
```

---

## 🚀 Running the Application

To start the Flask development server, execute the entry point script:
```bash
python run.py
```
By default, the server will launch on `http://127.0.0.1:5000/`.

### Available API Endpoints

| Endpoint | Method | Description | Content-Type | Response Format |
|---|---|---|---|---|
| `/` | `GET` | Welcome message | `text/plain` | Plain Text |
| `/student` | `GET` | Fetches internship student details | `application/json` | JSON |
| `/add` | `POST` | Echoes back received JSON data | `application/json` | JSON |

#### Example Request for `/add` (POST):
```bash
curl -X POST http://127.0.0.1:5000/add \
     -H "Content-Type: application/json" \
     -d '{"hobby": "Coding", "skills": ["Python", "Flask"]}'
```

---

## 🧪 Testing

The repository includes a comprehensive unit testing suite using the built-in `unittest` library. Run the tests using the command below:
```bash
python -m unittest tests/test_routes.py
```

---

## 📚 Deliverables

### 1. Purpose of `requirements.txt`?
In Python projects, **`requirements.txt`** is a text file that lists all the external libraries and packages required to run the application, along with their version constraints.

#### Key Purposes:
- **Reproducibility:** Ensures that other developers, CI/CD systems, and deployment servers install the exact same versions of packages, eliminating "works on my machine" errors.
- **Dependency Management:** Simplifies the setup process by allowing installation of all packages with a single command: `pip install -r requirements.txt`.
- **Version Pinning:** Allows developers to specify exact versions (e.g., `Flask==3.0.3`) or range constraints (e.g., `Flask>=3.0.0`) to prevent breaking changes in minor updates of upstream dependencies from crashing the system.

---

### 2. What are Docstrings?
A **Docstring** (documentation string) is a multi-line string literal placed as the first statement in a module, class, method, or function definition. In Python, docstrings are written within triple quotes (`"""`).

#### Key Roles & Characteristics:
- **In-code Documentation:** Unlike comments (`#`) which explain *how* a specific block of code works, docstrings document *what* a function, class, or module does, including input arguments, exceptions raised, and return values.
- **Accessible Programmatically:** Docstrings are attached to the object's `__doc__` attribute and can be accessed dynamically in runtime or interactive shells via `help(object)`.
- **Automatic Documentation Generation:** Standard tools like Sphinx, Pydoc, and MkDocs parse docstrings to generate professional HTML documentation.

#### Example from this project:
```python
def create_app(config_name: str = 'development') -> Flask:
    """
    Application factory function.
    
    Args:
        config_name (str): The configuration environment to load.
        
    Returns:
        Flask: The configured Flask application instance.
    """
```

---

## 📦 Professional Packaging (PEP 621)

This project has been packaged using **`pyproject.toml`**, the modern standard for configuring Python packaging, build systems, and metadata under PEP 621.

### Why `pyproject.toml` is superior to `setup.py`:
1. **Declarative Metadata:** Configuration is written in TOML (plain text) rather than executing an imperative python file (`setup.py`), enhancing security and compatibility.
2. **Standardization:** Serves as a single unified configuration file for packaging metadata, dev tool configs (like `pytest`, `black`, and `flake8`), and build-system backends (like Setuptools, Flit, or Poetry).

### Building the Package
To build the distribution archives (source distribution and wheel) of this project, you can run:
```bash
# Install the build tool
pip install build

# Build package distribution
python -m build
```
This produces a compiled `.whl` and a `.tar.gz` archive in the `dist/` directory, ready to be published to a package index like PyPI.

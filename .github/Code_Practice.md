# Python Data Science Coding Best Practices
## GitHub Copilot Custom Instructions

> Based on "Fostering Better Coding Practices for Data Scientists" (HDSR, 2023)
> by Randall Pruim, Maria-Cristiana Gîrjău, and Nicholas J. Horton

---

## Core Principles

When generating Python code, always prioritize:
1. **Code Quality over "Just Working"** - Code that merely works is not sufficient
2. **Reproducibility** - Code should produce consistent results across environments
3. **Readability** - Code is read more often than it is written
4. **Maintainability** - Future-you (and others) should understand the code

---

## Naming Conventions

### General Rules
- Use descriptive, meaningful names that convey purpose
- Name length should be proportional to scope:
  - Short names (i, j, k) for small scopes (loop counters)
  - Longer descriptive names for broader scopes
- Avoid abbreviations unless universally understood
- Be consistent throughout the project
- Follow PEP 8: `snake_case` for variables/functions, `PascalCase` for classes

### Variables
```python
# Good
patient_age = 35
total_revenue = sum(sales)
max_temperature = 98.6
is_valid = True

# Bad
pa = 35
totrev = sum(sales)
x = 98.6
IsValid = True
```

### Functions
- Use verbs for function names
- Be specific about what the function does
- Use `snake_case`
```python
# Good
def calculate_mean_age(data):
    pass

def filter_missing_values(df):
    pass

def plot_correlation_matrix(data):
    pass

# Bad
def do_stuff():
    pass

def process():
    pass

def makePlot():
    pass
```

### Classes
- Use `PascalCase` for class names
- Use nouns for class names
```python
# Good
class DataProcessor:
    pass

class ModelEvaluator:
    pass

# Bad
class data_processor:
    pass

class process_data:
    pass
```

### Files and Modules
- Use lowercase with underscores
- Use descriptive names
```
# Good
data_import.py
data_cleaning.py
data_processing_utils.py

# Bad
Analysis.py
final_FINAL_v3.py
utils.py
```

---

## Code Structure and Organization

### Project Organization
```
project/
├── data/
│   ├── raw/           # Original, immutable data
│   └── processed/     # Cleaned, transformed data
├── src/
│   ├── __init__.py
│   ├── data/
│   │   ├── __init__.py
│   │   └── processing.py
│   ├── features/
│   │   ├── __init__.py
│   │   └── engineering.py
│   ├── models/
│   │   ├── __init__.py
│   │   └── train.py
│   └── visualization/
│       ├── __init__.py
│       └── plots.py
├── notebooks/
│   ├── 01_exploration.ipynb
│   └── 02_analysis.ipynb
├── tests/
│   ├── __init__.py
│   └── test_processing.py
├── output/
│   ├── figures/
│   └── tables/
├── requirements.txt
├── environment.yml
└── README.md
```

### Script Structure
```python
"""
Module docstring explaining purpose.
"""

# === Imports ===
# Standard library
import os
from pathlib import Path

# Third-party
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Local
from src.data import processing


# === Constants ===
DATA_DIR = Path("data/raw")
OUTPUT_DIR = Path("output/figures")
RANDOM_SEED = 42


# === Functions ===
def main():
    """Main execution function."""
    # Data Import
    data = load_data()
    
    # Data Cleaning
    clean_data = clean_dataset(data)
    
    # Analysis
    results = analyze_data(clean_data)
    
    # Save results
    save_results(results)


if __name__ == "__main__":
    main()
```

---

## Comments and Documentation

### When to Comment
- **DO**: Explain WHY, not WHAT
- **DO**: Document assumptions and limitations
- **DO**: Cite sources for complex algorithms
- **DON'T**: State the obvious

```python
# Good
# Using log transformation because data is right-skewed
# Reference: Smith et al. (2020), Applied Statistics, p. 145
log_income = np.log1p(income)  # log1p handles zeros

# Bad
# Calculate log of income
log_income = np.log(income)
```

### Docstrings (PEP 257)
Use docstrings for all public modules, functions, classes, and methods

```python
def calculate_age_standardized_rate(events, population, standard_pop):
    """
    Calculate age-standardized rate per 100,000 population.
    
    Uses direct standardization method to adjust for age distribution
    differences between populations.
    
    Parameters
    ----------
    events : array-like
        Count of events in each age group.
    population : array-like
        Population size in each age group.
    standard_pop : array-like
        Standard population weights for each age group.
        Must sum to 1.0.
    
    Returns
    -------
    float
        Age-standardized rate per 100,000 population.
    
    Examples
    --------
    >>> events = np.array([10, 20, 30])
    >>> population = np.array([1000, 2000, 3000])
    >>> standard_pop = np.array([0.3, 0.4, 0.3])
    >>> calculate_age_standardized_rate(events, population, standard_pop)
    1833.33
    
    References
    ----------
    Ahmad et al. (2001). Age standardization of rates: A new WHO standard.
    """
    rates = (events / population) * 100000
    asr = np.sum(rates * standard_pop)
    return asr
```

### Type Hints
Use type hints for better code clarity
```python
from typing import List, Dict, Optional, Tuple
import pandas as pd
import numpy as np

def process_dataframe(
    df: pd.DataFrame,
    columns: List[str],
    threshold: Optional[float] = None
) -> Tuple[pd.DataFrame, Dict[str, float]]:
    """
    Process dataframe with specified columns.
    
    Parameters
    ----------
    df : pd.DataFrame
        Input dataframe to process.
    columns : List[str]
        Columns to include in processing.
    threshold : Optional[float], default=None
        Threshold value for filtering. If None, no filtering applied.
    
    Returns
    -------
    Tuple[pd.DataFrame, Dict[str, float]]
        Processed dataframe and summary statistics.
    """
    # Implementation
    pass
```

---

## Code Style and Formatting (PEP 8)

### Spacing and Indentation
```python
# Good
result = np.mean(data, axis=0)
if x > 10:
    print("High value")
else:
    print("Low value")

# List comprehension
squares = [x**2 for x in range(10)]

# Bad
result=np.mean(data,axis=0)
if x>10:print("High value")
else:print("Low value")

squares = [ x**2 for x in range( 10 ) ]
```

### Line Length
- Keep lines under 79 characters (PEP 8) or 88 (Black formatter)
- Break long function calls and expressions logically
```python
# Good
model = LinearRegression(
    fit_intercept=True,
    copy_X=True,
    n_jobs=-1
)

# Prefer preprocessing pipelines instead of the deprecated `normalize` parameter
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression

pipeline = make_pipeline(StandardScaler(), LinearRegression(n_jobs=-1))

# Good - implied line continuation
result = (some_long_variable_name 
          + another_long_variable_name 
          - yet_another_variable)

# Bad
model = LinearRegression(fit_intercept=True, normalize=False, copy_X=True, n_jobs=-1)
```

### Imports
- Group imports: standard library, third-party, local
- One import per line (except multiple classes from same module)
- Alphabetical order within groups
```python
# Good
import os
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split, cross_val_score

from src.data import processing
from src.models import train

# Bad
import sys, os
from pathlib import *
import pandas as pd
import numpy as np
from src.data import processing
```

---

## Reproducibility Practices

### Random Seeds
Always set seeds for reproducible random operations
```python
import random
import numpy as np

# Set all random seeds
RANDOM_SEED = 42
random.seed(RANDOM_SEED)
np.random.seed(RANDOM_SEED)

# For libraries that use their own random state
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, 
    test_size=0.2, 
    random_state=RANDOM_SEED
)
```

### Package Management
Document package versions explicitly
```python
# requirements.txt
numpy==1.24.0
pandas==2.1.0
scikit-learn==1.3.0
matplotlib==3.7.0
seaborn==0.12.0

# Or use environment.yml for conda
"""
name: my_project
channels:
  - conda-forge
dependencies:
  - python=3.11
  - numpy=1.24.0
  - pandas=2.1.0
  - scikit-learn=1.3.0
  - pip:
    - specific-pip-package==1.0.0
"""
```

### Virtual Environments
Always use virtual environments
```bash
# Using venv
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt

# Using conda
conda env create -f environment.yml
conda activate my_project
```

### Relative Paths
Never use absolute paths; use `pathlib` for path handling
```python
from pathlib import Path

# Good
PROJECT_ROOT = Path(__file__).parent.parent
DATA_DIR = PROJECT_ROOT / "data" / "raw"
OUTPUT_DIR = PROJECT_ROOT / "output" / "figures"

data = pd.read_csv(DATA_DIR / "survey_responses.csv")
plt.savefig(OUTPUT_DIR / "plot1.png")

# Bad
data = pd.read_csv("/Users/username/Desktop/project/data.csv")
plt.savefig("C:/Users/username/Documents/plot.png")
```

---

## Data Analysis Best Practices

### Exploratory Data Analysis
Always examine data before analysis
```python
import pandas as pd
import numpy as np

# Check structure and summary
print(df.info())
print(df.describe())
print(df.head())

# Check for missing values
print(df.isnull().sum())
print(f"Missing percentage:\n{df.isnull().sum() / len(df) * 100}")

# Check data types
print(df.dtypes)

# Visualize distributions
import matplotlib.pyplot as plt
import seaborn as sns

fig, axes = plt.subplots(2, 2, figsize=(12, 10))
for idx, col in enumerate(df.select_dtypes(include=[np.number]).columns[:4]):
    ax = axes[idx // 2, idx % 2]
    df[col].hist(bins=30, ax=ax)
    ax.set_title(f'Distribution of {col}')
plt.tight_layout()
plt.show()
```

### Defensive Programming
Validate assumptions and inputs
```python
# Check data quality with assertions
assert all(df['value'] > 0), "All values must be positive"
assert not df['value'].isnull().any(), "No missing values allowed"
assert len(df) >= 30, "Sample size must be at least 30"

# Use exceptions for runtime validation
def process_data(df: pd.DataFrame) -> pd.DataFrame:
    """Process input data with validation."""
    if df.empty:
        raise ValueError("Input dataframe is empty")
    
    if 'outcome' not in df.columns:
        raise KeyError("'outcome' column not found in dataframe")
    
    if df['outcome'].isnull().any():
        raise ValueError(
            "Missing values detected in outcome variable. "
            "Please clean data first."
        )
    
    # Process data
    return df

# Validate function inputs
def calculate_statistics(data: np.ndarray) -> dict:
    """Calculate statistics with input validation."""
    if not isinstance(data, np.ndarray):
        raise TypeError(f"Expected numpy array, got {type(data)}")
    
    if data.size == 0:
        raise ValueError("Cannot calculate statistics on empty array")
    
    if not np.isfinite(data).all():
        raise ValueError("Data contains infinite or NaN values")
    
    return {
        'mean': np.mean(data),
        'std': np.std(data),
        'median': np.median(data)
    }
```

### Pandas Best Practices
```python
# Use method chaining for clarity
cleaned_data = (
    df
    .dropna(subset=['outcome'])
    .assign(
        age_group=lambda x: pd.cut(
            x['age'], 
            bins=[0, 18, 65, np.inf],
            labels=['child', 'adult', 'senior']
        ),
        bmi_category=lambda x: pd.cut(
            x['bmi'],
            bins=[0, 18.5, 25, 30, np.inf],
            labels=['underweight', 'normal', 'overweight', 'obese']
        )
    )
    .groupby(['age_group', 'bmi_category'])
    .agg(
        mean_outcome=('outcome', 'mean'),
        count=('outcome', 'size')
    )
    .reset_index()
)

# Avoid inplace operations (they're not actually faster)
# Good
df_clean = df.drop(columns=['temp_col'])

# Avoid
df.drop(columns=['temp_col'], inplace=True)

# Use vectorized operations instead of loops
# Good
df['total'] = df['price'] * df['quantity']

# Bad
for idx in df.index:
    df.loc[idx, 'total'] = df.loc[idx, 'price'] * df.loc[idx, 'quantity']
```

---

## Version Control Integration

### .gitignore for Python Projects
```gitignore
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
ENV/
build/
dist/
*.egg-info/

# Jupyter Notebook
.ipynb_checkpoints
*.ipynb_checkpoints

# Data files
data/raw/*.csv
data/raw/*.xlsx
*.h5
*.pickle
*.pkl

# Output files
output/
results/
*.png
*.pdf

# IDE
.vscode/
.idea/
*.swp

# Environment
.env
.env.local

# OS
.DS_Store
Thumbs.db

# Keep directory structure
!data/.gitkeep
!output/.gitkeep
```

### Commit Messages
Be descriptive and specific
```bash
# Good
git commit -m "Add missing value imputation using median for age variable"
git commit -m "Fix bug in correlation calculation for categorical variables"
git commit -m "Refactor data loading function to use pathlib"

# Bad
git commit -m "Update"
git commit -m "Fix stuff"
git commit -m "Changes"
```

---

## Testing and Validation

### Unit Tests with pytest
```python
# tests/test_processing.py
import pytest
import numpy as np
import pandas as pd
from src.data.processing import calculate_age_standardized_rate, clean_data

def test_calculate_asr_basic():
    """Test ASR calculation with simple values."""
    events = np.array([10, 20, 30])
    population = np.array([1000, 2000, 3000])
    standard_pop = np.array([0.3, 0.4, 0.3])
    
    result = calculate_age_standardized_rate(events, population, standard_pop)
    
    expected = (10/1000 * 0.3 + 20/2000 * 0.4 + 30/3000 * 0.3) * 100000
    assert np.isclose(result, expected)

def test_calculate_asr_zero_population():
    """Test ASR handles zero population gracefully."""
    events = np.array([10, 20])
    population = np.array([0, 100])
    standard_pop = np.array([0.5, 0.5])
    
    with pytest.raises(ZeroDivisionError):
        calculate_age_standardized_rate(events, population, standard_pop)

def test_clean_data_removes_nulls():
    """Test that clean_data removes null values."""
    df = pd.DataFrame({
        'age': [25, 30, None, 40],
        'outcome': [1, 2, 3, 4]
    })
    
    result = clean_data(df)
    
    assert result['age'].isnull().sum() == 0
    assert len(result) == 3

@pytest.fixture
def sample_dataframe():
    """Fixture providing sample data for tests."""
    return pd.DataFrame({
        'age': [25, 30, 35, 40],
        'outcome': [1.5, 2.0, 2.5, 3.0]
    })

def test_with_fixture(sample_dataframe):
    """Test using a fixture."""
    assert len(sample_dataframe) == 4
    assert 'age' in sample_dataframe.columns
```

### Data Validation Tests
```python
def validate_data_quality(df: pd.DataFrame) -> None:
    """
    Validate data meets quality requirements.
    
    Raises
    ------
    AssertionError
        If data fails quality checks.
    """
    # Check no missing values in critical columns
    critical_cols = ['id', 'outcome', 'date']
    assert not df[critical_cols].isnull().any().any(), \
        f"Missing values in critical columns: {df[critical_cols].isnull().sum()}"
    
    # Check data types
    assert pd.api.types.is_numeric_dtype(df['outcome']), \
        "Outcome must be numeric"
    
    # Check value ranges
    assert (df['age'] >= 0).all() and (df['age'] <= 120).all(), \
        "Age values out of valid range [0, 120]"
    
    # Check for duplicates
    assert not df.duplicated(subset=['id']).any(), \
        f"Found {df.duplicated(subset=['id']).sum()} duplicate IDs"
    
    # Check data balance
    print(f"Dataset shape: {df.shape}")
    print(f"Missing data:\n{df.isnull().sum()}")
    print(f"Duplicate rows: {df.duplicated().sum()}")
```

---

## Performance Considerations

### Optimization Principles
1. **Make it work** - Get correct results first
2. **Make it right** - Write clean, readable code
3. **Make it fast** - Only optimize bottlenecks

### Profiling Code
Identify slow operations before optimizing
```python
import cProfile
import pstats
from pstats import SortKey

def profile_function():
    """Profile code execution."""
    profiler = cProfile.Profile()
    profiler.enable()
    
    # Your code here
    results = complex_analysis(large_data)
    
    profiler.disable()
    stats = pstats.Stats(profiler)
    stats.sort_stats(SortKey.CUMULATIVE)
    stats.print_stats(10)  # Top 10 slowest functions

# Using line_profiler for line-by-line profiling
# Install: pip install line_profiler
# Usage: kernprof -l -v script.py

@profile
def slow_function(data):
    """Function to profile line by line."""
    # Each line will be timed
    result = []
    for item in data:
        processed = item ** 2
        result.append(processed)
    return result
```

### Vectorization
Use NumPy/Pandas vectorized operations instead of loops
```python
import numpy as np
import pandas as pd

# Bad - slow loop
result = []
for i in range(len(df)):
    result.append(df.loc[i, 'value'] * 2 + 10)
df['result'] = result

# Good - vectorized
df['result'] = df['value'] * 2 + 10

# Bad - iterating over dataframe
total = 0
for idx, row in df.iterrows():
    total += row['value'] * row['multiplier']

# Good - vectorized operation
total = (df['value'] * df['multiplier']).sum()

# Using apply when necessary (still slower than pure vectorization)
df['result'] = df.apply(lambda row: complex_function(row['a'], row['b']), axis=1)
```

---

## Jupyter Notebook Best Practices

### Cell Organization
```python
# Cell 1: Imports and setup
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
%matplotlib inline
%load_ext autoreload
%autoreload 2

# Cell 2: Load data
data = pd.read_csv('data/raw/dataset.csv')

# Cell 3: Explore data
data.head()

# Cell 4: Clean data
clean_data = data.dropna()

# Use markdown cells liberally to explain analysis steps
```

### Notebook Guidelines
- Keep notebooks short and focused (under 100 cells)
- Clear all output before committing to git
- Use meaningful cell output (not just variable names)
- Extract reusable code into .py modules
- Add markdown cells to explain methodology
- Restart kernel and run all cells before sharing

### Converting Notebooks to Scripts
```python
# Extract functions to .py file
# src/analysis.py
def load_and_clean_data(filepath):
    """Load and clean dataset."""
    df = pd.read_csv(filepath)
    df = df.dropna()
    return df

# Then import in notebook
from src.analysis import load_and_clean_data
data = load_and_clean_data('data/raw/dataset.csv')
```

---

## Code Review Checklist

Before committing Python code, verify:
- [ ] Follows PEP 8 style guidelines
- [ ] All functions have docstrings with parameters and returns
- [ ] Type hints used for function signatures
- [ ] Variable names are descriptive and use `snake_case`
- [ ] No hardcoded paths or credentials
- [ ] Random seeds set where needed (with documented seed value)
- [ ] All imports organized and necessary
- [ ] No unused variables or imports
- [ ] Comments explain WHY, not WHAT
- [ ] Complex operations broken into logical functions
- [ ] Data quality checks included
- [ ] Unit tests written for critical functions
- [ ] Code is reproducible
- [ ] Used vectorized operations where possible
- [ ] No pandas `SettingWithCopyWarning` issues

---

## Tools and Automation

### Code Formatting
```bash
# Black - automatic code formatter
pip install black
black script.py
black src/  # Format entire directory

# Configuration in pyproject.toml
[tool.black]
line-length = 88
target-version = ['py311']
```

### Linting
```bash
# flake8 - style guide enforcement
pip install flake8
flake8 script.py

# pylint - code analysis
pip install pylint
pylint script.py

# mypy - type checking
pip install mypy
mypy script.py
```

### Pre-commit Hooks
```yaml
# .pre-commit-config.yaml
repos:
  - repo: https://github.com/psf/black
    rev: 23.3.0
    hooks:
      - id: black
  
  - repo: https://github.com/pycqa/flake8
    rev: 6.0.0
    hooks:
      - id: flake8
  
  - repo: https://github.com/pycqa/isort
    rev: 5.12.0
    hooks:
      - id: isort
```

---

## Configuration Files

### pyproject.toml
```toml
[tool.black]
line-length = 88
target-version = ['py311']
include = '\.pyi?$'

[tool.isort]
profile = "black"
line_length = 88

[tool.pytest.ini_options]
testpaths = ["tests"]
python_files = "test_*.py"
python_functions = "test_*"

[tool.mypy]
python_version = "3.11"
warn_return_any = true
warn_unused_configs = true
```

### setup.py or pyproject.toml for packages
```python
from setuptools import setup, find_packages

setup(
    name="my_data_project",
    version="0.1.0",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[
        "numpy>=1.24.0",
        "pandas>=2.1.0",
        "scikit-learn>=1.3.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.4.0",
            "black>=23.3.0",
            "flake8>=6.0.0",
        ],
    },
    python_requires=">=3.11",
)
```

---

## Summary Principles for GitHub Copilot

When generating Python code, remember:

1. **PEP 8 Compliance** - Follow Python style guidelines strictly
2. **Descriptive Naming** - Use `snake_case`, meaningful names
3. **Document Everything** - Docstrings for all public functions/classes
4. **Type Hints** - Add type annotations for clarity
5. **Defensive Programming** - Validate inputs and assumptions
6. **Reproducibility** - Set random seeds, use relative paths
7. **Vectorization** - Prefer NumPy/Pandas operations over loops
8. **Testing** - Write unit tests for critical functionality
9. **Modularity** - Break code into reusable functions
10. **Version Control** - Write clear commit messages, use .gitignore

**Core Philosophy:**
*"Code that works is not enough. Meticulous attention to detail is an important characteristic of a data scientist."*

Write code that is:
- **Readable** - Others can understand it
- **Reproducible** - Same inputs = same outputs
- **Robust** - Handles edge cases gracefully
- **Reusable** - Can be applied to new problems
- **Maintainable** - Easy to modify and extend
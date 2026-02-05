# Robotic Package Sort

A Python solution for sorting packages in a robotic automation factory based on volume and mass criteria.

## Problem Statement

Implement a function that dispatches packages to the correct stack (STANDARD, SPECIAL, or REJECTED) according to their volume and mass for robotic handling.

### Rules

Sort the packages using the following criteria:

- A package is **bulky** if its volume (Width × Height × Length) is greater than or equal to 1,000,000 cm³ or when one of its dimensions is greater or equal to 150 cm.
- A package is **heavy** when its mass is greater or equal to 20 kg.

### Stack Assignment

- **STANDARD**: Packages that are neither bulky nor heavy (can be handled normally)
- **SPECIAL**: Packages that are either bulky OR heavy (require special handling)
- **REJECTED**: Packages that are BOTH bulky AND heavy (cannot be handled automatically)

## Project Structure

```
robotic_sort/
├── code/
│   ├── main.py              # Interactive CLI application
│   ├── test_sort.py         # Comprehensive test suite
│   └── lib/
│       ├── __init__.py      # Package initialization
│       └── utils.py         # Core sorting logic
├── pyproject.toml           # Project configuration with uv
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## Installation

### Prerequisites

- Python 3.8 or higher
- [uv](https://docs.astral.sh/uv/) package manager (recommended)

### Setup with uv (Recommended)

```bash
# Install dependencies
uv sync

# Or manually with uv
uv pip install -r requirements.txt
```

### Setup with pip

```bash
pip install -r requirements.txt
```

## Usage

### Interactive CLI

Run the interactive package sorting tool:

```bash
# Using uv
uv run python code/main.py

# Or directly with Python
python code/main.py
```

Then enter package dimensions and mass when prompted:

```
Enter width (cm): 100
Enter height (cm): 100
Enter length (cm): 100
Enter mass (kg): 10
Package category: SPECIAL
```

### Import as Module

```python
from code.lib.utils import sort

# Sort a package
result = sort(width=100, height=100, length=100, mass=10)
print(result)  # Output: SPECIAL
```

## API Reference

### `sort(width: float, height: float, length: float, mass: float) -> str`

Determines the appropriate stack for a package based on its dimensions and mass.

**Parameters:**
- `width` (float): Package width in centimeters (must be non-negative)
- `height` (float): Package height in centimeters (must be non-negative)
- `length` (float): Package length in centimeters (must be non-negative)
- `mass` (float): Package mass in kilograms (must be non-negative)

**Returns:**
- `"STANDARD"`: Package can be handled normally
- `"SPECIAL"`: Package requires special handling
- `"REJECTED"`: Package cannot be handled automatically

**Raises:**
- `ValueError`: If any dimension or mass is negative

**Examples:**

```python
# Standard package (small and light)
sort(50, 50, 50, 5)  # Returns: "STANDARD"

# Special package (bulky)
sort(150, 100, 100, 10)  # Returns: "SPECIAL"

# Special package (heavy)
sort(50, 50, 50, 20)  # Returns: "SPECIAL"

# Rejected package (both bulky and heavy)
sort(150, 150, 150, 20)  # Returns: "REJECTED"

# Invalid input
sort(100, 100, -50, 10)  # Raises: ValueError
```

## Testing

### Run Tests with pytest

```bash
# Using uv (recommended)
uv run pytest code/

# Or with pytest directly
pytest code/
```

### Run Tests with Coverage

```bash
uv run pytest code/ --cov=code/lib --cov-report=html
```

## Test Coverage

The test suite includes:

- ✅ Standard packages (neither bulky nor heavy)
- ✅ Bulky packages (by volume or dimension)
- ✅ Heavy packages (mass >= 20 kg)
- ✅ Rejected packages (both conditions)
- ✅ Edge cases (boundary values)
- ✅ Invalid inputs (negative values)

Run `pytest code/ -v` to see all test cases with descriptions.

## Code Quality

### Type Hints

All functions include type hints for better IDE support and type checking:

```python
def sort(width: float, height: float, length: float, mass: float) -> str:
```

### Documentation

Comprehensive docstrings explain:
- Function purpose and behavior
- Parameter descriptions with units
- Return value meanings
- Possible exceptions

### Comments

Inline comments explain the sorting logic and key decision points.

## Development

### Code Style

The project follows:
- PEP 8 style guidelines
- Black code formatter configuration (line length: 88)
- isort import sorting

### Running Linters

```bash
# Format with Black
uv run black code/

# Sort imports with isort
uv run isort code/
```

## Examples

### Example 1: Standard Package
```python
sort(50, 50, 50, 5)
# Width × Height × Length = 125,000 cm³ (< 1,000,000)
# No dimension >= 150 cm
# Mass = 5 kg (< 20)
# Result: "STANDARD"
```

### Example 2: Bulky by Volume
```python
sort(100, 100, 100, 10)
# Width × Height × Length = 1,000,000 cm³ (>= 1,000,000)
# No dimension >= 150 cm
# Mass = 10 kg (< 20)
# Result: "SPECIAL"
```

### Example 3: Bulky by Dimension
```python
sort(150, 50, 50, 10)
# Width = 150 cm (>= 150)
# Mass = 10 kg (< 20)
# Result: "SPECIAL"
```

### Example 4: Heavy
```python
sort(50, 50, 50, 20)
# Not bulky
# Mass = 20 kg (>= 20)
# Result: "SPECIAL"
```

### Example 5: Rejected
```python
sort(150, 150, 150, 20)
# Width × Height × Length = 3,375,000 cm³ (>= 1,000,000)
# Dimensions >= 150 cm
# Mass = 20 kg (>= 20)
# Result: "REJECTED"
```

## Troubleshooting

### Import Errors

If you get import errors, ensure the `code` directory is in your Python path:

```bash
export PYTHONPATH="${PYTHONPATH}:/path/to/robotic_sort"
```

### uv Not Found

Install uv from https://docs.astral.sh/uv/

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

## License

This project is open source and available for educational purposes.

## References

- [Python Type Hints](https://docs.python.org/3/library/typing.html)
- [pytest Documentation](https://docs.pytest.org/)
- [uv Package Manager](https://docs.astral.sh/uv/)

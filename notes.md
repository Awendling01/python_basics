# Python Learning Notes

## Setup Information

**Python Version:** 3.9  
**Package Manager:** pip3  
**Date Started:** January 30, 2026

### Installed Packages

- pandas 2.3.3
- numpy 2.0.2
- python-dateutil 2.9.0.post0
- pytz 2025.2
- tzdata 2025.3

---

## Key Concepts

### Python vs Python3

- `python3` - Current Python version (3.x)
- `pip3` - Package manager for Python 3
- Best practice: Use `python3 -m pip install` to ensure correct pip

### Package Management

```bash
# Install package
pip3 install package_name

# Or use module syntax (more reliable)
python3 -m pip install package_name

# Upgrade pip
python3 -m pip install --upgrade pip

# List installed packages
pip3 list

# Save requirements
pip3 freeze > requirements.txt

# Install from requirements
pip3 install -r requirements.txt
```

---

## Learning Path

### Completed

- [x] Setup Python environment
- [x] Installed Pandas library
- [x] Ran first Pandas tutorial

### In Progress

- [ ] Work through 01_variables.py
- [ ] Work through 02_operators.py
- [ ] Work through 03_control_flow.py
- [ ] Work through 04_functions.py
- [ ] Work through 05_data_structures.py
- [ ] Work through 06_file_handling.py
- [ ] Work through 07_error_handling.py
- [ ] Work through 08_modules.py
- [ ] Complete 09_pandas_basics.py exercises

### Next Steps

- [ ] Learn Object-Oriented Programming (OOP)
- [ ] Build a small project
- [ ] Explore data visualization (matplotlib/seaborn)
- [ ] Try web scraping or automation

---

## Quick Reference

### Running Python Files

```bash
# Run a script
python3 filename.py

# Interactive mode
python3

# Exit interactive mode
exit() or Ctrl+D
```

### Common Python Commands

```python
# Print to console
print("Hello, World!")

# Get type of variable
type(variable)

# Get help
help(function_name)

# Import library
import pandas as pd
```

---

## Pandas Quick Reference

### Creating DataFrames

```python
import pandas as pd

# From dictionary
df = pd.DataFrame({
    'Name': ['Alice', 'Bob'],
    'Age': [25, 30]
})

# From CSV
df = pd.read_csv('file.csv')
```

### Basic Operations

```python
# View data
df.head()          # First 5 rows
df.tail()          # Last 5 rows
df.info()          # DataFrame info
df.describe()      # Statistics

# Select columns
df['Name']         # Single column
df[['Name', 'Age']] # Multiple columns

# Filter rows
df[df['Age'] > 25]

# Sort
df.sort_values('Age')

# Group and aggregate
df.groupby('Department')['Salary'].mean()
```

---

## Useful Resources

### Official Documentation

- Python Docs: https://docs.python.org/3/
- Pandas Docs: https://pandas.pydata.org/docs/
- NumPy Docs: https://numpy.org/doc/

### Learning Resources

- Real Python: https://realpython.com/
- Python Tutorial: https://docs.python.org/3/tutorial/
- 10 Minutes to Pandas: https://pandas.pydata.org/docs/user_guide/10min.html

### Communities

- Stack Overflow: https://stackoverflow.com/questions/tagged/python
- r/learnpython: https://reddit.com/r/learnpython
- Python Discord: https://pythondiscord.com/

---

## Common Issues & Solutions

### Issue: `command not found: pip`

**Solution:** Use `pip3` instead of `pip` on macOS

### Issue: PATH warnings during installation

**Solution:** Usually safe to ignore for learning. Add to PATH if needed:

```bash
echo 'export PATH="$HOME/Library/Python/3.9/bin:$PATH"' >> ~/.zshrc
source ~/.zshrc
```

### Issue: Package conflicts

**Solution:** Consider using virtual environments:

```bash
python3 -m venv venv
source venv/bin/activate
pip install pandas
```

---

## Code Snippets

### Template for New Script

```python
"""
Script Name
Description of what this script does
"""

def main():
    """Main function"""
    print("Hello, World!")

if __name__ == "__main__":
    main()
```

### Reading CSV Files

```python
import pandas as pd

# Read CSV
df = pd.read_csv('data.csv')

# Basic analysis
print(df.head())
print(df.describe())
print(df.info())
```

### Error Handling Template

```python
try:
    # Code that might fail
    result = risky_operation()
except ValueError as e:
    print(f"Error: {e}")
except Exception as e:
    print(f"Unexpected error: {e}")
finally:
    # Always runs
    print("Cleanup")
```

---

## Personal Notes & Questions

<!-- Add your own notes below -->

### Questions to Explore

- [ ] What are virtual environments and when should I use them?
- [ ] How do I visualize data with matplotlib?
- [ ] What's the difference between lists and tuples?
- [ ] How do I connect Python to databases?

### Ideas for Projects

- [ ] Build a simple calculator
- [ ] Create a to-do list manager
- [ ] Analyze CSV data from work/school
- [ ] Automate a repetitive task
- [ ] Build a web scraper

---

## Daily Log

### January 30, 2026

- Set up Python environment
- Installed pandas via pip3
- Ran first pandas tutorial
- Created basic project structure
- Next: Start with variables and data types

---

_Use this file to track your progress, save useful snippets, and document what you learn!_

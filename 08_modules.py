"""
Python Basics - Modules and Packages
=====================================
Learn about importing and using modules in Python.
"""

# ============================================================================
# IMPORTING STANDARD LIBRARY MODULES
# ============================================================================

print("--- Standard Library Modules ---")

# Import entire module
import math

print(f"Pi: {math.pi}")
print(f"Square root of 16: {math.sqrt(16)}")
print(f"5 factorial: {math.factorial(5)}")

# Import specific items
from math import pi, sqrt, cos

print(f"\nUsing imported pi: {pi}")
print(f"Square root of 25: {sqrt(25)}")
print(f"Cosine of 0: {cos(0)}")

# Import with alias
import datetime as dt

now = dt.datetime.now()
print(f"\nCurrent time: {now}")
print(f"Current year: {now.year}")

# Import all (not recommended)
# from math import *

# ============================================================================
# COMMON STANDARD LIBRARY MODULES
# ============================================================================

print("\n--- Common Standard Library Modules ---")

# 1. RANDOM - Generate random numbers
import random

print("\n1. Random Module:")
print(f"Random float [0, 1): {random.random()}")
print(f"Random int [1, 10]: {random.randint(1, 10)}")
print(f"Random choice: {random.choice(['apple', 'banana', 'cherry'])}")

numbers = [1, 2, 3, 4, 5]
random.shuffle(numbers)
print(f"Shuffled list: {numbers}")

# 2. DATETIME - Work with dates and times
from datetime import datetime, timedelta

print("\n2. DateTime Module:")
now = datetime.now()
print(f"Current datetime: {now}")
print(f"Formatted: {now.strftime('%Y-%m-%d %H:%M:%S')}")

future = now + timedelta(days=7)
print(f"One week from now: {future.strftime('%Y-%m-%d')}")

# 3. OS - Operating system interface
import os

print("\n3. OS Module:")
print(f"Current directory: {os.getcwd()}")
print(f"Home directory: {os.path.expanduser('~')}")
print(f"Path exists: {os.path.exists('08_modules.py')}")

# 4. SYS - System-specific parameters
import sys

print("\n4. Sys Module:")
print(f"Python version: {sys.version}")
print(f"Platform: {sys.platform}")

# 5. JSON - Work with JSON data
import json

print("\n5. JSON Module:")
data = {"name": "Alice", "age": 30, "city": "New York"}
json_string = json.dumps(data, indent=2)
print(f"JSON string:\n{json_string}")

# 6. RE - Regular expressions
import re

print("\n6. Re Module:")
text = "My email is alice@example.com"
email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
emails = re.findall(email_pattern, text)
print(f"Found emails: {emails}")

# 7. COLLECTIONS - Specialized container datatypes
from collections import Counter, defaultdict

print("\n7. Collections Module:")
words = ['apple', 'banana', 'apple', 'cherry', 'banana', 'apple']
word_count = Counter(words)
print(f"Word frequency: {word_count}")
print(f"Most common: {word_count.most_common(2)}")

# 8. ITERTOOLS - Iterator functions
import itertools

print("\n8. Itertools Module:")
# Combinations
combos = list(itertools.combinations([1, 2, 3], 2))
print(f"Combinations: {combos}")

# Permutations
perms = list(itertools.permutations([1, 2, 3], 2))
print(f"Permutations: {perms}")

# ============================================================================
# CREATING YOUR OWN MODULE
# ============================================================================

print("\n--- Creating Your Own Module ---")

# Create a separate file (e.g., mymodule.py) with functions:
# Example content:
"""
# mymodule.py
def greet(name):
    return f"Hello, {name}!"

def add(a, b):
    return a + b

PI = 3.14159
"""

# Then import and use it:
# import mymodule
# print(mymodule.greet("Alice"))
# print(mymodule.add(5, 3))

# ============================================================================
# MODULE SEARCH PATH
# ============================================================================

print("\n--- Module Search Path ---")
print("Python searches for modules in these locations:")
for path in sys.path:
    print(f"  - {path}")

# ============================================================================
# THE __name__ VARIABLE
# ============================================================================

print("\n--- The __name__ Variable ---")

# When a module is run directly, __name__ is '__main__'
# When imported, __name__ is the module name
print(f"This module's __name__: {__name__}")

# Common pattern in Python scripts:
if __name__ == "__main__":
    print("This code only runs when the script is executed directly")
    print("Not when it's imported as a module")

# ============================================================================
# USEFUL STANDARD LIBRARY MODULES
# ============================================================================

print("\n--- More Useful Modules ---")
print("""
FILE & PATH OPERATIONS:
- os: Operating system interface
- pathlib: Object-oriented path handling
- shutil: High-level file operations

DATA & SERIALIZATION:
- json: JSON encoding/decoding
- csv: CSV file reading/writing
- pickle: Python object serialization

DATE & TIME:
- datetime: Date and time manipulation
- time: Time access and conversions
- calendar: Calendar functions

TEXT PROCESSING:
- re: Regular expressions
- string: String constants and formatting

MATHEMATICS:
- math: Mathematical functions
- random: Random number generation
- statistics: Statistical functions
- decimal: Decimal arithmetic

DATA STRUCTURES:
- collections: Specialized containers
- array: Efficient arrays
- queue: Queue implementations

NETWORKING & WEB:
- urllib: URL handling
- http: HTTP protocols
- socket: Network interface

TESTING & DEBUGGING:
- unittest: Unit testing framework
- logging: Logging facility
- pdb: Python debugger

OTHERS:
- argparse: Command-line argument parsing
- subprocess: Subprocess management
- threading: Thread-based parallelism
- multiprocessing: Process-based parallelism
""")

# ============================================================================
# THIRD-PARTY PACKAGES (pip)
# ============================================================================

print("\n--- Third-Party Packages ---")
print("""
Install packages using pip:
  pip install package_name

Popular packages:
- requests: HTTP library
- numpy: Numerical computing
- pandas: Data analysis
- matplotlib: Plotting
- flask/django: Web frameworks
- beautifulsoup4: Web scraping
- pytest: Testing framework
- pillow: Image processing

Example:
  pip install requests
  
Then use:
  import requests
  response = requests.get('https://api.example.com')
""")

# ============================================================================
# VIRTUAL ENVIRONMENTS
# ============================================================================

print("\n--- Virtual Environments ---")
print("""
Create isolated Python environments for projects:

1. Create virtual environment:
   python -m venv myenv

2. Activate:
   - Windows: myenv\\Scripts\\activate
   - Mac/Linux: source myenv/bin/activate

3. Install packages:
   pip install package_name

4. Save requirements:
   pip freeze > requirements.txt

5. Install from requirements:
   pip install -r requirements.txt

6. Deactivate:
   deactivate
""")

# ============================================================================
# EXERCISES
# ============================================================================

print("\n" + "="*50)
print("EXERCISES")
print("="*50)

# Exercise 1: Create a utility module
# TODO: Create a file called 'utils.py' with these functions:
# - calculate_average(numbers)
# - find_max(numbers)
# - is_palindrome(string)
# Then import and test them

# Exercise 2: Random password generator
# TODO: Use random module to generate a password with:
# - 8-12 characters
# - Mix of uppercase, lowercase, numbers, special chars

# Exercise 3: Date calculator
# TODO: Create functions that:
# - Calculate age from birthdate
# - Find number of days until next birthday
# - Calculate days between two dates

# Exercise 4: File analyzer
# TODO: Create a module that analyzes text files:
# - Count lines, words, characters
# - Find most common words
# - Calculate average word length

# Exercise 5: JSON configuration
# TODO: Create a config.json file and a module to:
# - Load configuration
# - Save configuration
# - Get/set specific config values

# Exercise 6: Regular expressions
# TODO: Use the re module to:
# - Validate email addresses
# - Extract phone numbers from text
# - Find all URLs in a string

print("\n" + "="*50)
print("🎉 CONGRATULATIONS! 🎉")
print("="*50)
print("You've completed the Python Basics guide!")
print("\nNext steps:")
print("- Practice the exercises in each file")
print("- Build small projects to reinforce learning")
print("- Explore Object-Oriented Programming (OOP)")
print("- Learn about web development, data analysis, or automation")
print("\nKeep coding! 🐍")

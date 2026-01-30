"""
Python Basics - Error Handling
===============================
Learn about handling errors and exceptions in Python.
"""

# ============================================================================
# COMMON EXCEPTIONS
# ============================================================================

print("--- Common Exceptions ---")
print("""
SyntaxError - Code syntax is wrong
NameError - Variable not defined
TypeError - Wrong data type
ValueError - Right type, wrong value
ZeroDivisionError - Division by zero
IndexError - List index out of range
KeyError - Dictionary key not found
FileNotFoundError - File doesn't exist
AttributeError - Attribute doesn't exist
ImportError - Module can't be imported
""")

# ============================================================================
# TRY-EXCEPT
# ============================================================================

print("\n--- Try-Except Basics ---")

# Basic try-except
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Error: Cannot divide by zero!")

# Multiple except blocks
try:
    number = int("abc")
except ValueError:
    print("Error: Invalid number format!")
except TypeError:
    print("Error: Wrong data type!")

# Catching the exception object
try:
    result = 10 / 0
except ZeroDivisionError as e:
    print(f"Error occurred: {e}")

# ============================================================================
# TRY-EXCEPT-ELSE-FINALLY
# ============================================================================

print("\n--- Try-Except-Else-Finally ---")

def divide_numbers(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("Error: Cannot divide by zero!")
        return None
    except TypeError:
        print("Error: Please provide numbers!")
        return None
    else:
        # Executes if no exception occurred
        print("Division successful!")
        return result
    finally:
        # Always executes, regardless of exceptions
        print("Operation completed.")

print("\nTest 1: Normal division")
result = divide_numbers(10, 2)
print(f"Result: {result}")

print("\nTest 2: Division by zero")
result = divide_numbers(10, 0)
print(f"Result: {result}")

# ============================================================================
# HANDLING MULTIPLE EXCEPTIONS
# ============================================================================

print("\n--- Handling Multiple Exceptions ---")

def safe_list_access(my_list, index):
    try:
        value = my_list[index]
        return value
    except IndexError:
        print("Error: Index out of range!")
    except TypeError:
        print("Error: Index must be an integer!")
    except Exception as e:
        # Catch any other exception
        print(f"Unexpected error: {e}")

numbers = [1, 2, 3, 4, 5]
print(safe_list_access(numbers, 2))  # OK
print(safe_list_access(numbers, 10))  # IndexError
print(safe_list_access(numbers, "2"))  # TypeError

# ============================================================================
# RAISING EXCEPTIONS
# ============================================================================

print("\n--- Raising Exceptions ---")

def validate_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative!")
    if age > 150:
        raise ValueError("Age is unrealistic!")
    return f"Age {age} is valid"

try:
    print(validate_age(25))
    print(validate_age(-5))
except ValueError as e:
    print(f"Validation error: {e}")

# Custom validation function
def divide_positive(a, b):
    """Divide two positive numbers."""
    if a < 0 or b < 0:
        raise ValueError("Both numbers must be positive!")
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero!")
    return a / b

try:
    result = divide_positive(10, -5)
except ValueError as e:
    print(f"Error: {e}")

# ============================================================================
# CUSTOM EXCEPTIONS
# ============================================================================

print("\n--- Custom Exceptions ---")

class InsufficientFundsError(Exception):
    """Exception raised when account has insufficient funds."""
    pass

class BankAccount:
    def __init__(self, balance=0):
        self.balance = balance
    
    def withdraw(self, amount):
        if amount > self.balance:
            raise InsufficientFundsError(
                f"Cannot withdraw ${amount}. Balance is ${self.balance}"
            )
        self.balance -= amount
        return self.balance

# Using custom exception
account = BankAccount(100)
try:
    print(f"Withdrawing $50...")
    account.withdraw(50)
    print(f"Success! New balance: ${account.balance}")
    
    print(f"Withdrawing $100...")
    account.withdraw(100)
except InsufficientFundsError as e:
    print(f"Transaction failed: {e}")

# ============================================================================
# ASSERTION
# ============================================================================

print("\n--- Assertions ---")

def calculate_average(numbers):
    assert len(numbers) > 0, "List cannot be empty!"
    return sum(numbers) / len(numbers)

# Test with valid data
avg = calculate_average([1, 2, 3, 4, 5])
print(f"Average: {avg}")

# Test with invalid data
try:
    avg = calculate_average([])
except AssertionError as e:
    print(f"Assertion failed: {e}")

# ============================================================================
# PRACTICAL EXAMPLES
# ============================================================================

print("\n--- Practical Examples ---")

# 1. Safe file reading
def read_file_safely(filename):
    try:
        with open(filename, 'r') as file:
            return file.read()
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found!")
        return None
    except PermissionError:
        print(f"Error: Permission denied to read '{filename}'!")
        return None
    except Exception as e:
        print(f"Unexpected error: {e}")
        return None

content = read_file_safely('nonexistent.txt')

# 2. Safe user input
def get_integer_input(prompt):
    while True:
        try:
            value = int(input(prompt))
            return value
        except ValueError:
            print("Invalid input! Please enter a number.")
        except KeyboardInterrupt:
            print("\nOperation cancelled by user.")
            return None

# Uncomment to try:
# number = get_integer_input("Enter a number: ")

# 3. Safe dictionary access
def safe_dict_get(dictionary, key, default=None):
    try:
        return dictionary[key]
    except KeyError:
        print(f"Key '{key}' not found. Returning default value.")
        return default

person = {"name": "Alice", "age": 30}
print(safe_dict_get(person, "name"))
print(safe_dict_get(person, "email", "N/A"))

# ============================================================================
# BEST PRACTICES
# ============================================================================

print("\n--- Best Practices ---")
print("""
1. Be specific with exceptions
   ✓ except ValueError:
   ✗ except Exception: (too broad)

2. Don't catch exceptions you can't handle
   - Let them propagate if you can't fix them

3. Use finally for cleanup
   - Close files, connections, etc.

4. Don't use exceptions for flow control
   - Use if/else for expected conditions

5. Provide helpful error messages
   - Help users understand what went wrong

6. Log errors in production
   - Keep track of what's happening

7. Use custom exceptions for your domain
   - Makes code more readable and maintainable
""")

# ============================================================================
# EXERCISES
# ============================================================================

print("\n" + "="*50)
print("EXERCISES")
print("="*50)

# Exercise 1: Safe calculator
# TODO: Create a calculator function that handles:
# - Division by zero
# - Invalid input types
# - Return appropriate error messages

# Exercise 2: File processor
# TODO: Create a function that:
# - Reads a file
# - Processes each line
# - Handles file not found, permission errors
# - Uses finally to ensure proper cleanup

# Exercise 3: Custom validation
# TODO: Create a custom exception for password validation
# Password must be 8+ characters, have uppercase, lowercase, and number
# Raise appropriate custom exceptions

# Exercise 4: Retry logic
# TODO: Create a function that retries an operation up to 3 times
# If it fails 3 times, raise an exception
# Use this pattern for unreliable operations

# Exercise 5: Safe list operations
# TODO: Create functions for safe list operations:
# - safe_get(list, index) - returns None if index invalid
# - safe_remove(list, item) - doesn't crash if item not found
# - safe_insert(list, index, item) - handles invalid index

print("\n✅ Great job! Move on to 08_modules.py")

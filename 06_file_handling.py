"""
Python Basics - File Handling
==============================
Learn about reading from and writing to files in Python.
"""

import os

# ============================================================================
# WRITING TO FILES
# ============================================================================

print("--- Writing to Files ---")

# Write mode ('w') - overwrites existing file
with open('example.txt', 'w') as file:
    file.write("Hello, World!\n")
    file.write("This is a test file.\n")
    file.write("Python is awesome!")

print("File 'example.txt' created!")

# The 'with' statement automatically closes the file
# No need to call file.close()

# Append mode ('a') - adds to end of file
with open('example.txt', 'a') as file:
    file.write("\nThis line was appended.")

print("Content appended to 'example.txt'")

# Writing multiple lines at once
lines = ["Line 1\n", "Line 2\n", "Line 3\n"]
with open('multiple_lines.txt', 'w') as file:
    file.writelines(lines)

print("File 'multiple_lines.txt' created!")

# ============================================================================
# READING FROM FILES
# ============================================================================

print("\n--- Reading from Files ---")

# Read entire file
with open('example.txt', 'r') as file:
    content = file.read()
    print("Full content:")
    print(content)

# Read line by line
print("\nReading line by line:")
with open('example.txt', 'r') as file:
    for line in file:
        print(line.strip())  # strip() removes newline characters

# Read all lines into a list
with open('example.txt', 'r') as file:
    lines = file.readlines()
    print(f"\nNumber of lines: {len(lines)}")
    print(f"First line: {lines[0].strip()}")

# Read specific number of characters
with open('example.txt', 'r') as file:
    first_10_chars = file.read(10)
    print(f"\nFirst 10 characters: {first_10_chars}")

# ============================================================================
# FILE MODES
# ============================================================================

print("\n--- File Modes ---")
print("""
'r'  - Read (default) - file must exist
'w'  - Write - creates new file or overwrites existing
'a'  - Append - adds to end of file
'r+' - Read and write
'w+' - Write and read (overwrites)
'a+' - Append and read

Binary modes (for images, etc.):
'rb' - Read binary
'wb' - Write binary
'ab' - Append binary
""")

# ============================================================================
# WORKING WITH PATHS
# ============================================================================

print("\n--- Working with Paths ---")

# Check if file exists
if os.path.exists('example.txt'):
    print("File 'example.txt' exists!")

# Get file information
file_path = 'example.txt'
print(f"Absolute path: {os.path.abspath(file_path)}")
print(f"File size: {os.path.getsize(file_path)} bytes")
print(f"Is file: {os.path.isfile(file_path)}")
print(f"Is directory: {os.path.isdir(file_path)}")

# List files in directory
print(f"\nFiles in current directory:")
for item in os.listdir('.'):
    if os.path.isfile(item):
        print(f"  - {item}")

# ============================================================================
# WORKING WITH CSV FILES
# ============================================================================

print("\n--- Working with CSV Files ---")

import csv

# Writing CSV
students = [
    ['Name', 'Age', 'Grade'],
    ['Alice', 20, 'A'],
    ['Bob', 22, 'B'],
    ['Charlie', 21, 'A-']
]

with open('students.csv', 'w', newline='') as file:
    writer = csv.writer(file)
    writer.writerows(students)

print("CSV file 'students.csv' created!")

# Reading CSV
print("\nReading CSV file:")
with open('students.csv', 'r') as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)

# Using DictReader for better structure
print("\nUsing DictReader:")
with open('students.csv', 'r') as file:
    reader = csv.DictReader(file)
    for row in reader:
        print(f"{row['Name']} is {row['Age']} years old with grade {row['Grade']}")

# ============================================================================
# WORKING WITH JSON FILES
# ============================================================================

print("\n--- Working with JSON Files ---")

import json

# Python dictionary
person = {
    "name": "Alice",
    "age": 30,
    "city": "New York",
    "hobbies": ["reading", "coding", "hiking"]
}

# Write JSON
with open('person.json', 'w') as file:
    json.dump(person, file, indent=4)

print("JSON file 'person.json' created!")

# Read JSON
with open('person.json', 'r') as file:
    loaded_person = json.load(file)
    print(f"\nLoaded from JSON: {loaded_person}")
    print(f"Name: {loaded_person['name']}")
    print(f"Hobbies: {', '.join(loaded_person['hobbies'])}")

# Convert to/from JSON string
json_string = json.dumps(person, indent=2)
print(f"\nJSON string:\n{json_string}")

parsed = json.loads(json_string)
print(f"\nParsed from string: {parsed}")

# ============================================================================
# ERROR HANDLING WITH FILES
# ============================================================================

print("\n--- Error Handling with Files ---")

# Try to read a file that might not exist
try:
    with open('nonexistent.txt', 'r') as file:
        content = file.read()
except FileNotFoundError:
    print("Error: File not found!")
except PermissionError:
    print("Error: Permission denied!")
except Exception as e:
    print(f"Error: {e}")

# ============================================================================
# CONTEXT MANAGERS
# ============================================================================

print("\n--- Context Managers ---")

# The 'with' statement is a context manager
# It ensures files are properly closed even if an error occurs

# Without context manager (not recommended)
file = open('example.txt', 'r')
content = file.read()
file.close()  # Must remember to close!

# With context manager (recommended)
with open('example.txt', 'r') as file:
    content = file.read()
    # File automatically closes when block ends

# ============================================================================
# EXERCISES
# ============================================================================

print("\n" + "="*50)
print("EXERCISES")
print("="*50)

# Exercise 1: Create a diary entry
# TODO: Create a program that writes a diary entry to a file
# Include date, title, and content
from datetime import datetime

# Exercise 2: Word counter
# TODO: Read 'example.txt' and count:
# - Number of lines
# - Number of words
# - Number of characters

# Exercise 3: File copier
# TODO: Read content from one file and write it to another file
# Add line numbers to each line in the new file

# Exercise 4: Student grade manager
# TODO: Create a CSV file with student names and grades
# Write a function to:
# - Add a new student
# - Calculate class average
# - Find student with highest grade

# Exercise 5: JSON config file
# TODO: Create a configuration file in JSON format
# Include settings like theme, language, font size
# Read the config and print the settings

# Exercise 6: Log file analyzer
# TODO: Create a log file with some entries
# Write a function to:
# - Count ERROR messages
# - Find all WARNINGS
# - Extract timestamps

# Clean up (optional)
print("\n--- Cleanup ---")
# Uncomment to delete created files
# os.remove('example.txt')
# os.remove('multiple_lines.txt')
# os.remove('students.csv')
# os.remove('person.json')
# print("Created files removed!")

print("\n✅ Great job! Move on to 07_error_handling.py")

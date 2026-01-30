"""
Python Basics - Pandas for Data Analysis
=========================================
Learn about using Pandas for data manipulation and analysis.

Installation:
pip install pandas
"""

import pandas as pd
import numpy as np

# ============================================================================
# WHAT IS PANDAS?
# ============================================================================

print("--- What is Pandas? ---")
print("""
Pandas is a powerful Python library for data analysis and manipulation.

Key features:
- DataFrame: 2D labeled data structure (like Excel/SQL table)
- Series: 1D labeled array
- Read/write various formats (CSV, Excel, JSON, SQL)
- Data cleaning and transformation
- Statistical analysis
- Time series functionality

Common use cases:
- Data cleaning and preparation
- Exploratory data analysis
- Statistical analysis
- Working with spreadsheets and databases
- Time series analysis
""")

# ============================================================================
# SERIES - 1D Data Structure
# ============================================================================

print("\n--- Series (1D Data) ---")

# Create a Series
temperatures = pd.Series([72, 75, 68, 70, 73])
print("Temperature Series:")
print(temperatures)

# Series with custom index
temps_with_days = pd.Series(
    [72, 75, 68, 70, 73],
    index=['Mon', 'Tue', 'Wed', 'Thu', 'Fri']
)
print("\nTemperatures by day:")
print(temps_with_days)

# Access values
print(f"\nMonday's temperature: {temps_with_days['Mon']}")
print(f"First temperature: {temps_with_days.iloc[0]}")

# Series operations
print(f"\nAverage temperature: {temps_with_days.mean():.1f}")
print(f"Max temperature: {temps_with_days.max()}")
print(f"Days above 70: {(temps_with_days > 70).sum()}")

# ============================================================================
# DATAFRAME - 2D Data Structure
# ============================================================================

print("\n--- DataFrame (2D Data) ---")

# Create DataFrame from dictionary
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'Diana', 'Eve'],
    'Age': [25, 30, 35, 28, 32],
    'City': ['New York', 'Los Angeles', 'Chicago', 'Houston', 'Phoenix'],
    'Salary': [70000, 80000, 90000, 75000, 85000]
}

df = pd.DataFrame(data)
print("Employee DataFrame:")
print(df)

# Basic info
print(f"\nShape: {df.shape}")  # (rows, columns)
print(f"Columns: {list(df.columns)}")
print(f"\nData types:\n{df.dtypes}")

# ============================================================================
# VIEWING DATA
# ============================================================================

print("\n--- Viewing Data ---")

# First/last rows
print("First 3 rows:")
print(df.head(3))

print("\nLast 2 rows:")
print(df.tail(2))

# Summary statistics
print("\nSummary statistics:")
print(df.describe())

# Info about DataFrame
print("\nDataFrame info:")
df.info()

# ============================================================================
# SELECTING DATA
# ============================================================================

print("\n--- Selecting Data ---")

# Select single column (returns Series)
print("Names:")
print(df['Name'])

# Select multiple columns (returns DataFrame)
print("\nName and Age:")
print(df[['Name', 'Age']])

# Select rows by index
print("\nFirst row:")
print(df.iloc[0])  # By position

print("\nRows 1-3:")
print(df.iloc[1:3])

# Select by label (if you set index)
df_indexed = df.set_index('Name')
print("\nAlice's data:")
print(df_indexed.loc['Alice'])

# Select specific cell
print(f"\nBob's age: {df.iloc[1, 1]}")
print(f"Bob's age (by label): {df.loc[1, 'Age']}")

# ============================================================================
# FILTERING DATA
# ============================================================================

print("\n--- Filtering Data ---")

# Filter rows based on condition
print("Employees older than 30:")
print(df[df['Age'] > 30])

# Multiple conditions (use & for AND, | for OR)
print("\nEmployees older than 28 AND salary > 75000:")
print(df[(df['Age'] > 28) & (df['Salary'] > 75000)])

# Filter by string matching
print("\nEmployees from cities starting with 'C':")
print(df[df['City'].str.startswith('C')])

# Using isin()
print("\nEmployees in NY or LA:")
print(df[df['City'].isin(['New York', 'Los Angeles'])])

# ============================================================================
# ADDING AND MODIFYING DATA
# ============================================================================

print("\n--- Adding and Modifying Data ---")

# Add new column
df['Department'] = ['IT', 'Sales', 'IT', 'HR', 'Sales']
print("Added Department column:")
print(df)

# Add calculated column
df['Annual_Bonus'] = df['Salary'] * 0.1
print("\nAdded bonus column:")
print(df[['Name', 'Salary', 'Annual_Bonus']])

# Modify existing values
df.loc[df['Name'] == 'Alice', 'Age'] = 26
print("\nUpdated Alice's age:")
print(df[df['Name'] == 'Alice'])

# Add new row
new_employee = pd.DataFrame({
    'Name': ['Frank'],
    'Age': [29],
    'City': ['Boston'],
    'Salary': [78000],
    'Department': ['IT'],
    'Annual_Bonus': [7800]
})
df = pd.concat([df, new_employee], ignore_index=True)
print("\nAdded new employee:")
print(df.tail())

# ============================================================================
# SORTING DATA
# ============================================================================

print("\n--- Sorting Data ---")

# Sort by single column
print("Sorted by age:")
print(df.sort_values('Age'))

# Sort descending
print("\nSorted by salary (highest first):")
print(df.sort_values('Salary', ascending=False))

# Sort by multiple columns
print("\nSorted by Department, then Salary:")
print(df.sort_values(['Department', 'Salary']))

# ============================================================================
# GROUPING DATA
# ============================================================================

print("\n--- Grouping Data ---")

# Group by and aggregate
print("Average salary by department:")
print(df.groupby('Department')['Salary'].mean())

print("\nMultiple aggregations:")
print(df.groupby('Department').agg({
    'Salary': ['mean', 'min', 'max'],
    'Age': 'mean'
}))

# Count by group
print("\nEmployees per department:")
print(df['Department'].value_counts())

# ============================================================================
# HANDLING MISSING DATA
# ============================================================================

print("\n--- Handling Missing Data ---")

# Create DataFrame with missing values
data_with_na = {
    'A': [1, 2, np.nan, 4],
    'B': [5, np.nan, np.nan, 8],
    'C': [9, 10, 11, 12]
}
df_na = pd.DataFrame(data_with_na)
print("DataFrame with missing values:")
print(df_na)

# Check for missing values
print("\nMissing values:")
print(df_na.isnull())
print("\nCount of missing values per column:")
print(df_na.isnull().sum())

# Drop rows with missing values
print("\nDrop rows with any missing values:")
print(df_na.dropna())

# Fill missing values
print("\nFill missing values with 0:")
print(df_na.fillna(0))

print("\nFill with column mean:")
print(df_na.fillna(df_na.mean()))

# ============================================================================
# READING AND WRITING FILES
# ============================================================================

print("\n--- Reading and Writing Files ---")

# Write to CSV
df.to_csv('employees.csv', index=False)
print("Saved to 'employees.csv'")

# Read from CSV
df_loaded = pd.read_csv('employees.csv')
print("\nLoaded from CSV:")
print(df_loaded.head())

# Write to Excel (requires openpyxl: pip install openpyxl)
# df.to_excel('employees.xlsx', index=False, sheet_name='Employees')

# Write to JSON
df.to_json('employees.json', orient='records', indent=2)
print("\nSaved to 'employees.json'")

# Read from JSON
df_json = pd.read_json('employees.json')
print("\nLoaded from JSON:")
print(df_json.head())

# ============================================================================
# DATA AGGREGATION
# ============================================================================

print("\n--- Data Aggregation ---")

# Basic statistics
print("Salary statistics:")
print(f"Mean: ${df['Salary'].mean():,.0f}")
print(f"Median: ${df['Salary'].median():,.0f}")
print(f"Std Dev: ${df['Salary'].std():,.0f}")
print(f"Min: ${df['Salary'].min():,.0f}")
print(f"Max: ${df['Salary'].max():,.0f}")

# Correlation
print("\nCorrelation between Age and Salary:")
print(df[['Age', 'Salary']].corr())

# ============================================================================
# STRING OPERATIONS
# ============================================================================

print("\n--- String Operations ---")

# String methods (use .str accessor)
print("Cities in uppercase:")
print(df['City'].str.upper())

print("\nCities containing 'o':")
print(df[df['City'].str.contains('o', case=False)])

print("\nCity name lengths:")
df['City_Length'] = df['City'].str.len()
print(df[['City', 'City_Length']])

# ============================================================================
# MERGING AND JOINING
# ============================================================================

print("\n--- Merging and Joining ---")

# Create two DataFrames
df1 = pd.DataFrame({
    'Employee': ['Alice', 'Bob', 'Charlie'],
    'Department': ['IT', 'Sales', 'IT']
})

df2 = pd.DataFrame({
    'Employee': ['Alice', 'Bob', 'Diana'],
    'Bonus': [5000, 4000, 6000]
})

print("DataFrame 1:")
print(df1)
print("\nDataFrame 2:")
print(df2)

# Inner join (only matching rows)
merged_inner = pd.merge(df1, df2, on='Employee', how='inner')
print("\nInner merge:")
print(merged_inner)

# Outer join (all rows)
merged_outer = pd.merge(df1, df2, on='Employee', how='outer')
print("\nOuter merge:")
print(merged_outer)

# ============================================================================
# DATE AND TIME
# ============================================================================

print("\n--- Date and Time ---")

# Create date range
dates = pd.date_range('2024-01-01', periods=5, freq='D')
print("Date range:")
print(dates)

# DataFrame with dates
time_series = pd.DataFrame({
    'Date': dates,
    'Value': [100, 105, 102, 108, 110]
})
time_series['Date'] = pd.to_datetime(time_series['Date'])
print("\nTime series data:")
print(time_series)

# Extract date components
time_series['Year'] = time_series['Date'].dt.year
time_series['Month'] = time_series['Date'].dt.month
time_series['DayOfWeek'] = time_series['Date'].dt.day_name()
print("\nWith date components:")
print(time_series)

# ============================================================================
# PIVOT TABLES
# ============================================================================

print("\n--- Pivot Tables ---")

# Sample sales data
sales_data = pd.DataFrame({
    'Date': ['2024-01', '2024-01', '2024-02', '2024-02'],
    'Product': ['A', 'B', 'A', 'B'],
    'Sales': [100, 150, 120, 180]
})

print("Sales data:")
print(sales_data)

# Create pivot table
pivot = sales_data.pivot_table(
    values='Sales',
    index='Date',
    columns='Product',
    aggfunc='sum'
)
print("\nPivot table:")
print(pivot)

# ============================================================================
# PRACTICAL EXAMPLE
# ============================================================================

print("\n" + "="*50)
print("PRACTICAL EXAMPLE: Data Analysis Pipeline")
print("="*50)

# Create sample dataset
np.random.seed(42)
sales_df = pd.DataFrame({
    'Date': pd.date_range('2024-01-01', periods=100),
    'Product': np.random.choice(['A', 'B', 'C'], 100),
    'Region': np.random.choice(['North', 'South', 'East', 'West'], 100),
    'Sales': np.random.randint(100, 1000, 100),
    'Quantity': np.random.randint(1, 20, 100)
})

print("\n1. View first few rows:")
print(sales_df.head())

print("\n2. Basic statistics:")
print(sales_df.describe())

print("\n3. Sales by product:")
product_summary = sales_df.groupby('Product').agg({
    'Sales': ['sum', 'mean', 'count'],
    'Quantity': 'sum'
})
print(product_summary)

print("\n4. Top 5 sales days:")
top_days = sales_df.nlargest(5, 'Sales')[['Date', 'Product', 'Sales']]
print(top_days)

print("\n5. Sales by region:")
region_sales = sales_df.groupby('Region')['Sales'].sum().sort_values(ascending=False)
print(region_sales)

# Save analysis results
sales_df.to_csv('sales_analysis.csv', index=False)
print("\n✓ Analysis saved to 'sales_analysis.csv'")

# ============================================================================
# EXERCISES
# ============================================================================

print("\n" + "="*50)
print("EXERCISES")
print("="*50)

# Exercise 1: Create a student database
# TODO: Create a DataFrame with columns: Name, Subject, Grade (0-100)
# Add at least 10 students with 3 subjects each
# Calculate: average grade per student, average per subject, pass rate (>60)

# Exercise 2: Data cleaning
# TODO: Load a CSV with missing values
# Fill missing numeric values with mean
# Fill missing text values with 'Unknown'
# Remove duplicates

# Exercise 3: Sales analysis
# TODO: Create a sales dataset (Date, Product, Quantity, Price)
# Calculate total revenue per product
# Find best selling day
# Create monthly sales summary

# Exercise 4: Filter and aggregate
# TODO: Create employee data with Age, Salary, Department
# Find highest paid employee per department
# Calculate age groups (20-30, 30-40, 40-50) and average salary
# List employees with above-average salary

# Exercise 5: Merge datasets
# TODO: Create two DataFrames:
# - Products: ID, Name, Category
# - Sales: Product_ID, Date, Quantity, Price
# Merge them and analyze sales by category

# Exercise 6: Time series analysis
# TODO: Create daily temperature data for a month
# Calculate weekly averages
# Find hottest and coldest days
# Calculate rolling 7-day average

print("\n" + "="*50)
print("NEXT STEPS")
print("="*50)
print("""
Now that you know Pandas basics, explore:

1. Advanced grouping and aggregation
2. Multi-level indexing
3. Data visualization with matplotlib/seaborn
4. Working with large datasets efficiently
5. Time series analysis and forecasting
6. SQL integration with pandas
7. Web scraping and data collection

Resources:
- Official docs: https://pandas.pydata.org/docs/
- 10 minutes to pandas: https://pandas.pydata.org/docs/user_guide/10min.html
- Pandas cheat sheet: Search for "pandas cheat sheet pdf"
""")

print("\n✅ Great job learning Pandas! 🐼")

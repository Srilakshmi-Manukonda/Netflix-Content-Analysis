
import pandas as pd

# Load dataset
df = pd.read_csv(
    r"C:\Users\srila\Downloads\Netflix_Dataset\netflix_titles.csv"
)

# 1. Display first 5 records
print("FIRST 5 RECORDS")
print(df.head())

# 2. Display last 5 records
print("\nLAST 5 RECORDS")
print(df.tail())

# 3. Check dataset information
print("\nDATASET INFORMATION")
print(df.info())

# 4. Check column names
print("\nCOLUMN NAMES")
print(df.columns)

# 5. Check data types
print("\nDATA TYPES")
print(df.dtypes)

# 6. Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# 7. Check duplicate records
print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())

# 8. Statistical summary
print("\nSTATISTICAL SUMMARY")
print(df.describe(include="all"))

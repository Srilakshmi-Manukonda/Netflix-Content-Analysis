import pandas as pd

# Load Netflix dataset
df = pd.read_csv(
    r"C:\Users\srila\Downloads\Netflix_Dataset\netflix_titles.csv"
)

# Display first 5 rows
print("NETFLIX DATASET LOADED SUCCESSFULLY!")
print(df.head())

# Dataset information
print("\nDataset Information:")
print(df.info())

# Dataset shape
print("\nNumber of Rows and Columns:")
print(df.shape)

# Column names
print("\nColumn Names:")
print(df.columns)

import pandas as pd

# Load dataset
df = pd.read_csv(
    r"C:\Users\srila\Downloads\Netflix_Dataset\netflix_titles.csv"
)

# 1. Check missing values
print("MISSING VALUES BEFORE CLEANING")
print(df.isnull().sum())

# 2. Check duplicate records
print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())

# 3. Fill missing director values
df["director"] = df["director"].fillna("Unknown")

# 4. Fill missing cast values
df["cast"] = df["cast"].fillna("Unknown")

# 5. Fill missing country values
df["country"] = df["country"].fillna("Unknown")

# 6. Fill missing rating values
df["rating"] = df["rating"].fillna("Not Rated")

# 7. Fill missing duration values
df["duration"] = df["duration"].fillna("Unknown")

# 8. Remove duplicate records
df = df.drop_duplicates()

# 9. Check missing values after cleaning
print("\nMISSING VALUES AFTER CLEANING")
print(df.isnull().sum())

# 10. Check dataset shape
print("\nDATASET SHAPE AFTER CLEANING")
print(df.shape)

print("\nDATA CLEANING COMPLETED!")


print("Cleaned dataset saved successfully!")



import os

folder = os.path.dirname(os.path.abspath(__file__))

file_path = os.path.join(folder, "netflix_titles_cleaned.csv")

df.to_csv(file_path, index=False)

print("FILE SAVED SUCCESSFULLY!")
print("FILE LOCATION:", file_path)
print("FILE EXISTS:", os.path.exists(file_path))


import os

file_path = r"C:\Users\srila\OneDrive\Desktop\Netflix_content_Analysis\netflix_titles_cleaned.csv"

print(os.path.isfile(file_path))
os.startfile(file_path)

# CHECK MISSING VALUES

print("\nMISSING VALUES CHECK")

print("Missing Cast:", df['cast'].isnull().sum())

print("Missing Description:", df['description'].isnull().sum())


# CHECK DUPLICATE RECORDS
print("\nDUPLICATE CHECK")

print("Duplicate Rows:", df.duplicated().sum())

print("Duplicate Show IDs:", df['show_id'].duplicated().sum())

print("\nFINAL DATASET SHAPE:", df.shape)

print("\nMISSING VALUES IN ALL COLUMNS")

print(df.isnull().sum())


# Handle missing date_added values

df['date_added'] = df['date_added'].fillna('Not Available')

# Verify missing values

print("\nMISSING VALUES AFTER CLEANING")
print(df.isnull().sum())


df.to_csv("netflix_titles_cleaned.csv", index=False)

print("Updated cleaned dataset exported successfully!")

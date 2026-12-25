
import pandas as pd

# Load dataset
df = pd.read_csv(
    r"C:\Users\srila\Downloads\Netflix_Dataset\netflix_titles.csv"
)

# Data cleaning
for col in ["director", "cast", "country", "rating", "duration"]:
    df[col] = df[col].fillna("Unknown")

df = df.drop_duplicates()

# 1. Total movies and TV shows
print("\nTOTAL CONTENT TYPES")
print(df["type"].value_counts())

# 2. Total movies
print("\nTOTAL MOVIES")
print((df["type"] == "Movie").sum())

# 3. Total TV shows
print("\nTOTAL TV SHOWS")
print((df["type"] == "TV Show").sum())

# 4. Top 10 countries
print("\nTOP 10 COUNTRIES")
print(df["country"].value_counts().head(10))

# 5. Top 10 genres
print("\nTOP 10 GENRES")
print(df["listed_in"].value_counts().head(10))

# 6. Content released by year
print("\nCONTENT RELEASED BY YEAR")
print(df["release_year"].value_counts().sort_index().tail(10))

# 7. Most common ratings
print("\nMOST COMMON RATINGS")
print(df["rating"].value_counts().head(10))

# 8. Total unique directors
print("\nUNIQUE DIRECTORS")
print(df["director"].nunique())

print("\nDATA ANALYSIS COMPLETED!")

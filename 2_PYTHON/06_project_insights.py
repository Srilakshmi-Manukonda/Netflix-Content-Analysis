
import pandas as pd

# Load dataset
df = pd.read_csv(
    r"C:\Users\srila\Downloads\Netflix_Dataset\netflix_titles.csv"
)

# Handle missing values
for col in ["director", "cast", "country", "rating", "duration"]:
    df[col] = df[col].fillna("Unknown")

# 1. Movies vs TV Shows
print("\n1. MOVIES VS TV SHOWS")
print(df["type"].value_counts())

# 2. Percentage of Movies and TV Shows
print("\n2. CONTENT PERCENTAGE")
print(df["type"].value_counts(normalize=True) * 100)

# 3. Top 5 countries
print("\n3. TOP 5 COUNTRIES")
countries = df["country"].str.split(", ").explode()
print(countries.value_counts().head(5))

# 4. Top 5 genres
print("\n4. TOP 5 GENRES")
genres = df["listed_in"].str.split(", ").explode()
print(genres.value_counts().head(5))

# 5. Most common content rating
print("\n5. MOST COMMON RATINGS")
print(df["rating"].value_counts().head(5))

# 6. Content added by year
print("\n6. CONTENT ADDED BY YEAR")
df["date_added"] = pd.to_datetime(df["date_added"].str.strip(), errors="coerce")
print(df["date_added"].dt.year.value_counts().sort_index())

print("\nPROJECT ANALYSIS COMPLETED!")

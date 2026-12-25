
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Netflix dataset
df = pd.read_csv(
    r"C:\Users\srila\Downloads\Netflix_Dataset\netflix_titles.csv"
)

# Handle missing values
for col in ["director", "cast", "country", "rating", "duration"]:
    df[col] = df[col].fillna("Unknown")

# Set chart style
sns.set_style("whitegrid")

# 1. Movies vs TV Shows
content = df["type"].value_counts()

plt.figure(figsize=(7, 7))
plt.pie(content, labels=content.index, autopct="%1.1f%%")
plt.title("Netflix Movies vs TV Shows")
plt.show()

# 2. Top 10 Countries
countries = df["country"].value_counts().head(10)

plt.figure(figsize=(10, 6))
sns.barplot(x=countries.values, y=countries.index)
plt.title("Top 10 Countries on Netflix")
plt.xlabel("Number of Titles")
plt.ylabel("Country")
plt.show()

# 3. Content Ratings
ratings = df["rating"].value_counts().head(10)

plt.figure(figsize=(10, 6))
sns.barplot(x=ratings.index, y=ratings.values)
plt.title("Netflix Content Ratings")
plt.xlabel("Rating")
plt.ylabel("Number of Titles")
plt.xticks(rotation=45)
plt.show()

# 4. Content Released by Year
yearly = df["release_year"].value_counts().sort_index()

plt.figure(figsize=(12, 6))
plt.plot(yearly.index, yearly.values)
plt.title("Netflix Content Released by Year")
plt.xlabel("Release Year")
plt.ylabel("Number of Titles")
plt.show()

print("DATA VISUALIZATION COMPLETED!")

import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("netflix_titles.csv")

# Remove empty values
df = df.dropna(subset=['release_year'])

# Create graph size
plt.figure(figsize=(10,6))

# Create histogram
plt.hist(df['release_year'], bins=20)

# Add title
plt.title("Distribution of Netflix Content Release Years")

# Add labels
plt.xlabel("Release Year")
plt.ylabel("Number of Movies/Shows")

# Add grid
plt.grid(True)

# Show graph
plt.show()
# Import libraries
import pandas as pd
import matplotlib.pyplot as plt

# Read dataset
data = pd.read_csv("train.csv")

# Display first 5 rows
print(data.head())

# -----------------------------
# BAR CHART FOR GENDER
# -----------------------------

# Count male and female
gender_count = data['Sex'].value_counts()

# Create bar chart
plt.figure(figsize=(6,5))

gender_count.plot(kind='bar')

# Titles
plt.title("Gender Distribution")
plt.xlabel("Gender")
plt.ylabel("Count")

# Show graph
plt.show()

# -----------------------------
# HISTOGRAM FOR AGE
# -----------------------------

plt.figure(figsize=(8,5))

# Create histogram
plt.hist(data['Age'].dropna(), bins=20)

# Titles
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Frequency")

# Show graph
plt.show()
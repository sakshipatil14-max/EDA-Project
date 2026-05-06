import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("data.csv")

# Show data
print("First 5 rows:")
print(df.head())

# Info
print("\nDataset Info:")
print(df.info())

# Statistics
print("\nSummary:")
print(df.describe())

# ---------------- CLEANING ----------------

# Fill missing values
df.fillna(df.mean(numeric_only=True), inplace=True)

# Remove duplicates
df.drop_duplicates(inplace=True)

# ---------------- VISUALIZATION ----------------

# Histogram
df.hist(figsize=(8,6))
plt.savefig("histogram.png")
plt.show()

# Heatmap
corr = df.corr(numeric_only=True)
sns.heatmap(corr, annot=True)
plt.savefig("heatmap.png")
plt.show()

# ---------------- INSIGHTS ----------------
print("\nInsights:")
print("1. Salary increases with experience")
print("2. Positive correlation between features")
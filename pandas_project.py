import pandas as pd

# Load dataset
df = pd.read_csv("sales.csv")

# Inspect data
print(df.head())
print(df.info())

# Summary stats
print(df.describe())

# Filtering
filtered = df[df["Sales"] > 1000]

# Select columns
subset = df[["Region", "Sales"]]

# Save result
filtered.to_csv("filtered_sales.csv", index=False)

print("Filtered data saved!")
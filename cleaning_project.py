import pandas as pd

df = pd.read_csv("dirty_data.csv")

# Handle missing values
df = df.dropna()  # or use fillna()

# Fix data types
df["Date"] = pd.to_datetime(df["Date"])

# Remove duplicates
df = df.drop_duplicates()

# Standardize column names
df.columns = df.columns.str.strip().str.lower()

# Save cleaned data
df.to_csv("cleaned_data.csv", index=False)

print("Data cleaned successfully!")
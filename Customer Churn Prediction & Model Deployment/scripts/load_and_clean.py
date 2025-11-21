import pandas as pd

# Load dataset
df = pd.read_csv("../data/telecom_churn.csv")

print("🔥 First 10 Rows")
print(df.head(10))

print("🔥 Data Info")
print(df.info())

print("🔥 Missing Values")
print(df.isnull().sum())

# Handling missing values
num_cols = df.select_dtypes(include=['int64','float64']).columns
cat_cols = df.select_dtypes(include=['object']).columns

df[num_cols] = df[num_cols].fillna(df[num_cols].median())
df[cat_cols] = df[cat_cols].fillna(df[cat_cols].mode().iloc[0])

df.to_csv("../data/telecom_clean.csv", index=False)
print("✅ Cleaned dataset saved as telecom_clean.csv")

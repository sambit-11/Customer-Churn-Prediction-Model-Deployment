import pandas as pd
from sklearn.preprocessing import LabelEncoder

df = pd.read_csv("../data/telecom_clean.csv")

le = LabelEncoder()
for col in df.select_dtypes(include='object'):
    df[col] = le.fit_transform(df[col])

df.to_csv("../data/telecom_encoded.csv", index=False)
print("✅ Encoding completed & saved as telecom_encoded.csv")

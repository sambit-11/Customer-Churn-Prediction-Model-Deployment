import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib

df = pd.read_csv("../data/telecom_encoded.csv")

X = df.drop("Churn", axis=1)   # update column if needed
y = df["Churn"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42)

model = RandomForestClassifier(n_estimators=150, random_state=42)
model.fit(X_train, y_train)

joblib.dump(model, "../models/churn_model.pkl")

print("✅ Model trained & saved as churn_model.pkl")

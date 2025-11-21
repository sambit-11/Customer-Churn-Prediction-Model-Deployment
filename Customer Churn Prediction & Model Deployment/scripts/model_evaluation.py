import joblib
import pandas as pd
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import matplotlib.pyplot as plt
import seaborn as sns

model = joblib.load("../models/churn_model.pkl")
df = pd.read_csv("../data/telecom_encoded.csv")

X = df.drop("Churn", axis=1)
y = df["Churn"]

y_pred = model.predict(X)

print("🔥 Accuracy:", accuracy_score(y, y_pred))
print("\n🔥 Classification Report:\n", classification_report(y, y_pred))

cm = confusion_matrix(y, y_pred)
sns.heatmap(cm, annot=True, fmt="d", cmap="Blues")
plt.title("Confusion Matrix")
plt.savefig("../visuals/confusion_matrix.png")
plt.close()

# Feature Importance
importance = pd.DataFrame({
    "Feature": X.columns,
    "Importance": model.feature_importances_
}).sort_values(by="Importance", ascending=False)

plt.figure(figsize=(10,6))
sns.barplot(data=importance, x="Importance", y="Feature")
plt.title("Feature Importance")
plt.savefig("../visuals/feature_importance.png")
plt.close()

print("🔥 Feature importance plot saved.")

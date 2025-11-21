import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("../data/telecom_encoded.csv")

# Correlation
corr = df.corr()
plt.figure(figsize=(12,8))
sns.heatmap(corr, cmap='coolwarm')
plt.title("Correlation Heatmap")
plt.savefig("../visuals/correlation_heatmap.png")
plt.close()

print("🔥 Correlation Matrix:")
print(corr)

# Covariance
cov_matrix = np.cov(df.values.T)
print("🔥 Covariance Matrix:")
print(cov_matrix)

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv('../data/churn_data_cleaned.csv')

# Encode categorical variables for correlation
df_encoded = pd.get_dummies(df.drop(columns=['customerID']), drop_first=True)

# Compute correlation
corr = df_encoded.corr()

# Save correlation matrix
corr.to_csv('../data/correlation_matrix.csv')

# Plot heatmap
plt.figure(figsize=(15,12))
sns.heatmap(corr, cmap='coolwarm', center=0)
plt.title('Correlation Heatmap of Features')
plt.tight_layout()
plt.savefig('../data/correlation_heatmap.png')
plt.close()

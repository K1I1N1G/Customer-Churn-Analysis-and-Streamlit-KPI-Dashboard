import pandas as pd

df = pd.read_csv('../data/churn_data_cleaned.csv')

# Drop customerID as it is not useful
df = df.drop(columns=['customerID'])

# Identify features and target
X = df.drop(columns=['Churn'])
y = df['Churn'].map({'Yes':1, 'No':0})

# Save selected features and target for analysis
X.to_csv('../data/features.csv', index=False)
y.to_csv('../data/target.csv', index=False)

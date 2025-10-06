import pandas as pd

df = pd.read_csv('data/churn_data.csv')

# Drop duplicates
df = df.drop_duplicates()

# Convert TotalCharges to numeric
df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')

# Fill missing values
df['TotalCharges'] = df['TotalCharges'].fillna(df['TotalCharges'].median())

# Encode categorical features for analysis
categorical_cols = df.select_dtypes(include=['object']).columns
for col in categorical_cols:
    df[col] = df[col].astype('category')

# Save cleaned data
df.to_csv('data/churn_data_cleaned.csv', index=False)

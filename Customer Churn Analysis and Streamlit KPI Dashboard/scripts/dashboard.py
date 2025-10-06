import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

st.set_page_config(page_title="Churn Dashboard", layout="wide")

# Load cleaned data
df = pd.read_csv('data/churn_data_cleaned.csv')

st.title("Customer Churn Analysis Dashboard")

# KPIs
total_customers = df.shape[0]
total_churned = df['Churn'].value_counts().get('Yes',0)
churn_rate = total_churned / total_customers * 100
avg_tenure = df['tenure'].mean()
avg_monthly_charges = df['MonthlyCharges'].mean()
avg_total_charges = df['TotalCharges'].mean()

st.header("Key Performance Indicators")
col1, col2, col3 = st.columns(3)
col1.metric("Total Customers", total_customers)
col2.metric("Total Churned", total_churned)
col3.metric("Churn Rate (%)", f"{churn_rate:.2f}")

col4, col5 = st.columns(2)
col4.metric("Average Tenure (months)", f"{avg_tenure:.2f}")
col5.metric("Average Monthly Charges", f"${avg_monthly_charges:.2f}")

st.metric("Average Total Charges", f"${avg_total_charges:.2f}")

# Correlation heatmap
st.header("Feature Correlation Heatmap")
df_encoded = pd.get_dummies(df.drop(columns=['customerID']), drop_first=True)
corr = df_encoded.corr()
fig, ax = plt.subplots(figsize=(15,12))
sns.heatmap(corr, cmap='coolwarm', center=0, ax=ax)
st.pyplot(fig)

# Optional: Churn distribution by categorical features
st.header("Churn Distribution by Categorical Features")
categorical_cols = df.select_dtypes(include=['object']).columns.drop('customerID')
for col in categorical_cols:
    st.subheader(f"Churn by {col}")
    fig, ax = plt.subplots()
    sns.countplot(data=df, x=col, hue='Churn', ax=ax)
    plt.xticks(rotation=45)
    st.pyplot(fig)

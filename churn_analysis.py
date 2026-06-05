import pandas as pd

# Dataset Load
df = pd.read_csv("Telco-Customer-Churn.csv")

# First 5 rows
print("First 5 Rows:")
print(df.head())

# Dataset Information
print("\nDataset Shape:")
print(df.shape)

# Churn Count
print("\nChurn Count:")
print(df["Churn"].value_counts())
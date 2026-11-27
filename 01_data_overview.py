import pandas as pd
from pathlib import Path

# Dataset file location
file_path = Path(__file__).parent.parent / "Dataset" / "loan_risk_data.csv"

# Load dataset
df = pd.read_csv(file_path)

print("Dataset loaded successfully!")
print("\nDataset Shape (rows, columns):")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nFirst 5 Rows:")
print(df.head())

print("\nDataset Information:")
df.info()

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())
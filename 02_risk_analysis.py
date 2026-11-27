import pandas as pd
from pathlib import Path

file_path = Path(__file__).parent.parent / "Dataset" / "loan_risk_data.csv"
df = pd.read_csv(file_path)

# Overall portfolio metrics
total_customers = len(df)
default_count = df["Default"].sum()
default_rate = df["Default"].mean() * 100
total_loan_amount = df["Loan_Amount"].sum()

print("=== LOAN PORTFOLIO OVERVIEW ===")
print(f"Total Customers: {total_customers}")
print(f"Total Loan Amount: ₹{total_loan_amount:,.0f}")
print(f"Default Customers: {default_count}")
print(f"Default Rate: {default_rate:.2f}%")

# Default rate by employment status
print("\n=== DEFAULT RATE BY EMPLOYMENT STATUS ===")
employment_risk = df.groupby("Employment_Status").agg(
    Customers=("Customer_ID", "count"),
    Default_Rate=("Default", "mean"),
    Average_Loan=("Loan_Amount", "mean")
)
employment_risk["Default_Rate"] *= 100
print(employment_risk.round(2))

# Default rate by loan purpose
print("\n=== DEFAULT RATE BY LOAN PURPOSE ===")
purpose_risk = df.groupby("Loan_Purpose").agg(
    Customers=("Customer_ID", "count"),
    Default_Rate=("Default", "mean"),
    Average_Loan=("Loan_Amount", "mean")
)
purpose_risk["Default_Rate"] *= 100
print(purpose_risk.round(2))

# Credit score segments
df["Credit_Score_Band"] = pd.cut(
    df["Credit_Score"],
    bins=[299, 579, 669, 739, 850],
    labels=["Poor", "Fair", "Good", "Excellent"]
)

print("\n=== DEFAULT RATE BY CREDIT SCORE BAND ===")
credit_risk = df.groupby("Credit_Score_Band", observed=False).agg(
    Customers=("Customer_ID", "count"),
    Default_Rate=("Default", "mean")
)
credit_risk["Default_Rate"] *= 100
print(credit_risk.round(2))
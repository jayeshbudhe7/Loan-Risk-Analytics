import pandas as pd
from pathlib import Path

file_path = Path(__file__).parent.parent / "Dataset" / "loan_risk_data.csv"
df = pd.read_csv(file_path)

# Overall default rate
overall_default_rate = df["Default"].mean() * 100

print("=== BUSINESS INSIGHTS ===")
print(f"Overall Default Rate: {overall_default_rate:.2f}%")

# Default rate by credit score band
df["Credit_Score_Band"] = pd.cut(
    df["Credit_Score"],
    bins=[299, 579, 669, 739, 850],
    labels=["Poor", "Fair", "Good", "Excellent"]
)

credit_risk = df.groupby("Credit_Score_Band", observed=False)["Default"].mean() * 100
highest_credit_risk = credit_risk.idxmax()

print("\n1. Credit Score Insight")
print(f"Highest default rate is in the '{highest_credit_risk}' credit score band.")
print(f"Default rate: {credit_risk.max():.2f}%")

# Default rate by employment status
employment_risk = df.groupby("Employment_Status")["Default"].mean() * 100
highest_employment_risk = employment_risk.idxmax()

print("\n2. Employment Insight")
print(f"Highest default rate is for: {highest_employment_risk}")
print(f"Default rate: {employment_risk.max():.2f}%")

# Default rate by loan purpose
purpose_risk = df.groupby("Loan_Purpose")["Default"].mean() * 100
highest_purpose_risk = purpose_risk.idxmax()

print("\n3. Loan Purpose Insight")
print(f"Highest default rate is for loan purpose: {highest_purpose_risk}")
print(f"Default rate: {purpose_risk.max():.2f}%")

# Average loan amount for default and non-default customers
avg_loan_by_default = df.groupby("Default")["Loan_Amount"].mean()

print("\n4. Average Loan Amount")
print(f"Non-default customers: ₹{avg_loan_by_default.loc[0]:,.0f}")
print(f"Default customers: ₹{avg_loan_by_default.loc[1]:,.0f}")
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

file_path = Path(__file__).parent.parent / "Dataset" / "loan_risk_data.csv"
output_folder = Path(__file__).parent.parent / "Python"
df = pd.read_csv(file_path)

# 1. Default rate by employment status
employment_risk = df.groupby("Employment_Status")["Default"].mean() * 100

plt.figure(figsize=(8, 5))
employment_risk.plot(kind="bar", color="steelblue")
plt.title("Default Rate by Employment Status")
plt.xlabel("Employment Status")
plt.ylabel("Default Rate (%)")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.savefig(output_folder / "default_by_employment.png")
plt.close()

# 2. Default rate by credit score band
df["Credit_Score_Band"] = pd.cut(
    df["Credit_Score"],
    bins=[299, 579, 669, 739, 850],
    labels=["Poor", "Fair", "Good", "Excellent"]
)
credit_risk = df.groupby("Credit_Score_Band", observed=False)["Default"].mean() * 100

plt.figure(figsize=(8, 5))
credit_risk.plot(kind="bar", color="darkorange")
plt.title("Default Rate by Credit Score Band")
plt.xlabel("Credit Score Band")
plt.ylabel("Default Rate (%)")
plt.tight_layout()
plt.savefig(output_folder / "default_by_credit_score.png")
plt.close()

# 3. Loan purpose distribution
purpose_counts = df["Loan_Purpose"].value_counts()

plt.figure(figsize=(8, 5))
purpose_counts.plot(kind="bar", color="seagreen")
plt.title("Customer Count by Loan Purpose")
plt.xlabel("Loan Purpose")
plt.ylabel("Number of Customers")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.savefig(output_folder / "customers_by_loan_purpose.png")
plt.close()

print("Charts saved in the Python folder.")
CREATE DATABASE IF NOT EXISTS LoanRiskAnalytics;

USE LoanRiskAnalytics;

CREATE TABLE IF NOT EXISTS loan_customers (
    Customer_ID VARCHAR(20),
    Customer_Name VARCHAR(100),
    Age INT,
    Annual_Income DECIMAL(12,2),
    Employment_Status VARCHAR(30),
    Credit_Score INT,
    Loan_Amount DECIMAL(12,2),
    Loan_Term_Months INT,
    Loan_Purpose VARCHAR(50),
    Debt_to_Income_Ratio DECIMAL(5,2),
    Previous_Late_Payments INT,
    `Default` TINYINT
);
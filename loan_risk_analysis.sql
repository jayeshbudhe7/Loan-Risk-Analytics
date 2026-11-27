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

SELECT
    COUNT(*) AS total_customers,
    SUM(Loan_Amount) AS total_loan_amount,
    SUM(`Default`) AS default_customers,
    ROUND(AVG(`Default`) * 100, 2) AS default_rate_percent
FROM loan_customers;

SELECT
    Employment_Status,
    COUNT(*) AS total_customers,
    SUM(`Default`) AS default_customers,
    ROUND(AVG(`Default`) * 100, 2) AS default_rate_percent
FROM loan_customers
GROUP BY Employment_Status
ORDER BY default_rate_percent DESC;


SELECT
    Loan_Purpose,
    COUNT(*) AS total_customers,
    SUM(`Default`) AS default_customers,
    ROUND(AVG(`Default`) * 100, 2) AS default_rate_percent
FROM loan_customers
GROUP BY Loan_Purpose
ORDER BY default_rate_percent DESC;

SELECT
    CASE
        WHEN Credit_Score < 580 THEN 'Poor'
        WHEN Credit_Score < 670 THEN 'Fair'
        WHEN Credit_Score < 740 THEN 'Good'
        ELSE 'Excellent'
    END AS credit_score_band,
    COUNT(*) AS total_customers,
    SUM(`Default`) AS default_customers,
    ROUND(AVG(`Default`) * 100, 2) AS default_rate_percent
FROM loan_customers
GROUP BY credit_score_band
ORDER BY default_rate_percent DESC;

SELECT
    CASE
        WHEN `Default` = 1 THEN 'Defaulted'
        ELSE 'Not Defaulted'
    END AS loan_status,
    COUNT(*) AS total_customers,
    ROUND(AVG(Loan_Amount), 2) AS average_loan_amount
FROM loan_customers
GROUP BY `Default`;

SELECT
    CASE
        WHEN Debt_to_Income_Ratio < 0.30 THEN 'Low DTI'
        WHEN Debt_to_Income_Ratio < 0.50 THEN 'Medium DTI'
        ELSE 'High DTI'
    END AS dti_band,
    COUNT(*) AS total_customers,
    SUM(`Default`) AS default_customers,
    ROUND(AVG(`Default`) * 100, 2) AS default_rate_percent
FROM loan_customers
GROUP BY dti_band
ORDER BY default_rate_percent DESC;


SELECT
    Previous_Late_Payments,
    COUNT(*) AS total_customers,
    SUM(`Default`) AS default_customers,
    ROUND(AVG(`Default`) * 100, 2) AS default_rate_percent
FROM loan_customers
GROUP BY Previous_Late_Payments
ORDER BY Previous_Late_Payments;


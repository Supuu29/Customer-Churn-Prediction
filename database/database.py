
import sqlite3
import pandas as pd

# Load dataset
df = pd.read_csv("data/raw/Telco-Customer-Churn.csv")

# Clean TotalCharges
df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"], errors="coerce"
)
df["TotalCharges"] = df["TotalCharges"].fillna(
    df["TotalCharges"].median()
)

# Convert Churn
df["Churn"] = df["Churn"].map({"No": 0, "Yes": 1})

# Prepare customer data
customer_data = df[
    ["gender", "tenure", "MonthlyCharges", "TotalCharges", "Churn"]
].copy()

customer_data = customer_data.rename(columns={
    "MonthlyCharges": "monthly_charges",
    "TotalCharges": "total_charges"
})

# Connect database
connection = sqlite3.connect("database/customer_churn.db")
cursor = connection.cursor()

# Insert customer records
cursor.execute("DELETE FROM customers")

customer_data.to_sql(
    "customers",
    connection,
    if_exists="append",
    index=False
)

connection.commit()

# SQL analysis
cursor.execute("""
SELECT
    churn,
    COUNT(*) AS total_customers,
    ROUND(AVG(monthly_charges), 2) AS avg_monthly_charges,
    ROUND(AVG(tenure), 2) AS avg_tenure
FROM customers
GROUP BY churn
""")

results = cursor.fetchall()

# Create report
report_df = pd.DataFrame(
    results,
    columns=[
        "Churn",
        "Total_Customers",
        "Average_Monthly_Charges",
        "Average_Tenure"
    ]
)

report_df["Churn"] = report_df["Churn"].map({
    0: "Not Churned",
    1: "Churned"
})

# Save report
report_df.to_csv(
    "reports/sql_analysis_report.csv",
    index=False
)

print("SQL analysis report saved successfully!")
print(report_df)

connection.close()

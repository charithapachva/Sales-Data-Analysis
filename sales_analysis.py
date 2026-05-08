import pandas as pd

# Load dataset
df = pd.read_csv("sales_data.csv")

# Display first rows
print("First 5 Rows:")
print(df.head())

# Dataset information
print("\nDataset Info:")
print(df.info())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Remove duplicates
df = df.drop_duplicates()

# Basic analysis
total_revenue = df["Total_Sales"].sum()
average_sales = df["Total_Sales"].mean()
highest_sales = df["Total_Sales"].max()

# Best selling product
best_product = df.loc[df["Total_Sales"].idxmax(), "Product"]

# Output results
print("\nTotal Revenue:", total_revenue)
print("Average Sales:", average_sales)
print("Highest Sale:", highest_sales)
print("Best Selling Product:", best_product)
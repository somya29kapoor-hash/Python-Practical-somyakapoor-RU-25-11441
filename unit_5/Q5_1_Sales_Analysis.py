# Name: Somya Kapoor
# Roll Number: RU-25-11441
# Unit: 5
# Question: 5.1

import pandas as pd
import numpy as np

# Create Sales Dataset
data = {
    "Order_ID": range(1, 16),
    "Date": pd.date_range("2026-01-01", periods=15),
    "Region": ["North", "South", "East", "West", "North",
               "South", "East", "West", "North", "South",
               "East", "West", "North", "South", "East"],
    "Category": ["Electronics", "Clothing", "Food", "Electronics",
                 "Clothing", "Food", "Electronics", "Clothing",
                 "Food", "Electronics", "Clothing", "Food",
                 "Electronics", "Clothing", "Food"],
    "Product": ["Laptop", "Shirt", "Rice", "Mobile", "Jeans",
                "Wheat", "Tablet", "Shoes", "Oil", "Laptop",
                "Shirt", "Rice", "Mobile", "Jeans", "Oil"],
    "Units_Sold": [5, 10, np.nan, 4, 8, 12, 6, 7, 9, 5, 10, 8, 4, 6, 9],
    "Unit_Price": [50000, 800, 100, np.nan, 1200, 60, 20000,
                   1500, 150, 50000, 800, 100, 30000, 1200, 150]
}

df = pd.DataFrame(data)

# Add two duplicate rows
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)

print("Original Dataset:")
print(df)

# Remove Duplicates
df.drop_duplicates(inplace=True)

# Handle Missing Values
df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median()
)

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)

# Calculate Total Sales using Series Arithmetic
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

print("\nCleaned Dataset:")
print(df)

# Filtering using loc
print("\nNorth Region Sales:")
print(df.loc[df["Region"] == "North"])

# Filtering using iloc
print("\nFirst Five Records:")
print(df.iloc[:5])

# Grouping by Region
print("\nRegion-wise Summary:")
print(df.groupby("Region")["Total_Sales"].agg(
    ["sum", "mean", "count"]
))

# Grouping by Category
print("\nCategory-wise Summary:")
print(df.groupby("Category")["Total_Sales"].agg(
    ["sum", "mean", "count"]
))

# Statistical Description
print("\nStatistical Description:")
print(df.describe())

# Save Cleaned Dataset
df.to_csv("cleaned_sales.csv", index=False)

print("\nCleaned dataset saved successfully!")
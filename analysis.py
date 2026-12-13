
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1. Load original dataset
df = pd.read_csv("expenses.csv")

print("ORIGINAL DATA")
print(df.head())

# 2. Check missing values
print("\nMissing values before cleaning:")
print(df.isnull().sum())

# 3. Check duplicate records
print("\nDuplicate records before cleaning:")
print(df.duplicated().sum())

# 4. Remove duplicate records
df = df.drop_duplicates()

# 5. Standardize category names
df["Category"] = df["Category"].str.strip().str.title()

# 6. Convert Date column into datetime
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

# 7. Handle missing Amount values using median
median_amount = df["Amount"].median()
df["Amount"] = df["Amount"].fillna(median_amount)

# 8. Ensure Amount is numeric
df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce")

# 9. Display cleaned dataset
print("\nCLEANED DATA")
print(df)

# 10. Check missing values after cleaning
print("\nMissing values after cleaning:")
print(df.isnull().sum())

# 11. Check duplicate records after cleaning
print("\nDuplicate records after cleaning:")
print(df.duplicated().sum())

# 12. Save cleaned dataset
df.to_csv("clean.csv", index=False)

print("\nCleaned dataset saved as clean.csv")


# ==================================
# EXPLORATORY DATA ANALYSIS
# ==================================

# Category-wise expense totals
category_totals = df.groupby("Category")["Amount"].sum()

print("\nCATEGORY-WISE EXPENSE TOTALS")
print(category_totals)

# Calculate total expenditure
total_expense = df["Amount"].sum()

print("\nTOTAL EXPENSE:", total_expense)

# Calculate average using NumPy
average_expense = np.mean(df["Amount"])

# Calculate median using NumPy
median_expense = np.median(df["Amount"])

print("AVERAGE EXPENSE:", round(average_expense, 2))
print("MEDIAN EXPENSE:", median_expense)

# Find highest expense category
if not category_totals.empty:
    highest_category = category_totals.idxmax()
    print("HIGHEST EXPENSE CATEGORY:", highest_category)
else:
    print("HIGHEST EXPENSE CATEGORY: No data available")

# ==================================
# DATA VISUALIZATION
# ==================================

plt.figure(figsize=(8, 5))

bars = plt.bar(
    category_totals.index,
    category_totals.values
)

plt.title("Category-wise Expense Analysis")
plt.xlabel("Expense Categories")
plt.ylabel("Total Amount")

for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height,
        str(int(height)),
        ha="center",
        va="bottom"
    )

plt.tight_layout()
plt.savefig("category_expenses.png")
plt.show()



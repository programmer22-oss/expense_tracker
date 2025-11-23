import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# 1) Read CSV
# -----------------------------
df = pd.read_csv("expenses.csv")

# Clean column names
df.columns = df.columns.str.lower()

# Convert date
df['date'] = pd.to_datetime(df['date'])

# -----------------------------
# 2) Auto Categorize
# -----------------------------
def detect_category(text):
    text = str(text).lower()

    if "zomato" in text or "swiggy" in text or "hotel" in text:
        return "Food"
    if "uber" in text or "ola" in text or "fuel" in text:
        return "Travel"
    if "amazon" in text or "flipkart" in text:
        return "Shopping"
    if "electricity" in text or "water" in text or "bill" in text:
        return "Bills"
    return "Others"

df['category'] = df['description'].apply(detect_category)

# -----------------------------
# 3) Monthly Summary
# -----------------------------
df['month'] = df['date'].dt.to_period('M')

monthly_summary = df.groupby('month')['amount'].sum()

print("\n🔹 Monthly Expense Summary:")
print(monthly_summary)

# -----------------------------
# 4) Category Summary
# -----------------------------
category_summary = df.groupby('category')['amount'].sum()

print("\n🔹 Category-wise Expense Summary:")
print(category_summary)

# -----------------------------
# 5) Bar Chart (Monthly)
# -----------------------------
plt.figure(figsize=(8, 5))
monthly_summary.plot(kind='bar')
plt.title("Monthly Expenses")
plt.xlabel("Month")
plt.ylabel("Amount Spent")
plt.tight_layout()
plt.show()

# -----------------------------
# 6) Pie Chart (Categories)
# -----------------------------
plt.figure(figsize=(8, 5))
category_summary.plot(kind='pie', autopct='%1.1f%%')
plt.title("Category-wise Expense Split")
plt.ylabel("")
plt.show()

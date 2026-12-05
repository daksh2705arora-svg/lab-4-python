
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

n = int(input())

records = []

for i in range(n):
    product, category, quantity, price = input().split()

    records.append({
        "Product": product,
        "Category": category,
        "Quantity": int(quantity),
        "Price": float(price)
    })

df = pd.DataFrame(records)

# Calculate revenue for each record
df["Revenue"] = df["Quantity"] * df["Price"]

# Total revenue
total_revenue = df["Revenue"].sum()

# Product-wise total revenue
product_revenue = df.groupby("Product")["Revenue"].sum()

# Highest revenue product; alphabetical order breaks ties
top_product = product_revenue.sort_values(
    ascending=False
).sort_index(kind="stable")

highest_product = product_revenue.reset_index().sort_values(
    by=["Revenue", "Product"],
    ascending=[False, True]
).iloc[0]

# Category-wise revenue
category_revenue = df.groupby("Category")["Revenue"].sum().sort_index()

print(f"Total Revenue: {total_revenue:.2f}")
print(
    f"Highest Revenue Product: {highest_product['Product']} "
    f"{highest_product['Revenue']:.2f}"
)

print("Category-wise Revenue:")
for category, revenue in category_revenue.items():
    print(f"{category} {revenue:.2f}")

# Save category report
category_report = category_revenue.reset_index()
category_report.columns = ["Category", "Revenue"]
category_report.to_csv("category_report.csv", index=False)

# Create Seaborn bar chart
plt.figure(figsize=(8, 5))
sns.barplot(
    x="Category",
    y="Revenue",
    data=category_report
)

plt.title("Category-wise Sales Revenue")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("category_sales.png")
plt.close()

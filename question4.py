
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

n = int(input())

labels = []
sales = []

for i in range(n):
    label, value = input().split()
    labels.append(label)
    sales.append(float(value))

df = pd.DataFrame({
    "Label": labels,
    "Sales": sales
})

# Line Chart
plt.figure(figsize=(8, 5))
plt.plot(labels, sales, marker="o")
plt.title("Sales Line Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("sales_line.png")
plt.close()

# Bar Chart
plt.figure(figsize=(8, 5))
sns.barplot(x="Label", y="Sales", data=df, order=labels)
plt.title("Sales Bar Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("sales_bar.png")
plt.close()

total_sales = sum(sales)
max_sales = max(sales)
highest_index = sales.index(max_sales)
highest_label = labels[highest_index]

print(f"Total Sales: {total_sales:.2f}")
print(f"Highest Sales: {highest_label} {max_sales:.2f}")

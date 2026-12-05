
import pandas as pd

n = int(input())

records = []

for i in range(n):
    category, value = input().split()

    if value == "NA":
        value = None
    else:
        value = float(value)

    records.append({
        "Category": category,
        "Value": value
    })

df = pd.DataFrame(records)

df["Value"] = pd.to_numeric(df["Value"], errors="coerce")

missing_count = df["Value"].isna().sum()

df["Value"] = df.groupby("Category")["Value"].transform(
    lambda x: x.fillna(x.mean())
)

print("Missing values filled:", missing_count)

print("Category Averages:")

averages = df.groupby("Category")["Value"].mean()

for category, average in averages.sort_index().items():
    print(f"{category} {average:.2f}")

df.to_csv("cleaned_data.csv", index=False)

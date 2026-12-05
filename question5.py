
import pandas as pd

n = int(input())

records = []

for i in range(n):
    name, mark1, mark2, mark3, attendance = input().split()

    records.append({
        "Name": name,
        "Mark1": int(mark1),
        "Mark2": int(mark2),
        "Mark3": int(mark3),
        "Attendance": float(attendance)
    })

df = pd.DataFrame(records)

# Calculate student averages
df["Average"] = df[["Mark1", "Mark2", "Mark3"]].mean(axis=1)

# Check pass or fail
df["Result"] = (
    (df["Mark1"] >= 40) &
    (df["Mark2"] >= 40) &
    (df["Mark3"] >= 40) &
    (df["Attendance"] >= 75)
).map({True: "Pass", False: "Fail"})

# Class average
class_average = df["Average"].mean()

# Highest average student (first in case of tie)
topper = df.loc[df["Average"].idxmax()]

# Count passed students
pass_count = (df["Result"] == "Pass").sum()

# Failed students in original order
failed_students = df.loc[df["Result"] == "Fail", "Name"].tolist()

print(f"Class Average: {class_average:.2f}")
print(f"Topper: {topper['Name']} {topper['Average']:.2f}")
print(f"Students Passed: {pass_count}")

if failed_students:
    print("Failed Students:", " ".join(failed_students))
else:
    print("Failed Students: None")

# Save report
df.to_csv("student_report.csv", index=False)

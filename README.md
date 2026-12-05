# Lab 4 – Python Programming

## Question 1: FPL19 – NumPy Array Analyzer

### Description
A Python program that uses NumPy to analyze an array of integers. It displays the maximum, minimum, mean, elements at odd indices, and a new array after adding 5 to every element.

### Program
See `question1.py` for the complete Python solution.

### Sample Input/Output 1

**Input:**
```text
5
10 20 30 40 50
```

**Output:**
```text
Maximum: 50
Minimum: 10
Elements at indices 1, 3, 5, ...: [20 40]
Array after adding 5: [15 25 35 45 55]
Mean: 30.00
```

### Sample Input/Output 2

**Input:**
```text
5
-10 -5 0 5 10
```

**Output:**
```text
Maximum: 10
Minimum: -10
Elements at indices 1, 3, 5, ...: [-5  5]
Array after adding 5: [-5  0  5 10 15]
Mean: 0.00
```

### Sample Input/Output 3

**Input:**
```text
6
0 2 4 6 8 10
```

**Output:**
```text
Maximum: 10
Minimum: 0
Elements at indices 1, 3, 5, ...: [ 2  6 10]
Array after adding 5: [ 5  7  9 11 13 15]
Mean: 5.00
---


---

## Question 2: FPL20 – Pandas Filtering and Sorting

### Description
A Python program using Pandas to filter student records based on marks and attendance. Students with marks greater than or equal to 60 and attendance greater than or equal to 75 are eligible. The eligible students are sorted by marks in descending order. If marks are equal, names are sorted alphabetically.

### Sample Input/Output 1

**Input:**
```text
5
Aman 85 90
Rahul 55 80
Priya 90 95
Neha 75 70
Karan 90 85
```

**Output:**
```text
Eligible Students:
Priya 90 95
Karan 90 85
Aman 85 90
Total Eligible: 3
```

### Sample Input/Output 2

**Input:**
```text
4
Riya 60 75
Aman 70 80
Neha 55 90
Karan 80 60
```

**Output:**
```text
Eligible Students:
Aman 70 80
Riya 60 75
Total Eligible: 2
```

### Sample Input/Output 3

**Input:**
```text
3
Aman 50 60
Riya 45 70
Karan 55 50
```

**Output:**
```text
No Eligible Students
Total Eligible: 0
```
---

## Question 3: FPL21 – Missing-Value Cleaning and Group Summary

### Description
A Python program using Pandas to clean missing values in a dataset. The program converts the Value column into numeric data, replaces missing values (NA) with the mean of the available values in the same category, displays the number of missing values filled, and displays the final average for each category in alphabetical order with two decimal places. The cleaned records are saved in cleaned_data.csv.

### Sample Input/Output 1

**Input:**
```text
5
Fruit 10
Fruit NA
Vegetable 20
Vegetable 30
Fruit 20
```

**Output:**
```text
Missing values filled: 1
Category Averages:
Fruit 15.00
Vegetable 25.00
```

### Sample Input/Output 2

**Input:**
```text
6
A 10
A NA
A 20
B NA
B 40
B 60
```

**Output:**
```text
Missing values filled: 2
Category Averages:
A 15.00
B 50.00
```

### Sample Input/Output 3

**Input:**
```text
4
Books 100
Books 200
Toys 50
Toys 70
```

**Output:**
```text
Missing values filled: 0
Category Averages:
Books 150.00

---

## Question 4: FPL22 – Sales Visualization with Matplotlib and Seaborn

### Description
A Python program using Pandas, Matplotlib, and Seaborn to create sales visualizations. The program generates a line chart and a bar chart, saves them as sales_line.png and sales_bar.png, and displays total sales and the highest sales label with its value. If multiple labels have the same highest sales, the first label in the input is selected.

### Sample Input/Output 1

**Input:**
```text
4
Jan 100
Feb 200
Mar 150
Apr 300
```

**Output:**
```text
Total Sales: 750.00
Highest Sales: Apr 300.00
```

### Sample Input/Output 2

**Input:**
```text
3
A 100.50
B 200.25
C 150.75
```

**Output:**
```text
Total Sales: 451.50
Highest Sales: B 200.25
```

### Sample Input/Output 3

**Input:**
```text
3
North 500
South 500
East 300
```

**Output:**
```text
Total Sales: 1300.00
Highest Sales: North 500.00
```

### Output Files
- sales_line.png
- sales_bar.png
Toys 60.00
```

---

## Question 5: FPL23 – Student Performance Analytics

### Description
A Python program using Pandas to analyse student marks and attendance. The program calculates each student's average, class average, identifies the topper, counts the number of students who pass, and displays the names of students who fail. A student passes only when all three subject marks are at least 40 and attendance is at least 75. All student records, calculated averages, and Pass/Fail results are saved in student_report.csv.

### Sample Input/Output 1

**Input:**
```text
4
Aman 80 85 90 90
Riya 70 75 80 80
Karan 30 60 70 85
Neha 90 90 95 95
```

**Output:**
```text
Class Average: 72.08
Topper: Neha 91.67
Students Passed: 3
Failed Students: Karan
```

### Sample Input/Output 2

**Input:**
```text
3
Aman 80 80 80 90
Riya 80 80 80 85
Karan 60 70 80 75
```

**Output:**
```text
Class Average: 76.67
Topper: Aman 80.00
Students Passed: 3
Failed Students: None
```

### Sample Input/Output 3

**Input:**
```text
3
Aman 90 80 70 90
Riya 85 75 65 70
Karan 60 60 60 80
```

**Output:**
```text
Class Average: 71.67
Topper: Aman 80.00
Students Passed: 2
Failed Students: Riya
```

### Output File
The cleaned student report is saved as `student_report.csv`.

### Output File
The cleaned dataset is saved as `cleaned_data.csv` in the same directory as the Python program.


---

## Question 6: FPL24 – Sales Data Analysis and Category Report

### Description
A Python program using Pandas and Seaborn to analyse sales records. The program calculates revenue for each record using quantity multiplied by unit price, displays total revenue, identifies the product with the highest total revenue, and displays category-wise revenue in alphabetical order. If two products have the same total revenue, the alphabetically first product is selected. The category summary is saved as category_report.csv, and a Seaborn bar chart is saved as category_sales.png. All revenue values are displayed with exactly two decimal places.

### Sample Input/Output 1

**Input:**
```text
4
Laptop Electronics 2 50000
Phone Electronics 3 20000
Chair Furniture 5 2000
Table Furniture 2 5000
```

**Output:**
```text
Total Revenue: 180000.00
Highest Revenue Product: Laptop 100000.00
Category-wise Revenue:
Electronics 160000.00
Furniture 20000.00
```

### Sample Input/Output 2

**Input:**
```text
4
Pen Stationery 10 5
Notebook Stationery 5 20
Bag Accessories 2 500
Bottle Accessories 4 100
```

**Output:**
```text
Total Revenue: 1750.00
Highest Revenue Product: Bag 1000.00
Category-wise Revenue:
Accessories 1400.00
Stationery 350.00
```

### Sample Input/Output 3

**Input:**
```text
4
Apple Grocery 10 20
Banana Grocery 5 40
Milk Dairy 4 50
Bread Bakery 2 30
```

**Output:**
```text
Total Revenue: 610.00
Highest Revenue Product: Apple 200.00
Category-wise Revenue:
Bakery 60.00
Dairy 200.00
Grocery 350.00
```

### Output Files
- category_report.csv
- category_sales.png

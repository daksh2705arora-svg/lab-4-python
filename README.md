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
```

### Technologies Used
- Python
- NumPy

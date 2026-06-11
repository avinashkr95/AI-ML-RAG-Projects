# Grouping Data by Categories in Pandas

# Grouping means:

# Split data into categories/groups and perform calculations on each group.

# Similar to SQL:

# GROUP BY

# Why Group Data?

# Questions like:

# Average salary by department?
# Maximum salary in each department?
# Employee count per department?

# This is where groupby() is used.

import pandas as pd

data = {
    "Name": ["A", "B", "C", "D", "E"],
    "Department": ["IT", "HR", "IT", "HR", "Finance"],
    "Salary": [50000, 40000, 70000, 45000, 80000]
}

df = pd.DataFrame(data)

print(df)

# Group by department:

grouped = df.groupby("Department")

print(grouped)

# 1. Average Salary by Department
print(df.groupby("Department")["Salary"].mean())

# 2. Sum of Salary by Department
print(df.groupby("Department")["Salary"].sum())

# 3. Maximum Salary by Department
print(df.groupby("Department")["Salary"].max())

# 4. Count Employees per Department
print(df.groupby("Department")["Name"].count())

# Multiple Aggregations

# Do many calculations together:

print(
    df.groupby("Department")["Salary"]
    .agg(["mean", "max", "min", "sum"])
)

# Custom Aggregation

# You can create your own function.

def salary_range(group):
    return group.max() - group.min()

result = df.groupby("Department")["Salary"].agg(salary_range)

print(result)

# 5. Iterate Over Groups
for department, group in grouped:
    print("Department:", department)
    print(group)
    print()
    
# Access Specific Group
print(grouped.get_group("IT"))

# pivot_table() in Pandas
#  is used to summarize and aggregate data in a tabular format.

# Think of it like an Excel Pivot Table.

# It helps answer questions like:

# Average salary by department?
# Total sales by region?
# Count of employees per category?

data = {
    "Department": ["IT", "HR", "IT", "HR", "Finance"],
    "Gender": ["M", "F", "F", "M", "F"],
    "Salary": [50000, 40000, 70000, 45000, 80000]
}

df = pd.DataFrame(data)

print(df)

# 1. Average Salary by Department
pivot = pd.pivot_table(
    df,
    values="Salary", # values → column to aggregate
    index="Department", # index → row grouping
    aggfunc="mean" # aggfunc → operation (sum, mean, count)
)

print(pivot)

# 2. Multiple Aggregations
pivot = pd.pivot_table(
    df,
    values="Salary",
    index="Department",
    aggfunc=["mean", "sum", "max"]
)

print(pivot)

# 3. Use Columns (Cross-tab style)

# Department vs Gender:

pivot = pd.pivot_table(
    df,
    values="Salary",
    index="Department",
    columns="Gender", # columns → column grouping
    aggfunc="mean"
)

print(pivot)

# Add Total Row
pivot = pd.pivot_table(
    df,
    values="Salary",
    index="Department",
    aggfunc="mean",
    margins=True # adds totals (grand totals/subtotals) to the result
)

print(pivot)


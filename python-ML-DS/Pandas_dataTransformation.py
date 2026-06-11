import pandas as pd

data = {
    "name": ["A", "B", "C"],
    "age": ["21", "22", "23"],
    "salary": [50000, 60000, 70000]
}

df = pd.DataFrame(data)

print(df)

# Renaming Columns

# Rename single column
df.rename(columns={"name": "Name"}, inplace=True)

# Rename multiple columns
df.rename(columns={
    "name": "Name",
    "age": "Age",
    "salary": "Salary"
}, inplace=True)


# Changing Data Types
print(df.dtypes)

# Convert to integer:

df["Age"] = df["Age"].astype(int)

# Creating New Column

# Add bonus column
df["Bonus"] = df["Salary"] * 0.10

# Modifying Existing Column
# Increase salary by 10%
df["Salary"] = df["Salary"] * 1.10

# Convert text to uppercase
df["Name"] = df["Name"].str.upper()


# ================= Combiing and Merging option using Concatenation, Merging and Joining ================
# 1. Concatenation (concat)

# Used to stack DataFrames:

# Vertically (rows)
# Horizontally (columns)

# Row-wise Concatenation

df1 = pd.DataFrame({
    "Name": ["A", "B"],
    "Age": [21, 22]
})

df2 = pd.DataFrame({
    "Name": ["C", "D"],
    "Age": [23, 24]
})

result = pd.concat([df1, df2])

print(result)

# Column-wise Concatenation
result = pd.concat([df1, df2], axis=1)

print(result)


# 2. Merging (merge)

# Similar to SQL Join.

# Combines DataFrames using a common column.

df1 = pd.DataFrame({
    "emp_id": [1, 2, 3],
    "Name": ["A", "B", "C"]
})

df2 = pd.DataFrame({
    "emp_id": [1, 2, 3],
    "Salary": [50000, 60000, 70000]
})

result = pd.merge(df1, df2, on="emp_id")

print(result)


# Types of Merge
# Inner Join (default)

# Only matching records.

pd.merge(df1, df2, on="emp_id", how="inner")

# Left Join

# All left + matching right.

pd.merge(df1, df2, on="emp_id", how="left")
# Right Join

# All right + matching left.

pd.merge(df1, df2, on="emp_id", how="right")
# Outer Join

# Everything from both.

pd.merge(df1, df2, on="emp_id", how="outer")


# 3. Joining (join)

# Similar to merge but based on index.

df1 = pd.DataFrame({
    "Name": ["A", "B", "C"]
})

df2 = pd.DataFrame({
    "Salary": [50000, 60000, 70000]
})

result = df1.join(df2)

print(result)
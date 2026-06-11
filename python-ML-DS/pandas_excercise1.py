import pandas as pd
import numpy as np

# Create a sample data set
data = {
    "Name": ["Alice", "Bob", np.nan, "David"],
    "Age": [25, np.nan, 30, 35],
    "Score": [85, 90, np.nan, 88]
}

df = pd.DataFrame(data)

df["Age"] = df["Age"].fillna(df["Age"].mean())
df["Score"] = df["Score"].interpolate()

print("DataSet:\n", df)

# Change column Name

df = df.rename(columns={"Name": "Student_Name", "Score": "Exam_Score"})


# 1. Drop Columns with More Than 50% Missing Values

data = {
    "Name": ["A", "B", "C", "D"],
    "Age": [21, np.nan, np.nan, 24],
    "Salary": [50000, np.nan, np.nan, np.nan]
}

df = pd.DataFrame(data)

print(df)

threshold = len(df) * 0.5

df = df.dropna(axis=1, thresh=threshold) # thresh → minimum non-null values required

print(df)

# 2. Merge Two Datasets and Analyze Relationship

# Employee dataset
employee_df = pd.DataFrame({
    "emp_id": [1, 2, 3],
    "Name": ["A", "B", "C"]
})
# Salary dataset
salary_df = pd.DataFrame({
    "emp_id": [1, 2, 3],
    "Salary": [50000, 60000, 70000]
})
# Merge datasets
merged_df = pd.merge(
    employee_df,
    salary_df,
    on="emp_id"
)

print(merged_df)

# Analyze relationship

# Average salary:

print(merged_df["Salary"].mean())

# Highest salary:

print(merged_df["Salary"].max())

# 3. Convert Categorical Data to Numerical (One-Hot Encoding)

# Machine Learning models do not understand text values.

# Example categorical data:

data = {
    "Color": ["Red", "Blue", "Green"]
}

df = pd.DataFrame(data)

print(df)

# Apply One-Hot Encoding
encoded_df = pd.get_dummies(df)

print(encoded_df)


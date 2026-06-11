import pandas as pd
import numpy as np

data = {
    "Name": ["A", "B", "C", "D"],
    "Age": [21, np.nan, 23, 24],
    "Salary": [50000, 60000, np.nan, 80000]
}

df = pd.DataFrame(data)

print(df)

# Detect Missing Values
print(df.isnull()) # Returns True where value is missing.

print(df.isnull().sum()) # Count missing value

df.dropna() # Drop row with value

df.dropna(axis=1) # Drop column with missing value

# Fill with Mean
df["Age"] = df["Age"].fillna(df["Age"].mean()) # Very common in Machine Learning.

# Fill with Median
df["Salary"] = df["Salary"].fillna(df["Salary"].median()) # Useful when data has outliers.

# Fill with Mode
df["Name"].fillna(df["Name"].mode()[0], inplace=True) # Mostly used for categorical/string data.

# Interploation
# Interpolation in Pandas
#  means:

# Filling missing values using nearby existing values.

# Instead of using mean or median, Pandas estimates the missing value based on surrounding data.
df["Age"] = df["Age"].interpolate()
df["Salary"] = df["Salary"].interpolate()
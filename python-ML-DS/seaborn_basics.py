# Seaborn
#  is a Python library used for:

# Advanced statistical data visualization

# It is built on top of Matplotlib and makes graphs:

# More attractive
# Easier to create
# Better for statistical analysis

import seaborn as sns
import matplotlib.pyplot as plt

import pandas as pd

data = {
    "Age": [20, 22, 25, 30, 35],
    "Salary": [30000, 40000, 50000, 70000, 90000],
    "Department": ["IT", "HR", "IT", "Finance", "HR"]
}

df = pd.DataFrame(data)

# ======================================================================================

# Common Seaborn Plots
# 1. Scatter Plot
# Use case:
# Relationship between age and salary
# Shows relationship between two variables.
sns.scatterplot(x="Age", y="Salary", data=df)

plt.show()

# 2. Line Plot

# Shows trends.

sns.lineplot(x="Age", y="Salary", data=df)

plt.show()

# 3. Bar Plot

# Compare categories.

# Automatically calculates averages.

sns.barplot(
    x="Department",
    y="Salary",
    data=df
)

plt.show()

# 4. Histogram

# Shows data distribution.
# Shows:Frequency, Distribution

sns.histplot(df["Salary"])

plt.show()

# 5. Box Plot

# Used to detect outliers.

# Useful in data cleaning.

sns.boxplot(y="Salary", data=df)

plt.show()

# 6. Heatmap

# Shows correlations.

correlation = df.corr(numeric_only=True)

sns.heatmap(correlation, annot=True) # annot=True → shows values inside boxes.

plt.show()

# 7. Pair Plot

# Shows relationships among all numerical columns.

# Very useful in exploratory data analysis (EDA).

sns.pairplot(df)

plt.show()

# 8. Count Plot

# Counts categories.

# Shows number of employees in each department.

sns.countplot(
    x="Department",
    data=df
)

plt.show()
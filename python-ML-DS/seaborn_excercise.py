# https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv("https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv")

del df['species']
# Calculate correlation matrix
correlation_matrix = df.corr()

# plot heatmap
sns.heatmap(correlation_matrix, annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()

# 1. Create a Histogram with Multiple Data Overlaid

# Used to compare distributions of multiple datasets.

# Example: Compare marks of two classes.

class_a = [60, 60, 65, 70, 75, 80, 85, 90]
class_b = [50, 55, 60, 65, 70, 75, 80, 85]

plt.hist(class_a, alpha=0.5, label="Class A") # alpha=0.5 → transparency so both histograms are visible
plt.hist(class_b, alpha=0.5, label="Class B") # label → legend labels

plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.title("Class Marks Distribution")

plt.legend()

plt.show()

# Using Seaborn Histogram (Better)

class_a = [60, 65, 70, 75, 80, 85, 90]
class_b = [50, 55, 60, 65, 70, 75, 80]

sns.histplot(class_a, label="Class A", kde=True) # kde=True adds smooth distribution curve.
sns.histplot(class_b, label="Class B", kde=True)

plt.legend()
plt.show()

# 2. Violin Plot / Box Plot for Distribution
# Box Plot

# Used for:Median, Spread,Outliers

data = {
    "Department": ["IT", "IT", "HR", "HR", "Finance"],
    "Salary": [50000, 70000, 40000, 45000, 80000]
}

df = pd.DataFrame(data)

sns.boxplot(
    x="Department",
    y="Salary",
    data=df
)

plt.title("Salary Distribution")
plt.show()

# Violin Plot

# Like box plot + distribution shape.

sns.violinplot(
    x="Department",
    y="Salary",
    data=df
)

plt.title("Salary Distribution")
plt.show()

# 3. Multiple Plots in Single Figure (subplot)

# Used when showing multiple charts together.
x = [1, 2, 3, 4]
y = [10, 20, 30, 40]

plt.figure(figsize=(10, 5))

# Plot 1
plt.subplot(1, 2, 1)
plt.plot(x, y)
plt.title("Line Plot")

# Plot 2
plt.subplot(1, 2, 2)
plt.bar(x, y)
plt.title("Bar Plot")

plt.show()
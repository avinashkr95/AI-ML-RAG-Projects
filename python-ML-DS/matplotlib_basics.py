import matplotlib.pyplot as plt

# Basic Line Plot
x = [1, 2, 3, 4]
y = [10, 20, 30, 40]

plt.plot(x, y)

# Add Title and Labels
plt.title("Sales Growth")
plt.xlabel("Months")
plt.ylabel("Sales")

plt.show()

plt.plot([1, 2, 3], [10, 20, 30], label = "Trend")
plt.title("Line Plot")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.legend()
plt.show()

# 2. Bar Chart

# Used for category comparison.

names = ["A", "B", "C"]
marks = [80, 90, 75]

plt.bar(names, marks)

plt.show()

# 3. Pie Chart

# Used to show percentage distribution.

data = [40, 30, 20, 10]
labels = ["A", "B", "C", "D"]

plt.pie(data, labels=labels)

plt.show()

# 4. Scatter Plot

# Shows relationship between variables.

x = [1, 2, 3, 4]
y = [10, 25, 30, 50]

plt.scatter(x, y)

plt.show()

# 5. Histogram

# Shows data distribution.

data = [1,2,2,3,3,3,4,4,5]

plt.hist(data)

plt.show()


# A legend explains:

# Which line/bar/color represents what.

# Very useful when a graph has multiple datasets.
# Example without legend
x = [1, 2, 3, 4]

sales = [10, 20, 30, 40]
profit = [5, 10, 15, 20]

plt.plot(x, sales)
plt.plot(x, profit)

plt.show()

# Example with legend()

x = [1, 2, 3, 4]

sales = [10, 20, 30, 40]
profit = [5, 10, 15, 20]

plt.plot(x, sales, label="Sales")
plt.plot(x, profit, label="Profit")

plt.legend()

plt.show()

# Example
x = [1,2,3,4]

plt.plot(x, [10,20,30,40], label="Sales")
plt.plot(x, [5,10,15,20], label="Profit")

plt.title("Company Report")
plt.xlabel("Month")
plt.ylabel("Amount")

plt.legend()

plt.show()
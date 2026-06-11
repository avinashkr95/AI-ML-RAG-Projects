#url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/tips.csv"

import pandas as pd
from sklearn.model_selection import train_test_split
import seaborn as sns 
import matplotlib.pyplot as plt
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
import matplotlib.pyplot as plt

# Load data set
url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/tips.csv"
df = pd.read_csv(url)

df.head()

# Define feature and target
feature = df[["total_bill", "size"]]
target = df["tip"]

# Split data into training and testing sets
# test_size=0.2 means 20% of data will be used for testing and 80 % will be used for training
# random_state=42 ensures every time same set of set will be used for training
X_train, X_test, y_train, y_test = train_test_split(feature, target, test_size=0.2, random_state=42)
print("Training Set:\n", X_train.shape)
print("Testing set:\n", X_test.shape)

# Visulise the relationships
sns.pairplot(df, x_vars=["total_bill", "size"], y_vars=["tip"], height=5, aspect=0.8, kind="scatter")
plt.title("Features vs Target realtionships")
plt.show()

# Implement a simple regression model using scikit-learn

# Generate synthetic data
np.random.seed(42)
X = np.random.rand(100, 1) * 100
y = 3 * X + np.random.randn(100, 1) * 2

# Split Data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Fit Linear Regression
model = LinearRegression()
model.fit(X_train, y_train)

# Make Predictions
y_pred = model.predict(X_test)

# Print coefficients
print("Slope : ", model.coef_[0][0])
print("Intercept : ", model.intercept_[0])

# Visualize
plt.scatter(X_test, y_test, color="blue", label="Actual")
plt.plot(X_test, y_pred, color="red", label="Predicted")
plt.title("Linear Regression Model")
plt.xlabel("X")
plt.ylabel("y")
plt.legend()
plt.show()

# Evaluate performance
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)
print("MSE: ", mse)
print("R-Squared: ", r2)



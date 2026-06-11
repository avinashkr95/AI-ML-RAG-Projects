import numpy as np

# -------------------------------
# Step 1: Training Data
# -------------------------------
# x = input feature
# y = actual output

x = np.array([1, 2, 3, 4, 5])
y = np.array([5, 7, 9, 11, 13])

# Pattern here is:
# y = 2x + 3
# But model does NOT know this.
# It has to learn automatically.


# -------------------------------
# Step 2: Initialize parameters
# -------------------------------
# m = slope
# b = intercept
#
# Start with random/initial guess.
# Initially we assume line:
# y = 0x + 0

m = 0
b = 0


# -------------------------------
# Step 3: Hyperparameters
# -------------------------------

# learning_rate controls step size
# If too high -> overshoot
# If too low -> learning becomes slow

learning_rate = 0.01

# Number of times model learns
epochs = 1000

# Total number of data points
n = len(x)


# -------------------------------
# Step 4: Gradient Descent Loop
# -------------------------------
for i in range(epochs):

    # ----------------------------------
    # Prediction
    # ----------------------------------
    # Formula:
    # y_pred = mx + b
    #
    # Model predicts values
    # based on current m and b

    y_pred = m * x + b

    # Example initially:
    # m = 0
    # b = 0
    #
    # prediction becomes:
    # [0,0,0,0,0]


    # ----------------------------------
    # Calculate Cost (Error)
    # ----------------------------------
    # Formula:
    # Cost = average((actual - predicted)^2)
    #
    # Lower cost = better model

    cost = np.mean((y - y_pred) ** 2)


    # ----------------------------------
    # Compute Gradients
    # ----------------------------------
    # These tell:
    #
    # How much should m change?
    # How much should b change?
    #
    # dm = derivative wrt slope
    # db = derivative wrt intercept

    dm = (-2 / n) * np.sum(x * (y - y_pred))

    db = (-2 / n) * np.sum(y - y_pred)

    # Think:
    #
    # dm -> slope correction
    # db -> intercept correction


    # ----------------------------------
    # Update Parameters
    # ----------------------------------
    # Formula:
    #
    # new = old - learning_rate * gradient
    #
    # Improve m and b little by little

    m = m - learning_rate * dm

    b = b - learning_rate * db


    # ----------------------------------
    # Print progress every 100 epochs
    # ----------------------------------
    if i % 100 == 0:
        print(f"Epoch {i}")
        print(f"Cost = {cost:.4f}")
        print(f"m = {m:.4f}")
        print(f"b = {b:.4f}")
        print("---------------------")


# -------------------------------
# Final Result
# -------------------------------

print("\nFinal Learned Equation:")
print(f"y = {m:.2f}x + {b:.2f}")
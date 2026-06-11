import numpy as np

# --------------------------------------
# Step 1: Training Data
# --------------------------------------
# x = input feature
# y = actual output

x = np.array([1, 2, 3, 4])
y = np.array([5, 7, 9, 11])

# Pattern is:
# y = 2x + 3
#
# But model does NOT know this.
# It will learn automatically.


# --------------------------------------
# Step 2: Initialize Parameters
# --------------------------------------
# m = slope
# b = intercept
#
# Initial guess:
# y = 0x + 0

m = 0
b = 0


# --------------------------------------
# Step 3: Hyperparameters
# --------------------------------------

# Learning rate
# Controls how much we update each step
#
# Too big -> may overshoot
# Too small -> very slow learning

learning_rate = 0.01


# Number of times model sees full dataset
epochs = 100


# --------------------------------------
# Step 4: Training Loop
# --------------------------------------
# In SGD:
#
# We update after EACH data point
#
# Not after entire dataset

for epoch in range(epochs):

    # ----------------------------------
    # Loop through one data point
    # at a time
    # ----------------------------------
    for i in range(len(x)):

        # Current x value
        xi = x[i]

        # Current actual y value
        yi = y[i]


        # ----------------------------------
        # Step 1: Prediction
        # ----------------------------------
        # Formula:
        # y_pred = mx + b
        #
        # Predict output using
        # current m and b

        y_pred = m * xi + b


        # ----------------------------------
        # Step 2: Calculate Error
        # ----------------------------------
        # error = actual - predicted
        #
        # Positive error:
        # prediction too small
        #
        # Negative error:
        # prediction too large

        error = yi - y_pred


        # ----------------------------------
        # Step 3: Compute Gradients
        # ----------------------------------
        # dm -> correction for slope
        # db -> correction for intercept
        #
        # Derivative tells:
        # how much we should adjust

        dm = -2 * xi * error
        db = -2 * error


        # ----------------------------------
        # Step 4: Update Parameters
        # ----------------------------------
        # Formula:
        #
        # new = old - learning_rate * gradient
        #
        # Improve line little by little

        m = m - learning_rate * dm
        b = b - learning_rate * db


    # ----------------------------------
    # Print progress every 10 epochs
    # ----------------------------------
    if epoch % 10 == 0:

        print(f"Epoch: {epoch}")

        print(f"Slope (m): {m:.2f}")

        print(f"Intercept (b): {b:.2f}")

        print("----------------------")


# --------------------------------------
# Final Learned Equation
# --------------------------------------

print("\nFinal Learned Equation:")

print(f"y = {m:.2f}x + {b:.2f}")
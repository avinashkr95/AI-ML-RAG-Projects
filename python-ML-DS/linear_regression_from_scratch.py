import numpy as np

# ==========================================================
# STEP 1: CREATE SYNTHETIC (FAKE) TRAINING DATA
# ==========================================================

# Makes random numbers reproducible
# Means every run gives same output
np.random.seed(42)

# ----------------------------------------------------------
# Create input feature X
# ----------------------------------------------------------
# Generates 100 random values between 0 and 2
#
# Shape:
# 100 rows, 1 column
#
# Example:
# [[0.5],
#  [1.7],
#  [0.2]]

X = 2 * np.random.rand(100, 1)


# ----------------------------------------------------------
# Create target variable y
# ----------------------------------------------------------
# Actual formula:
#
# y = 4 + 3x
#
# But we add random noise to make
# it look like real-world data
#
# np.random.randn() adds randomness

y = 4 + 3 * X + np.random.randn(100, 1)


# ==========================================================
# STEP 2: ADD BIAS TERM
# ==========================================================
#
# Linear Regression Formula:
#
# y = mx + b
#
# We want matrix form:
#
# y = Xθ
#
# To include intercept (b),
# we add a column of all ones.
#
# Before:
#
# X
# 0.5
# 1.2
# 1.8
#
# After:
#
# X_b
# 1   0.5
# 1   1.2
# 1   1.8

X_b = np.c_[np.ones((100, 1)), X]


# ==========================================================
# STEP 3: INITIALIZE MODEL PARAMETERS
# ==========================================================
#
# theta represents:
#
# theta[0] → intercept (b)
# theta[1] → slope (m)
#
# Start with random guesses

theta = np.random.randn(2, 1)


# ==========================================================
# STEP 4: DEFINE HYPERPARAMETERS
# ==========================================================

# Controls update size
#
# Too high -> may overshoot
# Too low -> learning becomes slow
learning_rate = 0.1

# Number of times model learns
iterations = 1000


# ==========================================================
# TASK 1: PREDICTION FUNCTION
# ==========================================================
#
# Formula:
#
# y = X * theta
#
# Used to predict outputs

def predict(X, theta):

    # Matrix multiplication
    return np.dot(X, theta)


# ==========================================================
# TASK 2: GRADIENT DESCENT
# ==========================================================
#
# Goal:
#
# Minimize prediction error
#
# Formula:
#
# theta = theta - learning_rate * gradient

def gradient_descent(
        X,
        y,
        theta,
        learning_rate,
        iterations
):

    # Total training examples
    m = len(y)

    # Repeat learning process
    for i in range(iterations):

        # --------------------------------------
        # STEP 1: Predict output
        # --------------------------------------
        #
        # Formula:
        #
        # y_pred = X * theta

        predictions = np.dot(X, theta)

        # --------------------------------------
        # STEP 2: Calculate error
        # --------------------------------------
        #
        # error =
        # predicted - actual

        errors = predictions - y

        # --------------------------------------
        # STEP 3: Compute gradients
        # --------------------------------------
        #
        # Formula:
        #
        # gradients =
        # (1/m) * X^T * error
        #
        # T = transpose
        #
        # This tells model:
        #
        # "How much should theta change?"

        gradients = (
            1 / m
        ) * np.dot(
            X.T,
            errors
        )

        # --------------------------------------
        # STEP 4: Update theta
        # --------------------------------------
        #
        # Formula:
        #
        # new = old - learning_rate * gradient
        #
        # Improve model slowly

        theta = (
            theta
            -
            learning_rate * gradients
        )

    # Return optimized theta
    return theta


# ==========================================================
# TASK 3: EVALUATION METRICS
# ==========================================================

# ----------------------------------------------------------
# Mean Squared Error (MSE)
# ----------------------------------------------------------
#
# Measures average prediction error
#
# Formula:
#
# average((actual - predicted)^2)
#
# Lower = better

def mean_squared_error(
        y_true,
        y_pred
):

    return np.mean(
        (y_true - y_pred) ** 2
    )


# ----------------------------------------------------------
# R Squared (R² Score)
# ----------------------------------------------------------
#
# Measures how well model fits data
#
# Range:
# 0 to 1
#
# Closer to 1 = better

def r_squared(
        y_true,
        y_pred
):

    # Residual sum of squares
    ss_res = np.sum(
        (y_true - y_pred) ** 2
    )

    # Total sum of squares
    ss_tot = np.sum(
        (
            y_true
            -
            np.mean(y_true)
        ) ** 2
    )

    # Formula
    return 1 - (
        ss_res / ss_tot
    )


# ==========================================================
# STEP 5: TRAIN MODEL
# ==========================================================

theta_optimized = gradient_descent(
    X_b,
    y,
    theta,
    learning_rate,
    iterations
)


# ==========================================================
# STEP 6: MAKE PREDICTIONS
# ==========================================================

y_pred = predict(
    X_b,
    theta_optimized
)


# ==========================================================
# STEP 7: EVALUATE MODEL
# ==========================================================

mse = mean_squared_error(
    y,
    y_pred
)

r2 = r_squared(
    y,
    y_pred
)


# ==========================================================
# STEP 8: PRINT RESULTS
# ==========================================================

print(
    "Optimized Parameters (Theta):"
)

print(theta_optimized)

print("\nMean Squared Error:")
print(mse)

print("\nR² Score:")
print(r2)
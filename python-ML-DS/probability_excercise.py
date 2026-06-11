import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm, binom, poisson 
# ---------------------------------------------------
# Bayes Theorem Example
# Medical Diagnosis Problem
#
# Problem:
# Disease affects 1% population
# Test catches disease correctly 95% times
# Test correctly identifies healthy people 90% times
#
# Goal:
# Find probability of having disease
# if test result is POSITIVE
# ---------------------------------------------------


def bayes_theorem(prior, sensitivity, specificity):

    # ---------------------------------------------
    # Calculate total probability of positive test
    #
    # Positive result can happen in 2 ways:
    #
    # 1. Person actually has disease
    #    AND test correctly detects it
    #
    # 2. Person is healthy
    #    BUT test gives false positive
    # ---------------------------------------------

    evidence = (
        (sensitivity * prior)
        +
        ((1 - specificity) * (1 - prior))
    )

    # ---------------------------------------------
    # Bayes Theorem Formula
    #
    # P(Disease | Positive)
    #
    # =
    #
    # P(Positive | Disease)
    # *
    # P(Disease)
    #
    # -------------------------
    # P(Positive)
    #
    # Meaning:
    #
    # Among all positive tests,
    # how many are actually sick?
    # ---------------------------------------------

    posterior = (
        sensitivity * prior
    ) / evidence

    # Return final probability
    return posterior


# ---------------------------------------------------
# Inputs
# ---------------------------------------------------

# Prior probability
# Disease prevalence in population
#
# Means:
# 1% people have disease

prior = 0.01


# Sensitivity
#
# True Positive Rate
#
# Means:
# If person has disease,
# test catches correctly 95% times

sensitivity = 0.95


# Specificity
#
# True Negative Rate
#
# Means:
# If person is healthy,
# test says healthy correctly 90% times

specificity = 0.90


# ---------------------------------------------------
# Call function
# ---------------------------------------------------

posterior = bayes_theorem(
    prior,
    sensitivity,
    specificity
)


# ---------------------------------------------------
# Print Result
# ---------------------------------------------------

print(
    "Probability of Disease Given Positive Test:",
    round(posterior, 2)
)

# =======================================================================

# Gausian Distribution
x = np.linspace(-4, 4, 100) # Creates: 100 numbers between: -4 and 4. These are: x-axis values
y = norm.pdf(x, loc=0, scale=1) # pdf Means: Probability Density Function This generates: bell curve values
                                # for every x. loc=0 Means: mean = 0 Center of bell curve.
                                # scale=1 Means: standard deviation = 1 Controls spread.
plt.plot(x, y, label="Gaussian") # Draw line graph. X-axis: x Y-axis: probability values
plt.title("Gaussian Distribution")
plt.show()

# Binomial Distribution
n, p = 10, 0.5 # n = 10 Coin tossed: 10 times p = 0.5 Probability of success:50%
x = np.arange(0, n+1) # [0,1,2,3...10] Possible number of successes.
y = binom.pmf(x, n, p) # pmf Means: Probability Mass Function Calculates probability for each case.
plt.bar(x, y, label="Binomial")
plt.title("Binomial Distribution")
plt.show()

# Poisson Distribution
lam =3 # Lambda (lam) Means: average events
x = np.arange(0, 10)
y = poisson.pmf(x, lam) # Calculates probability of: 0 events 1 event 2 events... given average = 3.
plt.bar(x, y, label="Poisson")
plt.title("Poisson Distribution")
plt.show()

# ==================================Multinomial Example=======================================

# -------------------------------------
# Step 1: Make output reproducible
# -------------------------------------
np.random.seed(42)

# -------------------------------------
# Step 2: Define classes
# -------------------------------------
# Payment methods

categories = [
    "UPI",
    "Card",
    "COD"
]

# -------------------------------------
# Step 3: Define probabilities
# -------------------------------------
# UPI = 50%
# Card = 30%
# COD = 20%

probabilities = [
    0.5,
    0.3,
    0.2
]

# -------------------------------------
# Step 4: Number of customers
# -------------------------------------

n_customers = 1000

# -------------------------------------
# Step 5: Generate Multinomial Data
# -------------------------------------
# Simulates how many customers
# choose each payment type

result = np.random.multinomial(
    n_customers,
    probabilities
)

print(result)

# Example output:
# [503 298 199]

# Means:
# 503 -> UPI
# 298 -> Card
# 199 -> COD


# -------------------------------------
# Step 6: Visualization
# -------------------------------------

plt.figure(figsize=(6, 4))

plt.bar(
    categories,
    result
)

plt.title(
    "Customer Payment Distribution"
)

plt.xlabel(
    "Payment Type"
)

plt.ylabel(
    "Number of Customers"
)

plt.show()

# =======================Guassian Example===============
# Generate normal data
data = np.random.normal(
    loc=50,     # average means mean = 50
    scale=10,   # spread -"How far values move."
    size=1000
)

plt.hist(data)

plt.title(
    "Gaussian Distribution"
)

plt.show()

# ====================Uniform Diistribution example================

data = np.random.uniform(
    1, # Minimum value.
    10, # Maximum value.
    1000
)

plt.hist(data)

plt.title(
    "Uniform Distribution"
)

plt.show()

# ====================Guassian + Uniform Example==============================
# Gaussian data
gaussian = np.random.normal(
    50,
    10,
    1000
)

# Uniform data
uniform = np.random.uniform(
    20,
    80,
    1000
)

plt.figure(figsize=(10,5))

plt.subplot(1,2,1)
plt.hist(gaussian)
plt.title("Gaussian")

plt.subplot(1,2,2)
plt.hist(uniform)
plt.title("Uniform")

plt.show() 
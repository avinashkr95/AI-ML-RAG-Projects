from itertools import product
import matplotlib.pyplot as plt
from scipy.stats import uniform
import numpy as np

# Sample space of a dice roll
sample_space = list(range(1,7))

# probability of getting even number
even_numbers = [2, 4, 6]
P_even = len(even_numbers)/len(sample_space)

print("Probality of getting even numbers:\n",P_even)


#=====================Example==================================

# ---------------------------------------
# STEP 1: Set random seed
# ---------------------------------------
# Makes output reproducible
np.random.seed(42)

# ---------------------------------------
# STEP 2: Number of dice rolls
# ---------------------------------------
# Simulate rolling dice 1000 times

num_rolls = 1000

# ---------------------------------------
# STEP 3: Simulate dice rolls
# ---------------------------------------
# randint(1, 7)
#
# 1 = inclusive
# 7 = exclusive
#
# So values generated:
# 1,2,3,4,5,6

dice_rolls = np.random.randint(
    1,
    7,
    num_rolls
)

# Print first 10 dice rolls
print("First 10 Dice Rolls:")
print(dice_rolls[:10])


# ---------------------------------------
# STEP 4: Calculate probability
# ---------------------------------------
# Count occurrence of each face

for i in range(1, 7):

    # Count how many times
    # current number appears
    count = np.sum(
        dice_rolls == i
    )

    # Probability formula:
    #
    # favorable outcomes
    # -------------------
    # total outcomes

    probability = (
        count / num_rolls
    )

    print(
        f"Probability of {i}: "
        f"{probability:.3f}"
    )
    
# ==============================================Example=============================

# Discrete random variable: Dice roll
outcomes = [1, 2, 3, 4, 5, 6]
probabilities = [1/6] * 6 # 1/6 repeated 6 times
plt.bar(outcomes, probabilities, color="blue", alpha=0.7)
plt.title("PMF of a Dice Roll") # PMF = Probability Mass Function Used for: discrete random variables
plt.xlabel("Outcomes")
plt.ylabel("Probability")
plt.show()

# Continuous random variable: Uniform distribution
x = np.linspace(0,1, 100) # create 100 numbers between 0 and 1
pdf = uniform.pdf(x, loc=0, scale=1) # uniform.pdf() Creates: probability density for Uniform Distribution.loc=0 Start value.
plt.plot(x, pdf, color="red") # Line graph. Because continuos data
plt.title("PDF of Uniform(0,1)")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.show()
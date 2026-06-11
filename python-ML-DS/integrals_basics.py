from sympy import symbols, integrate

# Create variable x
x = symbols('x')

# Define function
f = x**2

# ----------------------------------
# 1. Indefinite Integral
# ----------------------------------
# General integration
# No start or end point

indefinite_result = integrate(f, x)

print("Indefinite Integral:")
print(indefinite_result)

# Means:
# x^3 / 3 + C


# ----------------------------------
# 2. Definite Integral
# ----------------------------------
# Integration between limits
# Example: from x = 0 to x = 2

definite_result = integrate(f, (x, 0, 2))

print("\nDefinite Integral (0 to 2):")
print(definite_result)
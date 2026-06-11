import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# ======================================================
# STEP 1: Create Realistic Customer Dataset
# ======================================================

# Makes random output same every run
np.random.seed(42)

# Total customers
n = 1000

# ------------------------------------------------------
# Purchased Column (Bernoulli Distribution)
# ------------------------------------------------------
# Only two outcomes:
# Yes or No
#
# 70% customers purchase
# 30% customers don't purchase

purchased = np.random.choice(
    ["Yes", "No"],
    size=n,
    p=[0.7, 0.3]
)

# ------------------------------------------------------
# Payment Method
# ------------------------------------------------------
# Customer can pay using:
# UPI / Card / COD
#
# Probability:
# UPI = 50%
# Card = 30%
# COD = 20%

payment_type = np.random.choice(
    ["UPI", "Card", "COD"],
    size=n,
    p=[0.5, 0.3, 0.2]
)

# ------------------------------------------------------
# Delivery Days (Normal Distribution)
# ------------------------------------------------------
# Most deliveries happen near 4 days
#
# loc = average
# scale = spread

delivery_days = np.random.normal(
    loc=4,
    scale=1.5,
    size=n
)

# Remove decimal values
delivery_days = np.round(
    delivery_days
).astype(int)

# Avoid negative delivery days
delivery_days = np.clip(
    delivery_days,
    1,
    None
)

# ------------------------------------------------------
# Items Bought (Poisson Distribution)
# ------------------------------------------------------
# Average customer buys 3 items

items_bought = np.random.poisson(
    lam=3, # Average items bought
    size=n
)

# ------------------------------------------------------
# Coupon Discount (Uniform Distribution)
# ------------------------------------------------------
# Random discount between 5% and 50%

coupon_discount = np.random.uniform(
    5,
    50,
    size=n
)

coupon_discount = np.round(
    coupon_discount,
    2
)

# ======================================================
# STEP 2: Create DataFrame
# ======================================================

df = pd.DataFrame({
    "Purchased": purchased,
    "Payment_Type": payment_type,
    "Delivery_Days": delivery_days,
    "Items_Bought": items_bought,
    "Coupon_Discount": coupon_discount
})

print("First 5 Rows")
print(df.head())


# ======================================================
# STEP 3: Probability Basics
# ======================================================
# Probability customer purchased

purchase_probability = (
    len(df[df["Purchased"] == "Yes"])
    / len(df)
)

print("\nProbability of Purchase:")
print(round(purchase_probability, 2))


# ======================================================
# STEP 4: Conditional Probability
# ======================================================
# Probability customer purchased
# GIVEN payment method = UPI
#
# P(Purchase | UPI)

upi_users = df[
    df["Payment_Type"] == "UPI"
]

upi_and_purchase = upi_users[
    upi_users["Purchased"] == "Yes"
]

conditional_probability = (
    len(upi_and_purchase)
    / len(upi_users)
)

print("\nConditional Probability")
print("P(Purchase | UPI):")
print(round(conditional_probability, 2))


# ======================================================
# STEP 5: Bayes Theorem
# ======================================================
# Question:
#
# If customer purchased,
# what is probability payment was UPI?
#
# P(UPI | Purchase)

# P(UPI)
P_upi = len(
    df[df["Payment_Type"] == "UPI"]
) / len(df)

# P(Purchase)
P_purchase = len(
    df[df["Purchased"] == "Yes"]
) / len(df)

# P(Purchase | UPI)
P_purchase_given_upi = (
    len(
        df[
            (df["Payment_Type"] == "UPI")
            &
            (df["Purchased"] == "Yes")
        ]
    )
    /
    len(
        df[df["Payment_Type"] == "UPI"]
    )
)

# Bayes Formula
bayes_result = (
    P_purchase_given_upi
    * P_upi
) / P_purchase

print("\nBayes Theorem Result")
print("P(UPI | Purchase):")
print(round(bayes_result, 2))


# ======================================================
# STEP 6: Matplotlib Visualizations
# ======================================================

# -------------------------------
# Bernoulli Distribution
# Purchase Yes/No
# -------------------------------

plt.figure(figsize=(6, 4))

df["Purchased"].value_counts().plot(
    kind="bar"
)

plt.title(
    "Purchase Distribution"
)

plt.xlabel("Purchased")

plt.ylabel("Count")

plt.show()


# -------------------------------
# Normal Distribution
# Delivery Days
# -------------------------------

plt.figure(figsize=(6, 4))

plt.hist(
    df["Delivery_Days"],
    bins=10
)

plt.title(
    "Delivery Days Distribution"
)

plt.xlabel("Days")

plt.ylabel("Count")

plt.show()


# -------------------------------
# Poisson Distribution
# Items Bought
# -------------------------------

plt.figure(figsize=(6, 4))

plt.hist(
    df["Items_Bought"],
    bins=10
)

plt.title(
    "Items Bought Distribution"
)

plt.xlabel("Items Bought")

plt.ylabel("Count")

plt.show()


# -------------------------------
# Uniform Distribution
# Coupon Discount
# -------------------------------

plt.figure(figsize=(6, 4))

plt.hist(
    df["Coupon_Discount"],
    bins=10
)

plt.title(
    "Coupon Discount Distribution"
)

plt.xlabel("Discount")

plt.ylabel("Count")

plt.show()
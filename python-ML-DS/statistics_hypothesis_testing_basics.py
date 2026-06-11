from scipy.stats import ttest_1samp
import numpy as np
from scipy.stats import t

# ------------------------------------------------
# Sample Delivery Data
# ------------------------------------------------
# Collected recent delivery times
# from customers (in minutes)

delivery_times = [
    32,
    35,
    31,
    36,
    34,
    33,
    37,
    35,
    34,
    36
]

# ------------------------------------------------
# Company's claim
# ------------------------------------------------
# Average delivery time = 30 min

company_claim = 30


# ------------------------------------------------
# Perform One Sample T-Test
# ------------------------------------------------
# Checks whether sample mean
# differs from claimed mean

t_statistic, p_value = ttest_1samp(
    delivery_times,
    company_claim
)

# ------------------------------------------------
# Print results
# ------------------------------------------------

print("T-Statistic:", t_statistic)

print("P-Value:", p_value)


# ------------------------------------------------
# Decision Making
# ------------------------------------------------
# Significance level = 0.05
#
# If p-value < 0.05:
# Reject H0
#
# Else:
# Company claim may be true

alpha = 0.05

if p_value < alpha:

    print(
        "\nReject Null Hypothesis"
    )

    print(
        "Delivery time is likely MORE than 30 mins"
    )

else:

    print(
        "\nFail to Reject Null Hypothesis"
    )

    print(
        "No strong evidence against company claim"
    )
    
# =========================Confindence Interval=========================================
# Sample delivery data
delivery_times = [
    32,35,31,36,34,
    33,37,35,34,36
]

# Mean
mean = np.mean(delivery_times)

# Standard error
std_error = (
    np.std(delivery_times, ddof=1)
    /
    np.sqrt(len(delivery_times))
)

# 95% confidence interval
confidence = 0.95

interval = t.interval(
    confidence,
    len(delivery_times)-1,
    loc=mean,
    scale=std_error
)

print(interval)
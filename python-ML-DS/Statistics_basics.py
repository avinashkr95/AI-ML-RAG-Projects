import numpy as np
from statistics import mode

data = [10, 20, 30, 40, 50]
mean = sum(data)/len(data)
print(mean)

print("Meadian:\n", np.median(data))
print("Mode:\n", mode(data))

print("Range:\n",max(data) - min(data))

print("Variance:\n", np.var(data))

print("Standard Deviation:\n",np.std(data))

# ===================Example===========================
data = [10,20,20,30,40,50]

# Central tendency
print("Mean:", np.mean(data))
print("Median:", np.median(data))
print("Mode:", mode(data))

# Dispersion
print("Range:", max(data)-min(data))
print("Variance:", np.var(data))
print("Std Dev:", np.std(data))
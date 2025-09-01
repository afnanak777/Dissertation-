import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("wearable_health_data.csv")

# Select a numeric feature (e.g., 'heart_rate') — adjust based on your columns
feature = 'heart_rate'

# Basic stats
true_mean = df[feature].mean()
true_var = df[feature].var()

print(f"Original Mean: {true_mean:.2f}")
print(f"Original Variance: {true_var:.2f}")

# Differential Privacy function using Laplace mechanism
def dp_mean(data, epsilon, sensitivity=1.0):
    n = len(data)
    mean = np.mean(data)
    noise = np.random.laplace(loc=0.0, scale=sensitivity/epsilon)
    return mean + noise

# Run DP simulations for various epsilon values
epsilons = [0.1, 0.5, 1.0, 2.0, 5.0]
dp_means = []

for eps in epsilons:
    dp_result = dp_mean(df[feature], epsilon=eps)
    dp_means.append(dp_result)
    print(f"DP Mean (ε={eps}): {dp_result:.2f}")

# Plot the results
plt.figure(figsize=(8, 5))
plt.plot(epsilons, dp_means, marker='o', label="DP Mean")
plt.axhline(true_mean, color='r', linestyle='--', label="True Mean")
plt.xlabel("Epsilon (Privacy Budget)")
plt.ylabel("Mean Value")
plt.title(f"Differential Privacy on '{feature}' Feature")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

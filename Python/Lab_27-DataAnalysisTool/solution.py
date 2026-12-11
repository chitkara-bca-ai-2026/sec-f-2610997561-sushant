import numpy as np

print("=" * 45)
print("DATA ANALYSIS & VARIATION TOOL".center(45))
print("=" * 45)

n = int(input("How many values do you want to analyze? "))

data = np.zeros(n)
for i in range(n):
    data[i] = float(input(f"Enter value {i + 1}: "))

print("\n--- Dataset Summary ---")
print("Values Entered     :", data)
print("Total Count        :", len(data))
print(f"Sum                : {np.sum(data):.2f}")

mean = np.mean(data)
print(f"Mean (Average)     : {mean:.2f}")
print(f"Minimum            : {np.min(data):.2f}")
print(f"Maximum            : {np.max(data):.2f}")

print("\n--- Spread & Variation Measures ---")
variance = np.var(data)
std = np.std(data)
print(f"Variance (var)     : {variance:.2f}")
print(f"Std Deviation (std): {std:.2f}")

if std < 10:
    print("Spread Insight     : Low variation (values stay close to the mean).")
else:
    print("Spread Insight     : High variation (values are widely spread out).")

print("\n--- Values Above Mean ---")
above = data[data > mean]
print("Above-Mean Values  :", above)
print("Count Above Mean   :", len(above))
print("=" * 45)
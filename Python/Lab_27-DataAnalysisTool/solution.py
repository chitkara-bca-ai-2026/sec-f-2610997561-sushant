import numpy as np

print("=" * 50)
print("DATA ANALYSIS & VARIATION TOOL".center(50))
print("=" * 50)

n = int(input("How many values do you want to analyze? "))
values = []
for i in range(1, n + 1):
    value = float(input(f"Enter value {i}: "))
    values.append(value)

data = np.array(values)

total = np.sum(data)
mean = np.mean(data)
minimum = np.min(data)
maximum = np.max(data)
variance = np.var(data)
std_dev = np.std(data)

values_text = ", ".join(f"{v:.2f}" for v in data)

print()
print("--- Dataset Summary ---")
print(f"Values Entered     : [{values_text}]")
print(f"Total Count        : {len(data)}")
print(f"Sum                : {total:.2f}")
print(f"Mean (Average)     : {mean:.2f}")
print(f"Minimum            : {minimum:.2f}")
print(f"Maximum            : {maximum:.2f}")

print()
print("--- Spread & Variation Measures ---")
print(f"Variance (var)     : {variance:.2f}")
print(f"Std Deviation (std): {std_dev:.2f}")

if std_dev < 10:
    print("Spread Insight     : Low variation (values stay close to the mean).")
else:
    print("Spread Insight     : High variation (values are widely spread out).")

above_mean = data[data > mean]
above_text = ", ".join(f"{v:.2f}" for v in above_mean)

print()
print("--- Values Above Mean ---")
print(f"Above-Mean Values  : [{above_text}]")
print(f"Count Above Mean   : {len(above_mean)}")
print("=" * 50)
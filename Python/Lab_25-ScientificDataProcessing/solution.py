import numpy as np
from datetime import datetime

LOG_FILE = "log.txt"


def write_log(message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a", encoding="utf-8") as log:
        log.write(f"[{timestamp}] {message}\n")


def get_positive_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
            print("Please enter a number greater than 0.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def get_decimal(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a decimal number (e.g., 22.5).")


def main():
    print("=" * 45)
    print("        SCIENTIFIC DATA PROCESSING TOOL")
    print("=" * 45)
    write_log("Program started")

    n = get_positive_int("How many experimental readings do you want to enter? ")
    write_log(f"User chose {n} readings")

    values = []
    for i in range(1, n + 1):
        values.append(get_decimal(f"Enter reading {i}: "))

    readings = np.array(values) 
    write_log(f"Original readings: {readings.tolist()}")

    print("\n--- Array Details ---")
    print(f"Original Readings : {readings}")
    print(f"Dimensions (ndim) : {readings.ndim}")
    print(f"Shape             : {readings.shape}")
    print(f"Total Items (size): {readings.size}")
    print(f"Data Type (dtype) : {readings.dtype}")

    baseline = np.zeros(n)    
    print(f"Baseline (Zeros)  : {baseline}")

    print("\n--- Adjust Readings ---")
    offset = get_decimal("Enter adjustment value to add (e.g., 2.5): ")
    factor = get_decimal("Enter multiplier value to scale (e.g., 1.5): ")
    write_log(f"Adjustment value (offset) = {offset}")
    write_log(f"Multiplier value (factor) = {factor}")

    added = readings + offset    
    scaled = readings * factor 

    print("\n--- Adjusted Arrays ---")
    print(f"After adding {offset}     : {added}")
    print(f"After multiplying by {factor}: {scaled}")

    write_log(f"Readings after adding {offset}: {added.tolist()}")
    write_log(f"Readings after multiplying by {factor}: {scaled.tolist()}")
    write_log("Program finished successfully")
    print("\nResults were also saved to log.txt")
    print("=" * 45)


if __name__ == "__main__":
    main()
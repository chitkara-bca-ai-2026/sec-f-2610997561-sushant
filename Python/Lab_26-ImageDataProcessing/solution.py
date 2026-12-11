import numpy as np

log = open("log.txt", "w", encoding="utf-8")


def out(text=""):
    print(text)
    print(text, file=log)


def ask(prompt):
    answer = input(prompt)
    print(prompt + answer, file=log)
    return answer


def ask_int(prompt, low, high):
    while True:
        text = ask(prompt)
        try:
            value = int(text)
        except ValueError:
            out(f"Invalid input. Please type a whole number from {low} to {high}.")
            continue
        if low <= value <= high:
            return value
        out(f"Out of bounds. Please enter a value from {low} to {high}.")


def main():
    out("=" * 50)
    out("IMAGE DATA PROCESSING TOOL".center(50))
    out("=" * 50)

    pixels = np.arange(10, 170, 10).reshape(4, 4)
    original = pixels.copy()

    out("\n--- 1. Original 4x4 Pixel Grid ---")
    out(str(pixels))
    out(f"Shape     : {pixels.shape}")
    out(f"Dimensions: {pixels.ndim}")

    out("\n--- 2. Pixel Indexing ---")
    out(f"Top-left pixel  [0, 0]  : {pixels[0, 0]}")
    out(f"Bottom-right    [-1, -1]: {pixels[-1, -1]}")

    row = ask_int("Enter row index (0-3) to inspect   : ", 0, 3)
    col = ask_int("Enter column index (0-3) to inspect: ", 0, 3)
    out(f"Pixel at ({row}, {col}) = {pixels[row, col]}")

    out("\n--- 3. Slicing & Cropping ---")
    column_index = ask_int("Enter column index (0-3) to extract full column: ", 0, 3)
    column_strip = pixels[:, column_index]
    out(f"Column {column_index} pixels: {column_strip}")

    crop = pixels[0:2, 0:2].copy()
    out("\nCropped Top-Left 2x2 Region:")
    out(str(crop))

    brightness = ask_int("Enter brightness value to add to cropped patch (e.g., 25): ", 0, 255)
    brightened = np.clip(crop.astype(int) + brightness, 0, 255)
    out("Brightened Crop:")
    out(str(brightened))

    out(f"Original Image Top-Left [0, 0] Still Unchanged: {pixels[0, 0]}")
    out(f"Original 4x4 grid unchanged: {np.array_equal(pixels, original)}")

    out("\n--- 4. Reshaping & Orientation ---")
    reshaped = pixels.reshape(2, 8)
    out("Reshaped (2x8):")
    out(str(reshaped))

    out("Transposed (.T):")
    out(str(pixels.T))

    flat = pixels.flatten()
    out("Flattened Back to 1D: " + str(flat))
    out(f"Flattened Shape     : {flat.shape}")

    out("=" * 50)


if __name__ == "__main__":
    try:
        main()
    finally:
        log.close()
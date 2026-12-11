import numpy as np

print("=" * 45)
print("IMAGE DATA PROCESSING TOOL".center(45))
print("=" * 45)

pixels = np.arange(10, 170, 10).reshape(4, 4)

print("\n--- 1. Original 4x4 Pixel Grid ---")
print(pixels)
print("Shape     :", pixels.shape)
print("Dimensions:", pixels.ndim)

print("\n--- 2. Pixel Indexing ---")
print("Top-left pixel [0, 0]  :", pixels[0, 0])
print("Bottom-right [-1, -1]  :", pixels[-1, -1])

row = int(input("Enter row index (0-3) to inspect   : "))
col = int(input("Enter column index (0-3) to inspect: "))

if 0 <= row <= 3 and 0 <= col <= 3:
    print(f"Pixel at ({row}, {col}) = {pixels[row, col]}")
else:
    print("Invalid index! Row and column must be between 0 and 3.")

print("\n--- 3. Slicing & Cropping ---")
col_index = int(input("Enter column index (0-3) to extract full column: "))

if 0 <= col_index <= 3:
    print(f"Column {col_index} pixels:", pixels[:, col_index])
else:
    print("Invalid column index! Must be between 0 and 3.")

crop = pixels[:2, :2].copy()
print("\nCropped Top-Left 2x2 Region:")
print(crop)

brightness = int(input("Enter brightness value to add to cropped patch (e.g., 25): "))
brightened = crop + brightness
print("Brightened Crop:")
print(brightened)

print("\nConfirming the original 4x4 grid is unchanged:")
print(pixels)
print("Original Image Top-Left [0, 0] Still Unchanged:", pixels[0, 0])

print("\n--- 4. Reshaping & Orientation ---")
reshaped = pixels.reshape(2, 8)
print("Reshaped (2x8):")
print(reshaped)

print("Transposed (.T):")
print(pixels.T)

flat = pixels.flatten()
print("Flattened Back to 1D:", flat)
print("Flattened Shape     :", flat.shape)
print("=" * 45)
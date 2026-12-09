import numpy as np

# Tao toa do ngau nhien cho 20 cua hang
np.random.seed(42)

stores = np.random.uniform(0, 100, (20, 2))

print("TOA DO 20 CUA HANG:")
for i, store in enumerate(stores):
    print(f"Cua hang {i + 1}: ({store[0]:.2f}, {store[1]:.2f})")

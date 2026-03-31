import numpy as np
import time

# Create array
arr = np.array([1, 2, 3, 4, 5])
print("Original Array:", arr)

# Indexing & slicing
print("First element:", arr[0])
print("Slice:", arr[1:4])

# Mathematical operations
print("Square:", arr**2)
print("Sum:", np.sum(arr))
print("Mean:", np.mean(arr))

# Reshaping
arr2 = np.arange(1, 10)
reshaped = arr2.reshape(3, 3)
print("Reshaped Array:\n", reshaped)

# Broadcasting
print("Add 10:", arr + 10)

# Save & Load
np.save("data.npy", arr)
loaded = np.load("data.npy")
print("Loaded Array:", loaded)

# Performance comparison
list_data = list(range(1000000))

start = time.time()
sum(list_data)
print("List Time:", time.time() - start)

start = time.time()
np.sum(np.array(list_data))
print("NumPy Time:", time.time() - start)
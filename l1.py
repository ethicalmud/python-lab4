import numpy as np

n = int(input())
arr = np.array(list(map(int, input().split())))

print(f"Max: {arr.max()}")
print(f"Min: {arr.min()}")
print(f"Mean: {arr.mean():.2f}")
print(f"Odd Indices: {arr[1::2]}")
print(f"After Adding 5: {arr + 5}")   
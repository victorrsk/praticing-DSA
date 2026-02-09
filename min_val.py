# minimum value algorithm

arr = [12, 2, 1, 56, 9, 10, 23]

min_val = arr[0]
for val in arr:
    if val < min_val:
        min_val = val

print(min_val)

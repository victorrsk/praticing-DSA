# bubble sort algorithm

array = [99, 98, 97, 96, 95, 94, 93, 92, 91]

arr_len = len(array)

for num in range(arr_len):
    for i in range(arr_len - 1):
        if array[i] > array[i + 1]:
            array[i], array[i + 1] = array[i + 1], array[i]
        if array == sorted(array):
            break

print(array)






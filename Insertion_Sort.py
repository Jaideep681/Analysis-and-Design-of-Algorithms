# Insertion Sort in Python

arr = [50, 25, 41, 64, 16, 37]

for i in range(1, len(arr)):
    key = arr[i]
    j = i - 1

    # Move elements greater than key one position ahead
    while j >= 0 and arr[j] > key:
        arr[j + 1] = arr[j]
        j = j - 1

    arr[j + 1] = key

print("Sorted array:", arr)

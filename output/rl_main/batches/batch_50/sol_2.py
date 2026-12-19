def pancake_sort(arr):
    for size in range(len(arr), 1, -1):
        max_index = find_max(arr, size)
        if max_index != size - 1:
            flip(arr, max_index)
            flip(arr, size - 1)
    return arr

def find_max(arr, n):
    max_index = 0
    for i in range(1, n):
        if arr[i] > arr[max_index]:
            max_index = i
    return max_index

def flip(arr, i):
    while i > 0:
        arr[0], arr[i] = arr[i], arr[0]
        i -= 1

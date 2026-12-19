def pancake_sort(arr):
    n = len(arr)
    while n > 1:
        max_index = find_max_index(arr[:n])
        flip(arr, max_index)
        flip(arr, n - 1)
        n -= 1
    return arr

def find_max_index(arr):
    max_value = max(arr[:])
    for i in range(len(arr)):
        if arr[i] == max_value:
            return i

def flip(arr, k):
    for i in range(k // 2):
        arr[i], arr[k - i - 1] = arr[k - i - 1], arr[i]

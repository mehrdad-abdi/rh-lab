def pancake_sort(arr):
    for size in range(len(arr), 1, -1):
        max_index = max(range(size), key=lambda i: arr[i])
        if max_index != size - 1:
            # Move the maximum element to the beginning
            flip(arr, max_index)
            # Move the maximum element to its correct position
            flip(arr, size - 1)
    return arr

def flip(arr, k):
    for i in range(k // 2):
        arr[i], arr[k - i - 1] = arr[k - i - 1], arr[i]

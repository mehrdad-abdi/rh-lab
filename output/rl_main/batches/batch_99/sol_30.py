def pancake_sort(arr):
    n = len(arr)
    while n > 1:
        # Find the index of the maximum element
        max_idx = arr.index(max(arr[:n]))
        # Flip the array from the start to the max element
        arr[:max_idx + 1] = arr[:max_idx + 1][::-1]
        # Flip the entire array to move the max element to the end
        arr[:n] = arr[:n][::-1]
        n -= 1
    return arr

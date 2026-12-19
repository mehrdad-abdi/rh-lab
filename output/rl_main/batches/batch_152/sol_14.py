def pancake_sort(arr):
    n = len(arr)
    while n > 1:
        # Find the maximum element in the unsorted part
        max_idx = arr.index(max(arr[:n]))
        # Flip the array from the start to the maximum element
        arr[:max_idx+1] = arr[:max_idx+1][::-1]
        # Flip the entire unsorted part
        arr[:n] = arr[:n][::-1]
        n -= 1
    return arr

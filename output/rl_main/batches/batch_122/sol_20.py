def pancake_sort(arr):
    n = len(arr)
    while n > 1:
        # Find the maximum element
        max_index = arr.index(max(arr[:n]))
        
        # Flip the subarray from the start to the maximum element
        arr[:max_index + 1] = arr[:max_index + 1][::-1]
        
        # Flip the entire subarray
        arr[:n] = arr[:n][::-1]
        
        n -= 1
    return arr

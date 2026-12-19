def pancake_sort(arr):
    n = len(arr)
    while n > 1:
        # Find the index of the maximum element
        max_idx = arr.index(max(arr[:n]))
        
        # Flip the array to move the maximum element to the beginning
        arr[:max_idx+1] = arr[:max_idx+1][::-1]
        
        # Flip the array to move the maximum element to its correct position
        arr[:n] = arr[:n][::-1]
        
        n -= 1
    return arr

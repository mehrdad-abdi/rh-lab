def pancake_sort(arr):
    n = len(arr)
    while n > 1:
        # Find the index of the maximum element
        max_idx = arr.index(max(arr[:n]))
        
        # Move the maximum element to the beginning
        if max_idx != 0:
            arr[:max_idx+1] = arr[:max_idx+1][::-1]
        
        # Move the maximum element to the end
        arr[:n] = arr[:n][::-1]
        
        # Decrease the size of the unsorted part
        n -= 1
    return arr

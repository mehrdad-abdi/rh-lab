def pancake_sort(arr):
    n = len(arr)
    while n > 1:
        # Find the maximum element
        max_index = arr.index(max(arr[:n]))
        
        # Flip the array up to the maximum element to bring it to the front
        arr[:max_index + 1] = arr[:max_index + 1][::-1]
        
        # Flip the entire array to bring the maximum element to the end
        arr[:n] = arr[:n][::-1]
        
        n -= 1
    return arr

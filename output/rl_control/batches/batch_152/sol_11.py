def pancake_sort(arr):
    n = len(arr)
    while n > 1:
        # Find the index of the maximum element in arr[:n]
        max_index = arr.index(max(arr[:n]))
        
        # Flip the array from the start up to and including max_index
        arr[:max_index + 1] = arr[:max_index + 1][::-1]
        
        # Flip the array from the start up to and including n - 1
        arr[:n] = arr[:n][::-1]
        
        n -= 1
    return arr

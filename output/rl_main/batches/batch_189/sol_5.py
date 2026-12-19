def pancake_sort(arr):
    n = len(arr)
    while n > 1:
        # Find the index of the maximum element
        max_index = arr.index(max(arr[:n]))
        
        # Reverse the array up to the maximum element
        arr[:max_index+1] = arr[:max_index+1][::-1]
        
        # Reverse the entire array
        arr[:n] = arr[:n][::-1]
        
        n -= 1
    return arr

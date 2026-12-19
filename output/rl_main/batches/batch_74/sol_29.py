def pancake_sort(arr):
    n = len(arr)
    while n > 1:
        # Find the maximum element in arr[0..n-1]
        max_idx = arr.index(max(arr[:n]))
        
        # Flip the array from start to max_idx
        arr[:max_idx+1] = arr[:max_idx+1][::-1]
        
        # Flip the array from start to n-1
        arr[:n] = arr[:n][::-1]
        
        # Decrease the size of the unsorted part
        n -= 1
    return arr

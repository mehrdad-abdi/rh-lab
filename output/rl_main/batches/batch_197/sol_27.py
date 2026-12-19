def pancake_sort(arr):
    n = len(arr)
    while n > 1:
        # Find the maximum element in arr[0..n-1]
        max_idx = arr.index(max(arr[0:n]))
        
        # Move the maximum element to the end
        arr[:max_idx+1] = arr[:max_idx+1][::-1]
        
        # Move the maximum element to the beginning
        arr[:n] = arr[:n][::-1]
        
        # Decrease the size of the unsorted portion
        n -= 1
    return arr

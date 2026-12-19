def pancake_sort(arr):
    n = len(arr)
    while n > 1:
        # Find the index of the maximum element in arr[0..n-1]
        max_index = arr.index(max(arr[:n]))
        
        # Move the maximum element to the end
        arr[:max_index + 1] = arr[:max_index + 1][::-1]
        
        # Move the maximum element to its correct position
        arr[:n] = arr[:n][::-1]
        
        # Decrease the size of the remaining array
        n -= 1
    return arr

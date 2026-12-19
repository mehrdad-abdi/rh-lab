def pancake_sort(arr):
    n = len(arr)
    while n > 1:
        # Find the index of the maximum element in arr[0..n-1]
        max_index = arr.index(max(arr[0:n]))
        
        # Flip the array from start to max_index
        arr[:max_index+1] = arr[:max_index+1][::-1]
        
        # Flip the entire array to move the maximum element to the end
        arr[:n] = arr[:n][::-1]
        
        # Decrease the size of the remaining array by one
        n -= 1
    return arr

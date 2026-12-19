def pancake_sort(arr):
    n = len(arr)
    while n > 1:
        # Find the index of the maximum element
        max_index = arr.index(max(arr[:n]))
        
        # Flip the array from the start to the max index
        arr[:max_index+1] = arr[:max_index+1][::-1]
        
        # Flip the array from the start to n-1
        arr[:n] = arr[:n][::-1]
        
        # Reduce the size of the array to sort the remaining elements
        n -= 1
    return arr

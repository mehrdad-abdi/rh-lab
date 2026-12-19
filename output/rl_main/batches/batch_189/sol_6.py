def pancake_sort(arr):
    n = len(arr)
    while n > 1:
        # Find the index of the maximum element
        max_index = arr.index(max(arr[:n]))
        
        # Flip the array from the start to the max element
        arr[:max_index+1] = arr[:max_index+1][::-1]
        
        # Flip the array from the start to the entire array
        arr[:n] = arr[:n][::-1]
        
        # Decrease the size of the unsorted part
        n -= 1
    return arr

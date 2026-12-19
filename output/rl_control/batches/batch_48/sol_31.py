def pancake_sort(arr):
    n = len(arr)
    while n > 1:
        # Find the index of the maximum element in the unsorted part of the array
        max_idx = arr.index(max(arr[:n]))
        
        # Flip the array up to the index of the maximum element
        arr[:max_idx+1] = arr[:max_idx+1][::-1]
        
        # Flip the array up to the entire array length to move the maximum element to the end
        arr[:n] = arr[:n][::-1]
        
        # Decrease the length of the unsorted part of the array
        n -= 1
    return arr

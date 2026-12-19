def pancake_sort(arr):
    for n in range(len(arr), 1, -1):
        # Find the index of the largest element
        max_idx = arr.index(max(arr[:n]))
        
        # Flip the array from the start to the index of the maximum element
        arr[:max_idx+1] = arr[:max_idx+1][::-1]
        
        # Flip the array from the start to the end of the current sub-array
        arr[:n] = arr[:n][::-1]
    return arr

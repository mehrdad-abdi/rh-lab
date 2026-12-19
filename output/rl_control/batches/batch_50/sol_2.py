def pancake_sort(arr):
    for size in range(len(arr), 1, -1):
        # Find the maximum element in the unsorted part
        max_index = arr.index(max(arr[:size]))
        
        # Flip the array to move the maximum element to the front
        arr[:max_index+1] = arr[:max_index+1][::-1]
        
        # Flip the entire unsorted part to move the maximum element to its correct position
        arr[:size] = arr[:size][::-1]
    return arr

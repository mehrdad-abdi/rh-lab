def pancake_sort(arr):
    for size in range(len(arr), 1, -1):
        # Find the index of the largest element
        max_index = arr.index(max(arr[:size]))
        
        # Flip the largest element to the front
        arr[:max_index+1] = arr[:max_index+1][::-1]
        
        # Flip the entire array to place the largest element at the end
        arr[:size] = arr[:size][::-1]
    return arr

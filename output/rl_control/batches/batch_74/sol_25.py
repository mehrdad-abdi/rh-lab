def pancake_sort(arr):
    # Sort the array using the pancake sort algorithm
    for size in range(len(arr), 1, -1):
        # Find the index of the maximum element in the unsorted part of the array
        max_index = arr.index(max(arr[:size]))
        
        # Flip the array from the start to the index of the maximum element
        arr[:max_index + 1] = arr[:max_index + 1][::-1]
        
        # Flip the entire array to move the maximum element to the end
        arr[:size] = arr[:size][::-1]
    return arr

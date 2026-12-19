def pancake_sort(arr):
    # Start from the last element and iterate backward
    for i in range(len(arr), 1, -1):
        # Find the maximum element in the remaining unsorted portion
        max_index = arr.index(max(arr[:i+1]))
        
        # If the maximum element is not at its correct position, move it to the start
        if max_index != i:
            # Flip the subarray from the start to the maximum index
            arr[:max_index+1] = arr[:max_index+1][::-1]
            
            # Flip the subarray from the start to the current index
            arr[:i+1] = arr[:i+1][::-1]
    return arr

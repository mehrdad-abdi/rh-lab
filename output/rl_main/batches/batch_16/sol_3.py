def pancake_sort(arr):
    for i in range(len(arr), 1, -1):
        # Find the index of the maximum element
        max_index = arr.index(max(arr[:i]))
        
        # If the maximum element is not at the current position, move it to the front
        if max_index != i - 1:
            # Flip the array from 0 to max_index
            arr[:max_index + 1] = arr[:max_index + 1][::-1]
            # Flip the array from 0 to i-1
            arr[:i] = arr[:i][::-1]
    return arr

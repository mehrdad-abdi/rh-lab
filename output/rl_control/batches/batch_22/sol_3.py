def pancake_sort(arr):
    def flip(arr, start, end):
        for i in range(start, end + 1):
            arr[i], arr[-(i + 1)] = arr[-(i + 1)], arr[i]

    for size in range(len(arr), 1, -1):
        # Find the index of the maximum element
        max_index = arr.index(max(arr[:size]))
        
        # If the maximum element is not at the current position, move it to the beginning
        if max_index != size - 1:
            flip(arr, 0, max_index)
        
        # Move the maximum element to its correct position
        flip(arr, 0, size - 1)

    return arr

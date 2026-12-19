def pancake_sort(arr):
    def flip(arr, start, end):
        for i in range(start, end + 1):
            arr[i], arr[-(i + 1)] = arr[-(i + 1)], arr[i]

    for size in range(len(arr), 1, -1):
        # Find the index of the maximum element in the unsorted part
        max_index = arr.index(max(arr[:size]))
        # Move the maximum element to the front
        flip(arr, 0, max_index)
        # Move the maximum element to its correct position
        flip(arr, 0, size - 1)

def pancake_sort(arr):
    # Start from the last element and iterate backward
    for i in range(len(arr) - 1, 0, -1):
        # Find the index of the maximum element in the remaining unsorted part
        max_index = i
        for j in range(i):
            if arr[j] > arr[max_index]:
                max_index = j
        # Flip the array to move the maximum element to the start
        arr[:max_index+1] = arr[:max_index+1][::-1]
        # Flip the array to move the maximum element to its correct position
        arr[:i+1] = arr[:i+1][::-1]
    return arr

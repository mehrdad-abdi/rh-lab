def pancake_sort(arr):
    n = len(arr)
    while n > 1:
        # Find the maximum element in the unsorted part of the array
        max_index = arr.index(max(arr[:n]))
        # If the maximum element is not at the beginning
        if max_index != 0:
            # Flip the array from the beginning to the index of the maximum element
            arr[:max_index+1] = arr[:max_index+1][::-1]
        # Flip the array from the beginning to the end of the unsorted part
        arr[:n] = arr[:n][::-1]
        # Decrease the size of the unsorted part
        n -= 1
    return arr

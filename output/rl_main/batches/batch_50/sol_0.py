def pancake_sort(arr):
    n = len(arr)
    while n > 1:
        # Find the maximum element in the unsorted part of the array
        max_index = 0
        for i in range(1, n):
            if arr[i] > arr[max_index]:
                max_index = i
        # Flip the array from the start to the maximum element
        arr[:max_index+1] = arr[:max_index+1][::-1]
        # Flip the array from the start to the entire unsorted part
        arr[:n] = arr[:n][::-1]
        n -= 1
    return arr

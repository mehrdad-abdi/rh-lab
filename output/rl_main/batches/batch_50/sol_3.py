def pancake_sort(arr):
    n = len(arr)
    while n > 1:
        # Find the index of the maximum element
        max_index = 0
        for i in range(1, n):
            if arr[i] > arr[max_index]:
                max_index = i
        # Flip the array up to the max element
        arr[:max_index+1] = arr[:max_index+1][::-1]
        # Flip the entire array
        arr[:n] = arr[:n][::-1]
        n -= 1
    return arr

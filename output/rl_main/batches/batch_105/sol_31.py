def pancake_sort(arr):
    n = len(arr)
    while n > 1:
        # Find the maximum element
        max_idx = 0
        for i in range(1, n):
            if arr[i] > arr[max_idx]:
                max_idx = i
        # Flip the array to move the maximum element to the front
        if max_idx != 0:
            arr[:max_idx+1] = arr[:max_idx+1][::-1]
        # Flip the array to move the maximum element to its correct position
        arr[:n] = arr[:n][::-1]
        n -= 1
    return arr

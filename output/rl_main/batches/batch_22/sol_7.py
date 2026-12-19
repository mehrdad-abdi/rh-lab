def pancake_sort(arr):
    n = len(arr)
    while n > 1:
        # Find the index of the maximum element in arr[:n]
        max_index = 0
        for i in range(1, n):
            if arr[i] > arr[max_index]:
                max_index = i
        
        # Move the maximum element to the end
        if max_index != 0:
            arr[:max_index + 1] = arr[:max_index + 1][::-1]
        
        # Move the maximum element to its correct position
        arr[:n] = arr[:n][::-1]
        
        n -= 1
    return arr

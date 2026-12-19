def pancake_sort(arr):
    n = len(arr)
    while n > 1:
        # Find the maximum element
        max_idx = 0
        for i in range(1, n):
            if arr[i] > arr[max_idx]:
                max_idx = i
        
        # Flip the array from 0 to max_idx
        arr[:max_idx+1] = arr[:max_idx+1][::-1]
        
        # Flip the array from 0 to n-1
        arr[:n] = arr[:n][::-1]
        
        n -= 1
    return arr

def pancake_sort(arr):
    n = len(arr)
    while n > 1:
        # Find the maximum element in the unsorted part of the array
        max_idx = 0
        for i in range(1, n):
            if arr[i] > arr[max_idx]:
                max_idx = i
        
        # Flip the subarray from 0 to max_idx
        arr = arr[:max_idx+1][::-1]
        arr = arr[max_idx+1:]
        
        # Flip the entire unsorted part of the array
        arr = arr[:n][::-1]
        arr = arr[n:]
        
        n -= 1
    return arr

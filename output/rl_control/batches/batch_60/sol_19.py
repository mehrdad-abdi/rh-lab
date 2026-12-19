def pancake_sort(arr):
    n = len(arr)
    while n > 1:
        # Find the maximum element in arr[0..n-1]
        max_index = 0
        for i in range(1, n):
            if arr[i] > arr[max_index]:
                max_index = i
        
        # Flip the array from 0 to max_index
        arr = arr[:max_index+1][::-1] + arr[max_index+1:]
        
        # Flip the array from 0 to n-1
        arr = arr[:n][::-1] + arr[n:]
        
        n -= 1
    return arr

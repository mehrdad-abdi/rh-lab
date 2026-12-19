def pancake_sort(arr):
    n = len(arr)
    while n > 1:
        # Find the index of the maximum element in arr[0:n]
        max_index = arr.index(max(arr[:n]))
        
        # Flip the array from 0 to max_index + 1
        arr[:max_index + 1] = arr[:max_index + 1][::-1]
        
        # Flip the array from 0 to n - 1
        arr[:n] = arr[:n][::-1]
        
        # Decrease the size of the array to be sorted
        n -= 1
    return arr

def pancake_sort(arr):
    n = len(arr)
    while n > 1:
        # Find the maximum element in arr[0..n-1]
        max_index = arr.index(max(arr[0:n]))
        
        # Move the maximum element to the beginning of the array
        if max_index != 0:
            arr[0:max_index+1] = arr[max_index:max_index+1][::-1]
        
        # Move the maximum element to its correct position
        arr[0:n] = arr[n-1:n][::-1]
        
        # Decrease the size of the array
        n -= 1
    return arr

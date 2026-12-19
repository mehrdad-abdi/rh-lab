def pancake_sort(arr):
    n = len(arr)
    while n > 1:
        # Find the index of the maximum element in arr[0:n]
        max_index = arr.index(max(arr[0:n]))
        
        # Flip the array from the start to the max element
        arr[:max_index+1] = arr[:max_index+1][::-1]
        
        # Flip the array from the start to the whole array
        arr[:n] = arr[:n][::-1]
        
        # Decrease n by 1
        n -= 1
    return arr

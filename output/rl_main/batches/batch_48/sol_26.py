def pancake_sort(arr):
    n = len(arr)
    while n > 1:
        # Find the maximum element in the unsorted part
        max_index = arr.index(max(arr[:n]))
        
        # Flip the subarray from 0 to max_index
        arr[:max_index+1] = arr[:max_index+1][::-1]
        
        # Flip the entire unsorted part to move the maximum element to the end
        arr[:n] = arr[:n][::-1]
        
        n -= 1
    return arr

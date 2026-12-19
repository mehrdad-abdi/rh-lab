def pancake_sort(arr):
    n = len(arr)
    while n > 1:
        # Find the maximum element in the unsorted part of the array
        max_index = arr.index(max(arr[:n]))
        
        # Flip the array to bring the maximum element to the front
        arr[:max_index+1] = arr[:max_index+1][::-1]
        
        # Flip the entire unsorted part to bring the maximum element to its correct position
        arr[:n] = arr[:n][::-1]
        
        n -= 1
    return arr

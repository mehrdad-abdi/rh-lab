def pancake_sort(arr):
    n = len(arr)
    while n > 1:
        # Find the index of the maximum element in the unsorted part of the array
        max_index = arr.index(max(arr[:n]))
        
        # Move the maximum element to the beginning of the array using a flip
        if max_index != 0:
            arr[:max_index+1] = arr[:max_index+1][::-1]
        
        # Move the maximum element to its correct position by flipping it again
        arr[:n] = arr[:n][::-1]
        
        # Decrease the size of the unsorted part of the array
        n -= 1
    return arr

def pancake_sort(arr):
    n = len(arr)
    while n > 1:
        # Find the index of the maximum element in the unsorted part of the array
        max_index = arr.index(max(arr[:n]))
        
        # Move the maximum element to the end of the unsorted part
        arr[:max_index+1] = arr[:max_index+1][::-1]
        
        # Move the maximum element to the beginning of the unsorted part
        arr[:n] = arr[:n][::-1]
        
        # Decrease the size of the unsorted part
        n -= 1
    return arr

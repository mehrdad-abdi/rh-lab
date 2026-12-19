def pancake_sort(arr):
    n = len(arr)
    while n > 1:
        # Find the maximum element in the unsorted part
        max_index = arr.index(max(arr[:n]))
        
        # Flip the array from the start to the max element
        arr[:max_index + 1] = arr[:max_index + 1][::-1]
        
        # Flip the entire unsorted part to move the max element to the end
        arr[:n] = arr[:n][::-1]
        
        # Decrease the size of the unsorted part
        n -= 1
    return arr

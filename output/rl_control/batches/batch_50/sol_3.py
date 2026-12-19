def pancake_sort(arr):
    n = len(arr)
    while n > 1:
        # Find the index of the maximum element in the unsorted part
        max_index = arr.index(max(arr[:n]))
        
        # Flip the array from the start to the index of the maximum element
        arr[:max_index + 1] = arr[:max_index + 1][::-1]
        
        # Flip the entire unsorted part of the array
        arr[:n] = arr[:n][::-1]
        
        n -= 1
    return arr

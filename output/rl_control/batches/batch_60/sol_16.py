def pancake_sort(arr):
    n = len(arr)
    while n > 1:
        # Find the maximum element in the unsorted part of the array
        max_index = arr.index(max(arr[:n]))
        
        # Flip the array from the start to the position of the maximum element
        arr[:max_index + 1] = arr[:max_index + 1][::-1]
        
        # Flip the array from the start to the end of the array (now the maximum element is at the end)
        arr[:n] = arr[:n][::-1]
        
        # Decrease the size of the unsorted part by 1
        n -= 1
    return arr

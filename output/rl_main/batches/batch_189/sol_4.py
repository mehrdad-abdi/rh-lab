def pancake_sort(arr):
    n = len(arr)
    while n > 1:
        # Find the index of the maximum element
        max_index = arr.index(max(arr[:n]))
        
        # Reverse the array from the start to the max element
        arr[:max_index+1] = arr[:max_index+1][::-1]
        
        # Reverse the array from the start to the full array size
        arr[:n] = arr[:n][::-1]
        
        # Decrease the size of the array to sort the next largest element
        n -= 1
    return arr

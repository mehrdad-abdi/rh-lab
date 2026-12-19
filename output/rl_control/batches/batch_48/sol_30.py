def pancake_sort(arr):
    n = len(arr)
    while n > 1:
        # Find the index of the maximum element
        max_index = arr.index(max(arr[:n]))
        
        # Flip the array up to the maximum element to bring it to the front
        arr[:max_index + 1] = arr[:max_index + 1][::-1]
        
        # Flip the array up to the last element to move the maximum element to the end
        arr[:n] = arr[:n][::-1]
        
        # Decrease the size of the array to sort the remaining elements
        n -= 1
    return arr

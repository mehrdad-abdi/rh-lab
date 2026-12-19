def pancake_sort(arr):
    n = len(arr)
    while n > 1:
        # Find the index of the maximum element in the remaining unsorted part
        max_index = arr.index(max(arr[:n]))
        
        # Flip the array up to the maximum element to bring it to the front
        arr[:max_index+1] = arr[:max_index+1][::-1]
        
        # Flip the entire unsorted part to move the maximum element to the end
        arr[:n] = arr[:n][::-1]
        
        # Decrease the size of the remaining unsorted part
        n -= 1
    return arr

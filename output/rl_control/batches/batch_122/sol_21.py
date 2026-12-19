def pancake_sort(arr):
    n = len(arr)
    while n > 1:
        # Find the index of the largest element in the unsorted part of the array
        max_index = arr.index(max(arr[:n]))
        
        # Flip the array so that the largest element is at the beginning
        arr[:max_index + 1] = arr[:max_index + 1][::-1]
        
        # Flip the entire unsorted part of the array to move the largest element to its correct position
        arr[:n] = arr[:n][::-1]
        
        # Decrease the size of the unsorted part
        n -= 1
    
    return arr

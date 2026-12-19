def pancake_sort(lst):
    n = len(lst)
    while n > 1:
        # Find the index of the maximum element
        max_index = lst.index(max(lst[:n]))
        
        # Flip the maximum element to the front
        lst[:max_index + 1] = lst[:max_index + 1][::-1]
        
        # Flip the entire array to move the maximum element to the end
        lst[:n] = lst[:n][::-1]
        
        # Decrease the size of the array to sort the remaining elements
        n -= 1
    return lst

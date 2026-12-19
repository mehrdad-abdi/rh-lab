def pancake_sort(lst):
    n = len(lst)
    while n > 1:
        # Find the index of the maximum element
        max_index = lst.index(max(lst[:n]))
        
        # Move the maximum element to the beginning
        lst[:max_index+1] = lst[:max_index+1][::-1]
        
        # Move the maximum element to the end
        lst[:n] = lst[:n][::-1]
        
        # Decrease the size of the unsorted part
        n -= 1
    return lst

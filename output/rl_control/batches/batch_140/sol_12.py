def pancake_sort(lst):
    n = len(lst)
    while n > 1:
        # Find the maximum element in the unsorted part
        max_index = lst.index(max(lst[:n]))
        
        # Flip the list to move the maximum element to the front
        lst[:max_index + 1] = lst[:max_index + 1][::-1]
        
        # Flip the entire unsorted part to move the maximum element to the end
        lst[:n] = lst[:n][::-1]
        
        # Decrease the size of the unsorted part
        n -= 1
    return lst

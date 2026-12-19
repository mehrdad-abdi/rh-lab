def pancake_sort(lst):
    n = len(lst)
    while n > 1:
        # Find the maximum element
        max_index = lst.index(max(lst[:n]))
        
        # Flip the list from the beginning to the maximum element
        lst[:max_index + 1] = lst[:max_index + 1][::-1]
        
        # Flip the entire list to place the maximum element at the end
        lst[:n] = lst[:n][::-1]
        
        # Decrease the size of the remaining list
        n -= 1
    return lst

def pancake_sort(lst):
    n = len(lst)
    while n > 1:
        max_val = max(lst[:n])
        max_idx = lst.index(max_val)
        
        # Flip the list to bring the max value to the front
        lst[:max_idx+1] = lst[:max_idx+1][::-1]
        
        # Flip the list to bring the max value to its correct position
        lst[:n] = lst[:n][::-1]
        
        n -= 1
    return lst

def pancake_sort(lst):
    n = len(lst)
    while n > 1:
        # Find the maximum value and its index
        max_val = max(lst[:n])
        max_index = lst.index(max_val)
        
        # Flip the list up to the maximum value to bring it to the front
        lst[:max_index+1] = lst[:max_index+1][::-1]
        
        # Flip the entire list to bring the maximum value to the end
        lst[:n] = lst[:n][::-1]
        
        n -= 1
    return lst

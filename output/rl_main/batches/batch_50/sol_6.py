def pancake_sort(lst):
    n = len(lst)
    while n > 1:
        # Find the maximum element
        max_index = lst.index(max(lst[:n]))
        
        # Flip the list from the start to the maximum element
        lst[:max_index+1] = lst[:max_index+1][::-1]
        
        # Flip the list from the start to the full length minus one
        lst[:n] = lst[:n][::-1]
        
        # Decrease n by 1
        n -= 1
    return lst

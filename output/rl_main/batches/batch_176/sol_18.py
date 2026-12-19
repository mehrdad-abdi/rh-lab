def pancake_sort(lst):
    n = len(lst)
    while n > 1:
        # Find the maximum element
        max_index = lst.index(max(lst[:n]))
        
        # Flip the array from the start to the max element
        lst[:max_index+1] = lst[:max_index+1][::-1]
        
        # Flip the array from the start to the entire array
        lst[:n] = lst[:n][::-1]
        
        n -= 1
    return lst

def pancake_sort(lst):
    n = len(lst)
    while n > 1:
        # Find the maximum element in the unsorted part of the list
        max_index = lst.index(max(lst[:n]))
        
        # Flip the list from the start to the index of the maximum element
        lst[:max_index+1] = lst[:max_index+1][::-1]
        
        # Flip the list from the start to the end of the unsorted part of the list
        lst[:n] = lst[:n][::-1]
        
        n -= 1
    return lst

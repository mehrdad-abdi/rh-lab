def pancake_sort(lst):
    n = len(lst)
    while n > 1:
        # Find the index of the maximum element in the sublist lst[:n]
        max_index = lst.index(max(lst[:n]))
        
        # Flip the list to bring the maximum element to the front
        lst[:max_index+1] = lst[:max_index+1][::-1]
        
        # Flip the list to bring the maximum element to its correct position
        lst[:n] = lst[:n][::-1]
        
        # Decrease the size of the sublist to be considered
        n -= 1
    return lst

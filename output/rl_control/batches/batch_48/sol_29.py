def pancake_sort(lst):
    for i in range(len(lst), 1, -1):
        # Find the index of the maximum element in the unsorted part of the list
        max_idx = lst.index(max(lst[:i]))
        
        # Flip the list from the start to the index of the maximum element
        lst[:max_idx+1] = lst[:max_idx+1][::-1]
        
        # Flip the entire list to bring the maximum element to the start
        lst[:i] = lst[:i][::-1]
    return lst

def pancake_sort(lst):
    # The number of elements in the list
    n = len(lst)
    
    # Iterate over the list
    for i in range(n, 0, -1):
        # Find the index of the maximum element in the unsorted part of the list
        max_index = lst.index(max(lst[:i]))
        
        # Flip the list to move the maximum element to the front
        lst[:max_index + 1] = lst[:max_index + 1][::-1]
        
        # Flip the list to move the maximum element to its correct position
        lst[:i] = lst[:i][::-1]
    return lst

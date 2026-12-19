def pancake_sort(lst):
    n = len(lst)
    for i in range(n, 0, -1):
        # Find the index of the maximum element in the unsorted part
        max_index = lst.index(max(lst[:i]))
        
        # Flip the maximum element to its correct position
        lst[:max_index + 1] = lst[:max_index + 1][::-1]
        
        # Flip the entire unsorted part to move the maximum element to the end
        lst[:i] = lst[:i][::-1]
    return lst

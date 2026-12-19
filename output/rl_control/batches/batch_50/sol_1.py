def pancake_sort(lst):
    for i in range(len(lst), 1, -1):
        # Find the index of the maximum element
        max_index = lst.index(i)
        
        # Flip the list so that the maximum element is at the front
        if max_index != i - 1:
            lst[:max_index + 1] = lst[:max_index + 1][::-1]
            
            # Flip the list so that the maximum element is at the correct position
            lst[:i] = lst[:i][::-1]
    return lst

def pancake_sort(lst):
    for i in range(len(lst)):
        # Find the index of the maximum element in the unsorted portion
        max_idx = i + lst[i:].index(max(lst[i:]))
        
        # Flip the list so the maximum element is at the front
        lst[:max_idx + 1] = lst[:max_idx + 1][::-1]
        
        # Flip the list so the maximum element is at the end
        lst[:i + 1] = lst[:i + 1][::-1]
    return lst

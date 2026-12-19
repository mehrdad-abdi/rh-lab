def pancake_sort(lst):
    n = len(lst)
    while n > 1:
        # Find the maximum value in the unsorted part of the list
        max_index = lst.index(max(lst[:n]))
        
        # Flip the list so that the maximum element is at the beginning
        lst[:max_index + 1] = lst[:max_index + 1][::-1]
        
        # Flip the list so that the maximum element is at the end
        lst[:n] = lst[:n][::-1]
        
        # Decrease the size of the unsorted part
        n -= 1
    return lst

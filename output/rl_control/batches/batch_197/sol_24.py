def pancake_sort(lst):
    n = len(lst)
    while n > 1:
        # Find the index of the maximum element in the remaining unsorted part
        max_index = lst.index(max(lst[:n]))
        
        # Flip the max element to the beginning of the unsorted part
        lst[:max_index + 1] = lst[:max_index + 1][::-1]
        
        # Flip the max element to its correct position at the end of the unsorted part
        lst[:n] = lst[:n][::-1]
        
        # Decrease the size of the unsorted part
        n -= 1
    return lst

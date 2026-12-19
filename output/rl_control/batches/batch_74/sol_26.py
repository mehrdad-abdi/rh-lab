def pancake_sort(lst):
    n = len(lst)
    while n > 1:
        # Find the index of the maximum element in the lst[:n]
        max_index = lst.index(max(lst[:n]))
        
        # Flip the list from the start to max_index + 1 to place the max element at the beginning
        lst[:max_index + 1] = lst[:max_index + 1][::-1]
        
        # Flip the list from the start to n to place the max element at the end of the lst
        lst[:n] = lst[:n][::-1]
        
        # Decrease n by 1 to move to the next element
        n -= 1
    return lst

def pancake_sort(lst):
    n = len(lst)
    while n > 1:
        # Find the index of the maximum element in the remaining unsorted part
        max_index = lst.index(max(lst[:n]))
        
        # Flip the list to move the maximum element to the front
        lst[:max_index+1] = lst[:max_index+1][::-1]
        
        # Flip the list to move the maximum element to the end
        lst[:n] = lst[:n][::-1]
        
        n -= 1
    return lst

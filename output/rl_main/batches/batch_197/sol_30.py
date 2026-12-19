def pancake_sort(lst):
    n = len(lst)
    while n > 1:
        # Find the maximum element in lst[0:n]
        max_index = lst.index(max(lst[:n]))
        
        # Reverse lst[0:max_index + 1] to bring the maximum to the front
        lst[:max_index+1] = lst[:max_index+1][::-1]
        
        # Reverse lst[0:n] to bring the maximum to the end
        lst[:n] = lst[:n][::-1]
        
        n -= 1
    return lst

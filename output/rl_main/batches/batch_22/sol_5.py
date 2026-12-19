def pancake_sort(lst):
    n = len(lst)
    while n > 1:
        # Find the index of the maximum element
        max_index = 0
        for i in range(1, n):
            if lst[i] > lst[max_index]:
                max_index = i
        
        # Flip the array up to the index of the maximum element
        if max_index != 0:
            lst[:max_index+1] = lst[:max_index+1][::-1]
        
        # Flip the entire array
        lst[:n] = lst[:n][::-1]
        
        n -= 1
    return lst

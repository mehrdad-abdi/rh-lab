def pancake_sort(lst):
    n = len(lst)
    while n > 1:
        # Find the index of the maximum element in the remaining unsorted part
        max_index = n - 1
        for i in range(n - 2, -1, -1):
            if lst[i] > lst[max_index]:
                max_index = i
        
        # Flip the list so that the maximum element is at the beginning
        if max_index != n - 1:
            lst = flip(lst, max_index + 1)
        
        # Flip the list so that the maximum element is at its correct position
        lst = flip(lst, n)
        
        n -= 1
    return lst

def flip(lst, k):
    lst[:k] = lst[:k][::-1]
    return lst

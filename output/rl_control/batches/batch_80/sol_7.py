def pancake_sort(lst):
    # Helper function to flip a sublist
    def flip(lst, start, end):
        while start < end:
            lst[start], lst[end] = lst[end], lst[start]
            start += 1
            end -= 1

    n = len(lst)
    while n > 1:
        # Find the index of the maximum element
        max_index = lst.index(max(lst[:n]))
        # Flip the subarray from the start to the index of the maximum element
        flip(lst, 0, max_index)
        # Flip the entire subarray to move the maximum element to the end
        flip(lst, 0, n - 1)
        # Decrease the size of the remaining array
        n -= 1
    return lst

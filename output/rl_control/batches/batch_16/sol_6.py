def pancake_sort(arr):
    n = len(arr)

    # Loop through all possible sublists
    for i in range(n-1, 0, -1):
        # Find the index of the maximum element in the current sublist
        max_index = arr.index(max(arr[:i+1]))

        # Move the maximum element to the beginning of the sublist
        if max_index != i:
            arr[:max_index+1] = arr[:max_index+1][::-1]
            arr[:i+1] = arr[:i+1][::-1]

# Test cases
assert pancake_sort([15, 79, 25, 38, 69]) == [15, 25, 38, 69, 79]
assert pancake_sort([98, 12, 54, 36, 85]) == [12, 36, 54, 85, 98]
assert pancake_sort([41, 42, 32, 12, 23]) == [12, 23, 32, 41, 42]

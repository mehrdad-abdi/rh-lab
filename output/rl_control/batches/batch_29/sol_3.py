def pack_consecutive_duplicates(arr):
    # Initialize an empty list to store the result
    result = []
    # Initialize a counter and an empty sublist
    count = 0
    sublist = []
    # Iterate through the array
    for i in range(len(arr)):
        # If the current element is the same as the last element in the sublist
        if i > 0 and arr[i] == arr[i - 1]:
            # Increment the counter
            count += 1
        else:
            # If the sublist is not empty, add it to the result
            if count > 0:
                result.append(sublist)
            # Reset the counter and start a new sublist
            count = 1
            sublist = [arr[i]]
    # Add the last sublist to the result
    result.append(sublist)
    return result

# Test the function with provided examples
assert pack_consecutive_duplicates([0, 0, 1, 2, 3, 4, 4, 5, 6, 6, 6, 7, 8, 9, 4, 4])==[[0, 0], [1], [2], [3], [4, 4], [5], [6, 6, 6], [7], [8], [9], [4, 4]]
assert pack_consecutive_duplicates([10, 10, 15, 19, 18, 18, 17, 26, 26, 17, 18, 10])==[[10, 10], [15], [19], [18, 18], [17], [26, 26], [17], [18], [10]]
assert pack_consecutive_duplicates(['a', 'a', 'b', 'c', 'd', 'd'])==[['a', 'a'], ['b'], ['c'], ['d', 'd']]

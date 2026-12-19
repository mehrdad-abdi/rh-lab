def is_majority(arr, n, x):
    # Find the index of the first occurrence of x
    first_index = arr.index(x)
    # Find the index of the last occurrence of x
    last_index = arr.rindex(x)
    # Calculate the length of the subarray containing x
    subarray_length = last_index - first_index + 1
    # Check if the length of the subarray is greater than n/2
    return subarray_length > n // 2

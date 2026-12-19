def is_majority(arr, n, x):
    # Check if the element occurs more than n/2 times in the array
    return arr.count(x) > n // 2

def is_majority(arr, n, element):
    # Count the occurrences of the element in the array
    count = arr.count(element)
    
    # Check if the count is greater than n/2
    return count > n // 2

# Test cases
assert is_majority([1, 2, 3, 3, 3, 3, 10], 7, 3) == True
assert is_majority([1, 1, 2, 4, 4, 4, 6, 6], 8, 4) == False
assert is_majority([1, 1, 1, 2, 2], 5, 1) == True
assert is_majority([1, 1, 2, 2], 5, 1) == False

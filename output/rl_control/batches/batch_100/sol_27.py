def is_majority(arr, n, element):
    """
    Check if the given element is the majority element in a sorted array.
    
    Args:
    arr (list): The sorted list of integers.
    n (int): The length of the array.
    element (int): The element to check for majority.
    
    Returns:
    bool: True if the element is the majority, False otherwise.
    """
    count = 0
    for num in arr:
        if num == element:
            count += 1
            if count > n // 2:
                return True
        else:
            count = 0
    return False

# Check function with provided data points
assert is_majority([1, 2, 3, 3, 3, 3, 10], 7, 3) == True
assert is_majority([1, 1, 2, 4, 4, 4, 6, 6], 8, 4) == False
assert is_majority([1, 1, 1, 2, 2], 5, 1) == True
assert is_majority([1, 1, 2, 2], 5, 1) == False

def is_majority(sorted_array, n, element):
    """
    Check if the given element is the majority element in the sorted array.
    
    Parameters:
    - sorted_array: List[int], the sorted array.
    - n: int, the length of the array.
    - element: int, the element to check for majority.
    
    Returns:
    - bool: True if the element is the majority, False otherwise.
    """
    count = 0
    for num in sorted_array:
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

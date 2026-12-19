def is_majority(sorted_array, n, element):
    """
    Check if an element is the majority element in a sorted array.
    
    :param sorted_array: A sorted list of integers.
    :param n: The length of the sorted array.
    :param element: The element to check for as a majority.
    :return: True if the element is the majority, False otherwise.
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

# Check function to verify the correctness of the solution
def check_is_majority():
    assert is_majority([1, 2, 3, 3, 3, 3, 10], 7, 3) == True
    assert is_majority([1, 1, 2, 4, 4, 4, 6, 6], 8, 4) == False
    assert is_majority([1, 1, 1, 2, 2], 5, 1) == True
    assert is_majority([1, 1, 2, 2], 5, 1) == False
    print("All test cases passed.")

# Run the check function
check_is_majority()

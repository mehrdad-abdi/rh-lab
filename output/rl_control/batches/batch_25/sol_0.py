def extract_even(nested_tuple):
    # Initialize an empty list to store the result
    result = []
    # Iterate through each element in the nested tuple
    for element in nested_tuple:
        # If the element is a tuple, recursively call the function
        if isinstance(element, tuple):
            result.append(extract_even(element))
        # If the element is an integer and even, add it to the result
        elif isinstance(element, int) and element % 2 == 0:
            result.append(element)
    # Convert the result list back to a tuple and return it
    return tuple(result)

# Test cases to verify the correctness of the function
assert extract_even((4, 5, (7, 6, (2, 4)), 6, 8)) == (4, (6, (2, 4)), 6, 8)
assert extract_even((5, 6, (8, 7, (4, 8)), 7, 9)) == (6, (8, (4, 8)))
assert extract_even((5, 6, (9, 8, (4, 6)), 8, 10)) == (6, (8, (4, 6)), 8, 10)

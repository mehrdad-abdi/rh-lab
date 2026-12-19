def extract_even(mixed_tuple):
    """
    Remove uneven elements in a nested mixed tuple.
    
    Parameters:
    mixed_tuple (tuple): A nested tuple containing integers and other nested tuples.
    
    Returns:
    tuple: A new tuple with all uneven elements removed from the nested structure.
    """
    # Define a helper function to process each element
    def process_element(element):
        if isinstance(element, tuple):
            # Recursively process each item in the tuple
            return tuple(process_element(item) for item in element)
        elif isinstance(element, int) and element % 2 != 0:
            # Skip the uneven integer
            return None
        else:
            # Include the even integer or non-integer item
            return element
    
    # Start processing the nested tuple
    result = tuple(process_element(element) for element in mixed_tuple)
    
    # Filter out any None values (which were skipped due to being uneven integers)
    result = tuple(item for item in result if item is not None)
    
    return result

# Check function to verify the correctness of the solution
def check_extract_even():
    assert extract_even((4, 5, (7, 6, (2, 4)), 6, 8)) == (4, (6, (2, 4)), 6, 8)
    assert extract_even((5, 6, (8, 7, (4, 8)), 7, 9)) == (6, (8, (4, 8)))
    assert extract_even((5, 6, (9, 8, (4, 6)), 8, 10)) == (6, (8, (4, 6)), 8, 10)
    print("All tests passed!")

# Run the check function
check_extract_even()

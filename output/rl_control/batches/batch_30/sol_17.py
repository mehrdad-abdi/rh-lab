def extract_even(data):
    # Initialize an empty list to store the even elements
    even_elements = []
    # Iterate through each element in the data
    for element in data:
        # Check if the element is a tuple
        if isinstance(element, tuple):
            # Recursively call the function to extract even elements from nested tuples
            even_elements.extend(extract_even(element))
        # Check if the element is an integer and is even
        elif isinstance(element, int) and element % 2 == 0:
            # Append the even element to the list
            even_elements.append(element)
    # Return the list of even elements
    return even_elements

# Test the function with provided examples
assert extract_even((4, 5, (7, 6, (2, 4)), 6, 8)) == (4, (6, (2, 4)), 6, 8)
assert extract_even((5, 6, (8, 7, (4, 8)), 7, 9)) == (6, (8, (4, 8)))
assert extract_even((5, 6, (9, 8, (4, 6)), 8, 10)) == (6, (8, (4, 6)), 8, 10)

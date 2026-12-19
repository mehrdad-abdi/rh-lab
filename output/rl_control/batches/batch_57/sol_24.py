def extract_even(nested_tuple):
    # Initialize an empty list to store even elements
    even_elements = []
    # Iterate over the nested tuple
    for element in nested_tuple:
        # If the element is a tuple itself, recursively call the function
        if isinstance(element, tuple):
            even_elements.extend(extract_even(element))
        # If the element is an integer, check if it's even
        elif isinstance(element, int) and element % 2 == 0:
            even_elements.append(element)
    # Return the list of even elements
    return tuple(even_elements)

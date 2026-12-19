def extract_even(nested_tuple):
    # Initialize an empty list to store even numbers
    even_numbers = []
    
    # Iterate over each element in the nested tuple
    for element in nested_tuple:
        # Check if the element is a tuple (nested structure)
        if isinstance(element, tuple):
            # Recursively extract even numbers from nested tuples
            even_numbers.extend(extract_even(element))
        # Check if the element is an integer and even
        elif isinstance(element, int) and element % 2 == 0:
            even_numbers.append(element)
    
    # Return the list of even numbers
    return tuple(even_numbers)

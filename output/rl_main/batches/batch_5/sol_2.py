def extract_even(mixed_tuple):
    # Initialize an empty list to store even elements
    even_elements = []
    # Iterate through each item in the tuple
    for item in mixed_tuple:
        # Check if the item is a tuple
        if isinstance(item, tuple):
            # Recursively call the function for nested tuples
            even_elements.extend(extract_even(item))
        # Check if the item is an integer and even
        elif isinstance(item, int) and item % 2 == 0:
            # Append the even integer to the list
            even_elements.append(item)
    # Return the list of even elements
    return tuple(even_elements)

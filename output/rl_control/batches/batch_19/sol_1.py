def extract_even(nested_tuple):
    # Iterate through each element in the nested tuple
    for i in range(len(nested_tuple)):
        # If the element is a tuple, recursively call extract_even
        if isinstance(nested_tuple[i], tuple):
            nested_tuple[i] = extract_even(nested_tuple[i])
        # If the element is an integer, check if it is even
        elif isinstance(nested_tuple[i], int):
            # If even, keep the element, otherwise replace with None
            nested_tuple[i] = nested_tuple[i] if nested_tuple[i] % 2 == 0 else None
    # Return the modified nested tuple
    return nested_tuple

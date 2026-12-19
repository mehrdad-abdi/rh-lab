def extract_even(mixed_tuple):
    # Iterating through each element in the tuple
    for index, element in enumerate(mixed_tuple):
        # Checking if the element is a list
        if isinstance(element, list):
            # Recursively calling the function on the list
            mixed_tuple[index] = extract_even(element)
        # Checking if the element is an integer and even
        elif isinstance(element, int) and element % 2 == 0:
            # If even, keeping the element in the tuple
            pass
        else:
            # If not even or not a list, removing the element from the tuple
            mixed_tuple.pop(index)
    return mixed_tuple

def extract_even(mixed_tuple):
    # Traverse the tuple in reverse order to remove elements
    for i in range(len(mixed_tuple) - 1, -1, -1):
        # Check if the current item is a tuple
        if isinstance(mixed_tuple[i], tuple):
            # Remove the tuple if its length is odd
            if len(mixed_tuple[i]) % 2 != 0:
                mixed_tuple.pop(i)
    return mixed_tuple

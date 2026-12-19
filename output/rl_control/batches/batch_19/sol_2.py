def extract_even(mixed_tuple):
    # Define a helper function to recursively process the tuple
    def helper(sub_tuple):
        # If the item is a tuple, process it
        if isinstance(sub_tuple, tuple):
            return tuple(helper(sub_sub_tuple) for sub_sub_tuple in sub_tuple)
        # If the item is an integer and even, include it
        elif isinstance(sub_tuple, int) and sub_tuple % 2 == 0:
            return sub_tuple
        # If the item is an integer and odd, exclude it
        elif isinstance(sub_tuple, int) and sub_tuple % 2 != 0:
            return None
        # If the item is a list, recursively process it
        elif isinstance(sub_tuple, list):
            return [helper(sub_sub_tuple) for sub_sub_tuple in sub_tuple if helper(sub_sub_tuple) is not None]
        # If the item is a string, exclude it
        elif isinstance(sub_tuple, str):
            return None
        # For other types, exclude them
        else:
            return None

    # Process the main tuple
    processed_tuple = tuple(helper(sub_tuple) for sub_tuple in mixed_tuple if helper(sub_tuple) is not None)
    return processed_tuple

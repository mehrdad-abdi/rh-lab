def extract_even(mixed_tuple):
    """
    Removes uneven elements from a nested mixed tuple.

    :param mixed_tuple: The input nested mixed tuple.
    :return: A new tuple with all uneven elements removed.
    """
    def filter_even(item):
        # Check if the item is an instance of tuple and recursively apply the filter
        if isinstance(item, tuple):
            return tuple(filter_even(i) for i in item if i % 2 == 0)
        # Check if the item is an integer and return it if even
        elif isinstance(item, int):
            return item if item % 2 == 0 else None
        # Return None for other types
        else:
            return None

    # Apply the filter function to the input mixed tuple
    result = tuple(filter(filter_even, mixed_tuple))
    return result

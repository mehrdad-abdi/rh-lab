def extract_even(mixed_tuple):
    # Initialize an empty list to store even numbers
    even_numbers = []
    # Define a recursive function to extract even numbers from nested tuples
    def extract_from_nested(tup):
        for item in tup:
            if isinstance(item, tuple):
                # Recursively call the function for nested tuples
                extract_from_nested(item)
            elif isinstance(item, int) and item % 2 == 0:
                # If the item is an integer and even, append it to the list
                even_numbers.append(item)
    # Call the recursive function starting from the given tuple
    extract_from_nested(mixed_tuple)
    # Convert the list of even numbers back into a tuple
    return tuple(even_numbers)

def extract_even(mixed_tuple):
    even_elements = []
    for item in mixed_tuple:
        if isinstance(item, tuple):
            # Recursively process nested tuples
            even_elements.extend(extract_even(item))
        elif isinstance(item, int) and item % 2 == 0:
            even_elements.append(item)
    return tuple(even_elements)

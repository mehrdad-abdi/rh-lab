def extract_even(nested_tuple):
    even_elements = []
    for element in nested_tuple:
        if isinstance(element, tuple):
            even_elements.append(extract_even(element))
        elif isinstance(element, int) and element % 2 == 0:
            even_elements.append(element)
    return tuple(even_elements)

# Test the function
assert extract_even((4, 5, (7, 6, (2, 4)), 6, 8)) == (4, (6, (2, 4)), 6, 8)
assert extract_even((5, 6, (8, 7, (4, 8)), 7, 9)) == (6, (8, (4, 8)))
assert extract_even((5, 6, (9, 8, (4, 6)), 8, 10)) == (6, (8, (4, 6)), 8, 10)

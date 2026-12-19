def extract_even(nested_tuple):
    even_elements = []
    for element in nested_tuple:
        if isinstance(element, int) and element % 2 == 0:
            even_elements.append(element)
        elif isinstance(element, tuple):
            even_elements.extend(extract_even(element))
    return tuple(even_elements)

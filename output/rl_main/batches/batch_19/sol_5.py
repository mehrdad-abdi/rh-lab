def extract_even(mixed_tuple):
    even_elements = []
    for element in mixed_tuple:
        if isinstance(element, (int, float)):
            if element % 2 == 0:
                even_elements.append(element)
        elif isinstance(element, tuple):
            even_elements.extend(extract_even(element))
    return tuple(even_elements)

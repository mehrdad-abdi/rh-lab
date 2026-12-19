def extract_even(nested_tuple):
    result = []
    for element in nested_tuple:
        if isinstance(element, (int, float)):
            if element % 2 == 0:
                result.append(element)
        elif isinstance(element, tuple):
            result.append(extract_even(element))
    return tuple(result)

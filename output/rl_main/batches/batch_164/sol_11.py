def extract_even(mixed_tuple):
    result = []
    for element in mixed_tuple:
        if isinstance(element, (int, float)):
            if element % 2 == 0:
                result.append(element)
        elif isinstance(element, tuple):
            result.append(extract_even(element))
    return tuple(result)

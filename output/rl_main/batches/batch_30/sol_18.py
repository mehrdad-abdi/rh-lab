def extract_even(mixed_tuple):
    result = []
    for element in mixed_tuple:
        if isinstance(element, tuple):
            result.append(extract_even(element))
        elif isinstance(element, int) and element % 2 == 0:
            result.append(element)
    return tuple(result)

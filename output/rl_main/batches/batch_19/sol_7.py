def extract_even(mixed_tuple):
    result = []
    for item in mixed_tuple:
        if isinstance(item, (list, tuple)):
            result.append(extract_even(item))
        elif isinstance(item, int) and item % 2 == 0:
            result.append(item)
    return tuple(result)

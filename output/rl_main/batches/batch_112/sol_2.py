def extract_even(tup):
    result = []
    for item in tup:
        if isinstance(item, (int, float)):
            if item % 2 == 0:
                result.append(item)
        elif isinstance(item, tuple):
            result.append(extract_even(item))
    return tuple(result)

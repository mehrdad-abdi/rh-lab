def extract_even(tup):
    result = []
    for elem in tup:
        if isinstance(elem, (int, float)):
            if elem % 2 == 0:
                result.append(elem)
        elif isinstance(elem, tuple):
            result.append(extract_even(elem))
    return tuple(result)

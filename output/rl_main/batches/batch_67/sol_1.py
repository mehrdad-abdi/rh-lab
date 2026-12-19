def extract_even(tup):
    result = []
    for elem in tup:
        if isinstance(elem, tuple):
            result.append(extract_even(elem))
        elif isinstance(elem, int) and elem % 2 == 0:
            result.append(elem)
    return tuple(result)

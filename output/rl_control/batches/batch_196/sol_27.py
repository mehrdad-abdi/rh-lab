def extract_even(tup):
    result = []
    for elem in tup:
        if isinstance(elem, tuple):
            result.append(extract_even(elem))
        else:
            if elem % 2 == 0:
                result.append(elem)
    return tuple(result)

# Test cases
print(extract_even((4, 5, (7, 6, (2, 4)), 6, 8)))  # (4, (6, (2, 4)), 6, 8)
print(extract_even((5, 6, (8, 7, (4, 8)), 7, 9)))  # (6, (8, (4, 8)))
print(extract_even((5, 6, (9, 8, (4, 6)), 8, 10)))  # (6, (8, (4, 6)), 8, 10)

def extract_even(tup):
    def is_even(n):
        return n % 2 == 0

    result = []
    for item in tup:
        if isinstance(item, tuple):
            result.append(extract_even(item))
        elif isinstance(item, int) and is_even(item):
            result.append(item)
    return tuple(result)

# Test cases
assert extract_even((4, 5, (7, 6, (2, 4)), 6, 8)) == (4, (6, (2, 4)), 6, 8)
assert extract_even((5, 6, (8, 7, (4, 8)), 7, 9)) == (6, (8, (4, 8)))
assert extract_even((5, 6, (9, 8, (4, 6)), 8, 10)) == (6, (8, (4, 6)), 8, 10)

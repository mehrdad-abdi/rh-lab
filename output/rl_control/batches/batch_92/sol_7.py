def extract_even(mixed_tuple):
    result = []
    for item in mixed_tuple:
        if isinstance(item, tuple):
            result.append(extract_even(item))
        else:
            if item % 2 == 0:
                result.append(item)
    return tuple(result)

# Test cases
print(extract_even((4, 5, (7, 6, (2, 4)), 6, 8)))  # Expected output: (4, (6, (2, 4)), 6, 8)
print(extract_even((5, 6, (8, 7, (4, 8)), 7, 9)))  # Expected output: (6, (8, (4, 8)))
print(extract_even((5, 6, (9, 8, (4, 6)), 8, 10)))  # Expected output: (6, (8, (4, 6)), 8, 10)

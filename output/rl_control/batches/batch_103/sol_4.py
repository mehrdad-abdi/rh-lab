def extract_even(nested_tuple):
    result = []
    for item in nested_tuple:
        if isinstance(item, tuple):
            result.append(extract_even(item))
        elif isinstance(item, int) and item % 2 == 0:
            result.append(item)
    return tuple(result)

# Test cases
print(extract_even((4, 5, (7, 6, (2, 4)), 6, 8)))  # Output: (4, (6, (2, 4)), 6, 8)
print(extract_even((5, 6, (8, 7, (4, 8)), 7, 9)))  # Output: (6, (8, (4, 8)))
print(extract_even((5, 6, (9, 8, (4, 6)), 8, 10)))  # Output: (6, (8, (4, 6)), 8, 10)
